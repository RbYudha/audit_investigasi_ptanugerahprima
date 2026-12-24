"""Parser sederhana untuk mengekspor laporan Excel Accurate
'Rincian Faktur Penjualan' ke file CSV datar (tabular).

Contoh penggunaan:
    py parse_faktur_penjualan.py "data accurate/faktur_penjualan/sample1.xlsx"
    py parse_faktur_penjualan.py "data accurate/faktur_penjualan/sample1.xlsx" -o output.csv
"""

from __future__ import annotations

import argparse
import csv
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


def clean_str(val: Any) -> str:
    if val is None:
        return ""
    return str(val).strip()


def format_value(val: Any) -> Any:
    if val is None:
        return ""
    if isinstance(val, datetime):
        return val.strftime("%Y-%m-%d")
    if isinstance(val, date):
        return val.strftime("%Y-%m-%d")
    if isinstance(val, str):
        return val.strip()
    return val


def parse_faktur_xlsx(input_path: Path, output_path: Path) -> tuple[int, int]:
    wb = load_workbook(input_path, read_only=True, data_only=True)
    ws = wb.active

    current_meta: dict[str, Any] = {}
    col_map: dict[str, int] | None = None
    in_table = False

    row_count = 0
    invoice_numbers: set[str] = set()

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()

        for row in ws.iter_rows(values_only=True):
            if not row:
                in_table = False
                continue

            col_a = clean_str(row[0]) if len(row) > 0 else ""

            # Deteksi baris header tabel item faktur
            if col_a == "Kode #":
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
                kode = format_value(row[col_map["Kode #"]]) if col_map["Kode #"] < len(row) else ""
                nomor = format_value(row[col_map["Nomor #"]]) if col_map["Nomor #"] < len(row) else ""

                # Baris subtotal / pemisah memiliki Kode # dan Nomor # kosong
                if kode == "" and nomor == "":
                    in_table = False
                    continue

                record: dict[str, Any] = {}
                for col_name in TABLE_COLUMNS:
                    idx = col_map.get(col_name)
                    val = row[idx] if (idx is not None and idx < len(row)) else None
                    record[col_name] = format_value(val)

                # Isi metadata dari header blok faktur (jika tidak ada di baris item)
                if not record["Nomor #"] and current_meta.get("Nomor #"):
                    record["Nomor #"] = current_meta["Nomor #"]
                if not record["Tanggal"] and current_meta.get("Tanggal"):
                    record["Tanggal"] = current_meta["Tanggal"]
                if not record["Pelanggan"] and current_meta.get("Pelanggan"):
                    record["Pelanggan"] = current_meta["Pelanggan"]
                if record["Sub Total"] == "" and current_meta.get("Sub Total") is not None:
                    record["Sub Total"] = current_meta["Sub Total"]

                for meta_col in EXTRA_META_COLUMNS:
                    record[meta_col] = current_meta.get(meta_col, "")

                writer.writerow(record)
                row_count += 1
                if record["Nomor #"]:
                    invoice_numbers.add(str(record["Nomor #"]))
                continue

            # Baca metadata blok header faktur (sebelum baris tabel)
            # Sisi kiri: label di kolom B (idx 1), nilai di kolom E (idx 4)
            left_label = clean_str(row[1]) if len(row) > 1 else ""
            if left_label in {"Nomor #", "Tanggal", "Pelanggan", "Mata Uang"}:
                val = row[4] if len(row) > 4 else None
                if left_label == "Nomor #":
                    # Awal blok faktur baru -> reset metadata
                    current_meta = {}
                current_meta[left_label] = format_value(val)

            # Sisi kanan: label di kolom X (idx 23), nilai di kolom AC (idx 28)
            right_label = clean_str(row[23]) if len(row) > 23 else ""
            if right_label in {"Nama Biaya", "Sub Total", "Total Biaya", "Total"}:
                val = row[28] if len(row) > 28 else None
                key = "Total Faktur" if right_label == "Total" else right_label
                current_meta[key] = format_value(val)

    wb.close()
    return row_count, len(invoice_numbers)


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

    row_count, invoice_count = parse_faktur_xlsx(input_path, output_path)
    print(f"Selesai: {row_count} baris item dari {invoice_count} faktur -> {output_path}")


if __name__ == "__main__":
    main()
