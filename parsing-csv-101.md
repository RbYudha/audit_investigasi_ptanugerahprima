Di komputer ini Python aktif melalui launcher py (Python 3.14.7, openpyxl 3.1.5). Hasil uji coba pada sample1.xlsx:

powershell
py parse_faktur_penjualan.py "data accurate\faktur_penjualan\sample1.xlsx"

Output: sample1.csv — 6 baris item dari 2 faktur (INV/01/2025/00001 dan INV/01/2025/00002).

Cara Pakai untuk File Lain
powershell
# Default: output disimpan dengan nama sama (.csv) di folder yang sama
py parse_faktur_penjualan.py "data accurate\faktur_penjualan\rincian_faktur_penjualan_ptanugerahprima_2025_1.xlsx"
# Atau tentukan path output secara manual
py parse_faktur_penjualan.py "data accurate\faktur_penjualan\rincian_faktur_penjualan_ptanugerahprima_2026.xlsx" -o "hasil_2026.csv"

Cara Pakai
powershell
py parse_laba_rugi.py "data accurate\laba rugi\laba_atau_rugi_multi_periode_ptanugerahprima_2021.xlsx"
# Atau dengan output kustom:
py parse_laba_rugi.py "data accurate\laba rugi\laba_atau_rugi_multi_periode_ptanugerahprima_2025.xlsx" -o "laba_rugi_2025.csv"