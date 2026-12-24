"""Parser sederhana untuk mengekspor laporan Excel Accurate
'Laba/Rugi (Multi Periode)' ke file CSV datar (tabular).

Mendukung:
- File asli ekspor Accurate (mengatasi bug dimension A1:A1 dengan reset_dimensions)
- Otomatis mendeteksi kolom periode (baik format 14 kolom seperti 2021-2023
  maupun format dengan '% dari Omset' seperti 2020, 2024-2026)
- Menjaga struktur hierarki akun (Level, Parent, Tipe Baris) dari indentasi spasi
- Rekonsiliasi otomatis jumlah seluruh bulan terhadap kolom Total (IDR)

Contoh penggunaan:
    py parse_laba_rugi.py "data accurate/laba rugi/laba_atau_rugi_multi_periode_ptanugerahprima_2021.xlsx"
    py parse_laba_rugi.py "data accurate/laba rugi/laba_atau_rugi_multi_periode_ptanugerahprima_2025.xlsx" -o laba_rugi_2025.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

SKIP_PREFIXES = (
    "PT ",
    "Laba/Rugi",
    "Dari Periode",
    "Cabang :",
    "ACCURATE Accounting System Report",
    "Tercetak pada",
    "Halaman ",
)


def clean_str(val: Any) -> str:
    if val is None:
        return ""
    return str(val).strip()


def to_float(val: Any) -> float | None:
    if isinstance(val, (int, float)):
        return float(val)
    return None


def classify_row(name: str, has_numbers: bool) -> str:
    if not has_numbers:
        return "header_grup"
    if name.startswith("Jumlah ") or (name == name.upper() and any(c.isalpha() for c in name)):
        return "subtotal"
    return "akun"


def parse_laba_rugi_xlsx(input_path: Path, output_path: Path) -> dict[str, Any]:
    wb = load_workbook(input_path, read_only=True, data_only=True)
    ws = wb.active
    # Wajib untuk ekspor asli Accurate karena tag <dimension> sering tertulis A1:A1
    ws.reset_dimensions()

    desc_col: int | None = None
    data_cols: list[tuple[str, int]] = []
    month_cols: list[str] = []
    total_col: str | None = None

    # Stack (level, nama) untuk melacak Parent akun
    stack: list[tuple[int, str]] = []
    rows_out: list[dict[str, Any]] = []
    reconcile_mismatches: list[tuple[str, float, float, float]] = []
    max_diff = 0.0

    for row in ws.iter_rows(values_only=True):
        if not row:
            continue

        # Deteksi baris header tabel (berisi 'Deskripsi')
        if desc_col is None:
            for idx, cell in enumerate(row):
                if clean_str(cell) == "Deskripsi":
                    desc_col = idx
                    for c_idx, h_cell in enumerate(row):
                        if c_idx == desc_col:
                            continue
                        h_label = clean_str(h_cell)
                        if h_label:
                            data_cols.append((h_label, c_idx))
                            if h_label.startswith("Total"):
                                total_col = h_label
                            elif not h_label.startswith("%"):
                                month_cols.append(h_label)
                    break
            continue

        # Lewati header/footer halaman yang berulang
        first_non_empty = ""
        for cell in row[:4]:
            s = clean_str(cell)
            if s:
                first_non_empty = s
                break
        if not first_non_empty:
            continue
        if first_non_empty == "Deskripsi" or first_non_empty.startswith(SKIP_PREFIXES):
            continue

        raw_desc = row[desc_col] if desc_col < len(row) else None
        if raw_desc is None:
            continue
        raw_text = str(raw_desc)
        name = raw_text.strip()
        if not name:
            continue

        # Hitung level indentasi (Accurate memakai 4 spasi per level)
        leading_spaces = len(raw_text) - len(raw_text.lstrip(" "))
        level = leading_spaces // 4

        # Ambil nilai semua kolom periode
        values: dict[str, Any] = {}
        has_numbers = False
        for col_name, c_idx in data_cols:
            val = row[c_idx] if c_idx < len(row) else None
            if val is not None and val != "":
                values[col_name] = val
                if isinstance(val, (int, float)):
                    has_numbers = True
            else:
                values[col_name] = ""

        row_type = classify_row(name, has_numbers)

        # Update stack hierarki untuk menentukan Parent
        while stack and stack[-1][0] >= level:
            stack.pop()
        parent = stack[-1][1] if stack else ""
        if row_type in {"header_grup", "akun"}:
            stack.append((level, name))

        # Rekonsiliasi: jumlah kolom bulan vs kolom Total
        if has_numbers and total_col and month_cols:
            t_val = to_float(values.get(total_col))
            if t_val is not None:
                m_sum = 0.0
                for mc in month_cols:
                    mv = to_float(values.get(mc))
                    if mv is not None:
                        m_sum += mv
                diff = m_sum - t_val
                if abs(diff) > abs(max_diff):
                    max_diff = diff
                if abs(diff) > 1.0:
                    reconcile_mismatches.append((name, m_sum, t_val, diff))

        record: dict[str, Any] = {
            "Level": level,
            "Tipe Baris": row_type,
            "Parent": parent,
            "Deskripsi": name,
        }
        record.update(values)
        rows_out.append(record)

    wb.close()

    fieldnames = ["Level", "Tipe Baris", "Parent", "Deskripsi"] + [c[0] for c in data_cols]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows_out)

    # Ringkasan per tipe baris
    type_counts: dict[str, int] = {}
    for r in rows_out:
        t = r["Tipe Baris"]
        type_counts[t] = type_counts.get(t, 0) + 1

    return {
        "rows": len(rows_out),
        "columns": len(fieldnames),
        "month_cols": len(month_cols),
        "type_counts": type_counts,
        "max_diff": max_diff,
        "mismatches": reconcile_mismatches,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse laporan Excel Accurate 'Laba/Rugi (Multi Periode)' ke CSV."
    )
    parser.add_argument(
        "input_xlsx",
        nargs="?",
        default=r"data accurate\laba rugi\laba_atau_rugi_multi_periode_ptanugerahprima_2021.xlsx",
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

    stats = parse_laba_rugi_xlsx(input_path, output_path)
    print(f"Selesai: {stats['rows']} baris, {stats['columns']} kolom ({stats['month_cols']} bulan) -> {output_path}")
    print(f"Komposisi baris     : {stats['type_counts']}")
    print(f"Selisih maks (bln vs Total): {stats['max_diff']:,.6f}")
    if stats["mismatches"]:
        print(f"PERINGATAN: {len(stats['mismatches'])} baris selisih > 1: {stats['mismatches'][:5]}")
    else:
        print("Status rekonsiliasi : AMAN (seluruh jumlah bulan cocok dengan kolom Total)")


if __name__ == "__main__":
    main()
