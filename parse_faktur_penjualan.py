"""Parser sederhana untuk mengekspor laporan Excel Accurate
'Rincian Faktur Penjualan' ke file CSV datar (tabular).

Mendukung:
- File asli ekspor Accurate (mengatasi bug dimension A1:A1 dengan reset_dimensions)
- Pergeseran kolom (contoh: sample1 mulai kolom A, ekspor asli Accurate mulai kolom B)
- Faktur multi-halaman dan sambungan baris teks Nama Barang yang terpotong ganti halaman
- Rekonsiliasi otomatis Kuantitas & Total Harga terhadap baris subtotal Excel

Contoh penggunaan:
    py parse_faktur_penjualan.py "data accurate/faktur_penjualan/sample1.xlsx"
    py parse_faktur_penjualan.py "data accurate/faktur_penjualan/rincian_faktur_penjualan_ptanugerahprima_2025_1.xlsx"
    py parse_faktur_penjualan.py "data accurate/faktur_penjualan/rincian_faktur_penjualan_ptanugerahprima_2026.xlsx" -o hasil_2026.csv
"""

from __future__ import annotations

import argparse
import csv
import re
from datetime import date, datetime
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

TABLE_COLUMNS = [
    "Kode #",
    "Nama Barang",
    "Kuantitas",
    "@Harga",
    "Total Harga",
    "Nomor #",
    "Tanggal",
    "Pelanggan",
    "Sub Total",
    "Pembuat Data",
    "Penjualan",
    "Diskon",
    "Diskon %",
    "PPN Barang",
    "Piutang Faktur Penjualan",
    "Piutang Pajak Faktur Penjualan",
    "Status Faktur Penjualan",
    "Pembayaran Faktur Penjualan",
    "Jatuh Tempo Faktur Penjualan",
    "Jatuh Tempo (Tukar Faktur) Faktur Penjualan",
    "Nama Tenaga Penjual",
]

EXTRA_META_COLUMNS = [
    "Mata Uang",
    "Nama Biaya",
    "Total Biaya",
    "Total Faktur",
]

OUTPUT_COLUMNS = TABLE_COLUMNS + EXTRA_META_COLUMNS

LEFT_META_LABELS = {"Nomor #", "Tanggal", "Pelanggan", "Mata Uang"}
RIGHT_META_LABELS = {"Nama Biaya", "Sub Total", "Total Biaya", "Total"}
INV_PATTERN = re.compile(r"^[A-Z]{2,5}/\d{2}/\d{4}/\d+")


def clean_str(val: Any) -> str:
    if val is None:
        return ""
    return str(val).strip()


def format_value(val: Any) -> Any:
    if val is None:
        return ""
    if isinstance(val, (datetime, date)):
        return val.strftime("%Y-%m-%d")
    if isinstance(val, str):
        return val.strip()
    return val


def to_float(val: Any) -> float | None:
    if isinstance(val, (int, float)):
        return float(val)
    return None


def find_value_after_colon(row: tuple[Any, ...], start_idx: int, max_idx: int) -> Any:
    """Ambil nilai pertama yang tidak kosong setelah tanda ':'."""
    colon_found = False
    end = min(len(row), max_idx)
    for i in range(start_idx + 1, end):
        cell = row[i]
        text = clean_str(cell)
        if not colon_found:
            if text == ":":
                colon_found = True
            continue
        if cell is not None and text != "":
            return format_value(cell)
    return ""


def parse_meta_row(row: tuple[Any, ...], current_meta: dict[str, Any]) -> bool:
    """Ekstrak pasangan label:nilai dari baris header blok faktur.
    Mengembalikan True jika ditemukan label 'Nomor #'.
    """
    found_nomor = False
    n = len(row)

    for i in range(min(n, 10)):
        lbl = clean_str(row[i])
        if lbl in LEFT_META_LABELS:
            if lbl == "Nomor #":
                current_meta.clear()
                found_nomor = True
            val = find_value_after_colon(row, i, 24)
            current_meta[lbl] = val
            break

    for i in range(15, min(n, 35)):
        lbl = clean_str(row[i])
        if lbl in RIGHT_META_LABELS:
            key = "Total Faktur" if lbl == "Total" else lbl
            val = find_value_after_colon(row, i, min(n, 55))
            current_meta[key] = val
            break

    return found_nomor


def parse_faktur_xlsx(input_path: Path, output_path: Path) -> dict[str, Any]:
    wb = load_workbook(input_path, read_only=True, data_only=True)
    ws = wb.active
    # Wajib untuk ekspor asli Accurate karena tag <dimension> sering tertulis A1:A1
    ws.reset_dimensions()

    current_meta: dict[str, Any] = {}
    col_map: dict[str, int] | None = None
    in_table = False

    pending_record: dict[str, Any] | None = None
    wrapped_lines = 0

    row_count = 0
    header_blocks = 0
    invoice_numbers: set[str] = set()
    subtotal_count = 0

    parsed_qty = 0.0
    parsed_total = 0.0
    subtotal_qty = 0.0
    subtotal_total = 0.0
    missed_inv_rows: list[tuple[int, str]] = []

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()

        def flush_pending() -> None:
            nonlocal pending_record, row_count, parsed_qty, parsed_total
            if pending_record is None:
                return
            writer.writerow(pending_record)
            row_count += 1
            if pending_record["Nomor #"]:
                invoice_numbers.add(str(pending_record["Nomor #"]))
            q_val = to_float(pending_record["Kuantitas"])
            t_val = to_float(pending_record["Total Harga"])
            if q_val is not None:
                parsed_qty += q_val
            if t_val is not None:
                parsed_total += t_val
            pending_record = None

        for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            if not row:
                in_table = False
                continue

            first_non_empty = ""
            for cell in row[:5]:
                s = clean_str(cell)
                if s:
                    first_non_empty = s
                    break

            if first_non_empty == "ACCURATE Accounting System Report":
                in_table = False
                continue

            # Deteksi baris header tabel item faktur (fleksibel terhadap posisi kolom)
            if first_non_empty == "Kode #":
                detected: dict[str, int] = {}
                for idx, cell in enumerate(row):
                    label = clean_str(cell)
                    if label in TABLE_COLUMNS:
                        detected[label] = idx
                if "Nama Barang" in detected and "Nomor #" in detected:
                    col_map = detected
                    in_table = True
                    continue

            # Jika sedang di dalam tabel item faktur
            if in_table and col_map is not None:
                ki = col_map["Kode #"]
                ni = col_map["Nomor #"]
                nama_i = col_map.get("Nama Barang")
                hi = col_map.get("Kuantitas")
                li = col_map.get("Total Harga")

                kode = format_value(row[ki]) if ki < len(row) else ""
                nomor = format_value(row[ni]) if ni < len(row) else ""

                if kode == "" and nomor == "":
                    hq = to_float(row[hi]) if hi is not None and hi < len(row) else None
                    lt = to_float(row[li]) if li is not None and li < len(row) else None

                    # Baris subtotal faktur (Kuantitas / Total Harga berupa angka)
                    if hq is not None or lt is not None:
                        subtotal_count += 1
                        if hq is not None:
                            subtotal_qty += hq
                        if lt is not None:
                            subtotal_total += lt
                        flush_pending()
                        in_table = False
                        continue

                    # Sambungan baris teks Nama Barang yang terpotong ganti halaman
                    cont_nama = (
                        clean_str(row[nama_i])
                        if nama_i is not None and nama_i < len(row)
                        else ""
                    )
                    if cont_nama and pending_record is not None:
                        existing = clean_str(pending_record.get("Nama Barang", ""))
                        pending_record["Nama Barang"] = (
                            f"{existing} {cont_nama}".strip() if existing else cont_nama
                        )
                        wrapped_lines += 1
                        continue

                    # Baris kosong di dalam tabel -> selesai blok tabel
                    if not any(cell is not None and clean_str(cell) != "" for cell in row):
                        in_table = False
                    continue

                # Baris item baru -> simpan record sebelumnya dulu
                flush_pending()

                record: dict[str, Any] = {}
                for col_name in TABLE_COLUMNS:
                    idx = col_map.get(col_name)
                    val = row[idx] if (idx is not None and idx < len(row)) else None
                    record[col_name] = format_value(val)

                # Lengkapi metadata dari header blok faktur jika kosong
                if not record["Nomor #"] and current_meta.get("Nomor #"):
                    record["Nomor #"] = current_meta["Nomor #"]
                if not record["Tanggal"] and current_meta.get("Tanggal"):
                    record["Tanggal"] = current_meta["Tanggal"]
                if not record["Pelanggan"] and current_meta.get("Pelanggan"):
                    record["Pelanggan"] = current_meta["Pelanggan"]
                if record["Sub Total"] == "" and current_meta.get("Sub Total") != "":
                    record["Sub Total"] = current_meta.get("Sub Total", "")

                for meta_col in EXTRA_META_COLUMNS:
                    record[meta_col] = current_meta.get(meta_col, "")

                pending_record = record
                continue

            # Di luar tabel: baca metadata blok header faktur
            prev_nomor = current_meta.get("Nomor #")
            if parse_meta_row(row, current_meta):
                header_blocks += 1
                # Jika sudah pindah ke faktur berbeda, flush pending_record sebelumnya
                if (
                    pending_record is not None
                    and prev_nomor
                    and current_meta.get("Nomor #") != prev_nomor
                ):
                    flush_pending()
                continue

            # Cek apakah ada nomor faktur di luar tabel yang mungkin terlewat
            nomor_idx = col_map["Nomor #"] if col_map and "Nomor #" in col_map else 14
            if nomor_idx < len(row):
                maybe_inv = clean_str(row[nomor_idx])
                if INV_PATTERN.match(maybe_inv):
                    missed_inv_rows.append((r_idx, maybe_inv))

        flush_pending()

    wb.close()

    return {
        "rows": row_count,
        "unique_invoices": len(invoice_numbers),
        "header_blocks": header_blocks,
        "subtotal_rows": subtotal_count,
        "wrapped_lines": wrapped_lines,
        "parsed_qty": parsed_qty,
        "subtotal_qty": subtotal_qty,
        "qty_diff": parsed_qty - subtotal_qty,
        "parsed_total": parsed_total,
        "subtotal_total": subtotal_total,
        "total_diff": parsed_total - subtotal_total,
        "missed_inv_rows": missed_inv_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse laporan Excel Accurate 'Rincian Faktur Penjualan' ke CSV."
    )
    parser.add_argument(
        "input_xlsx",
        nargs="?",
        default=r"data accurate\faktur_penjualan\sample1.xlsx",
        help="Path file .xlsx sumber",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Path file .csv tujuan (default: sama dengan input, ekstensi .csv)",
    )
    args = parser.parse_args()

    input_path = Path(args.input_xlsx)
    if not input_path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {input_path}")

    output_path = Path(args.output) if args.output else input_path.with_suffix(".csv")

    stats = parse_faktur_xlsx(input_path, output_path)
    print(f"Selesai: {stats['rows']} baris item dari {stats['unique_invoices']} faktur -> {output_path}")
    print(
        f"Rekonsiliasi blok   : header={stats['header_blocks']}, "
        f"faktur unik={stats['unique_invoices']}, baris subtotal={stats['subtotal_rows']}, "
        f"baris teks tersambung={stats['wrapped_lines']}"
    )
    print(
        f"Rekonsiliasi Qty    : CSV={stats['parsed_qty']:,.2f} vs "
        f"Subtotal Excel={stats['subtotal_qty']:,.2f} (selisih={stats['qty_diff']:,.4f})"
    )
    print(
        f"Rekonsiliasi Harga  : CSV={stats['parsed_total']:,.2f} vs "
        f"Subtotal Excel={stats['subtotal_total']:,.2f} (selisih={stats['total_diff']:,.4f})"
    )
    if stats["missed_inv_rows"]:
        print(
            f"PERINGATAN: {len(stats['missed_inv_rows'])} baris bernomor faktur terdeteksi di luar tabel: "
            f"{stats['missed_inv_rows'][:5]}"
        )
    else:
        print("Status cek terlewat : AMAN (0 baris faktur di luar tabel)")


if __name__ == "__main__":
    main()
