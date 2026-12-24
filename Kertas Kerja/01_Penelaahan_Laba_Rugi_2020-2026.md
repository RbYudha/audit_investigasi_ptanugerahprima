# Kertas Kerja Penelaahan Awal — Laporan Laba/Rugi Multi-Periode (2020–2026)

- **Kode KKP:** KKP-TAHAP1-01
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Sumber Data:** 7 file export Accurate di folder `data accurate/laba rugi/`
- **Status Dokumen:** `[TERVERIFIKASI]` (untuk angka saldo laporan Accurate) | `[INDIKASI/HIPOTESIS]` (untuk anomali yang memerlukan pengujian transaksi primer)

---

## 1. Rekapitulasi Laba/Rugi Per Periode (`[TERVERIFIKASI]`)

| Periode | Jumlah Pendapatan (Neto) | Laba Kotor | GPM (%) | Beban Operasional | Pendapatan Operasional | Laba Bersih | Sumber File |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | :--- |
| **2020** *(Jan–Des)* | Rp 832.224.012 | Rp 149.977.792 | 18,02% | Rp 98.755.238 | Rp 51.222.554 | Rp 51.272.581 | `laba_atau_rugi_multi_periode_ptanugerahprima_2020.xlsx` |
| **2021** *(Jan–Des)* | Rp 29.244.878.224 | Rp 2.207.272.063 | 7,55% | Rp 1.894.358.135 | Rp 312.913.928 | Rp 313.230.824 | `laba_atau_rugi_multi_periode_ptanugerahprima_2021.csv` |
| **2022** *(Jan–Des)* | Rp 32.155.186.478 | Rp 2.956.279.100 | 9,19% | Rp 2.171.059.795 | Rp 785.219.305 | Rp 812.195.968 | `laba_atau_rugi_multi_periode_ptanugerahprima_2022.xlsx` |
| **2023** *(Jan–Des)* | Rp 30.162.296.482 | Rp 2.901.494.430 | 9,62% | Rp 2.414.770.845 | Rp 486.723.585 | Rp 486.889.985 | `laba_atau_rugi_multi_periode_ptanugerahprima_2023.xlsx` |
| **2024** *(Jan–Des)* | Rp 33.274.460.403 | Rp 3.005.904.284 | 9,03% | Rp 2.445.936.459 | Rp 559.967.825 | Rp 601.964.207 | `laba_atau_rugi_multi_periode_ptanugerahprima_2024.xlsx` |
| **2025** *(Jan–Des)* | Rp 24.580.917.872 | Rp 2.076.059.459 | 8,45% | Rp 2.241.781.777 | **Rp -165.722.318** | Rp 17.148.031 | `laba_atau_rugi_multi_periode_ptanugerahprima_2025.xlsx` |
| **2026** *(Jan–Nov)* | Rp 28.339.143.064 | Rp 1.389.053.681 | 4,90% | Rp 1.218.609.765 | Rp 170.443.916 | Rp 170.896.782 | `laba_atau_rugi_multi_periode_ptanugerahprima_2026.xlsx` |

*(Catatan cakupan data: tidak tersedia export laporan Laba/Rugi untuk Des 2026. Data 2021 menggunakan file `laba_atau_rugi_multi_periode_ptanugerahprima_2021.csv` (pembulatan ke rupiah penuh). Rekonsiliasi Okt–Des pada file baru 2022 & 2023 cocok 100% dengan data sebelumnya: Okt–Des 2022 pendapatan Rp 7.602.706.216 & laba bersih Rp 375.343.619; Okt–Des 2023 pendapatan Rp 7.896.815.973 & laba bersih Rp 141.368.705.)*

---

## 2. Rincian Akun Pengurang Pendapatan (2021–2026) (`[TERVERIFIKASI]`)

| Komponen Akun | 2021 *(Jan–Des)* | 2022 *(Jan–Des)* | 2023 *(Jan–Des)* | 2024 *(Jan–Des)* | 2025 *(Jan–Des)* | 2026 *(Jan–Nov)* |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Penjualan - KIP (Bruto) | Rp 19.560.331.953 | Rp 29.147.573.763 | Rp 29.636.160.353 | Rp 31.932.146.632 | Rp 35.119.470.743 | Rp 41.668.471.795 |
| Penjualan (Umum / Non-KIP) | Rp 13.950.764.019 | Rp 11.888.677.556 | Rp 10.147.253.974 | Rp 11.186.177.570 | Rp 0 | Rp 273.088.289 |
| Retur - Penjualan KIP | Rp -423.835.481 | Rp -558.577.830 | Rp -302.780.945 | Rp -374.545.176 | Rp -238.151.764 | Rp -112.583.858 |
| Retur Penjualan (Umum) | Rp -115.290.000 | Rp -221.406.036 | Rp -424.099.100 | Rp 0* | Rp 0* | Rp 0* |
| Sales Diskon - KIP | Rp -5.462.891.198 | Rp -8.146.427.535 | Rp -8.665.610.271 | Rp -9.157.881.699 | Rp -10.007.647.098 | Rp -12.272.179.984 |
| Sales Diskon (Pembayaran) | Rp -298.087.381 | Rp -426.241.509 | Rp -441.055.434 | Rp -429.432.060 | Rp -455.348.227 | Rp -328.544.309 |
| Pendapatan Lain-Lain (Non-Op) | Rp 5.952.431 | Rp 29.856.775 | Rp 878.106 | Rp 42.650.000 | Rp 184.348.246 | Rp 1.991.892 |

*(Catatan: `*` akun `Retur Penjualan (Umum)` tidak muncul/tidak tercatat saldo pada export Accurate 2024, 2025, maupun Jan–Nov 2026; pada 2024 hanya ada `Retur - Penjualan KIP` & `Retur - Penjualan Aero`, pada 2025 ada `KIP`, `Aero`, & `Bamboo`, dan pada 2026 hanya `KIP`. Perbedaan label filter cabang pada header laporan—`[Semua Cabang]` di 2022–2023 vs `Kantor Pusat` di 2024–2026—telah dikonfirmasi sama karena perusahaan hanya memiliki 1 cabang.)*

---

## 3. Indikasi Anomali Awal & Fokus Pengujian Tahap 2 (`[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`)

1. **Rugi Operasional Tahun 2025 (`Rp -165.722.318`)**:
   - Akun `Penjualan` (non-KIP) yang pada 2022–2024 tercatat Rp 10,15–11,89 Miliar per tahun turun menjadi Rp 0 pada 2025.
   - Laba Bersih 2025 tertolong oleh lonjakan `Pendapatan Lain-Lain` sebesar Rp 184.348.246 sehingga masih tercatat laba tipis Rp 17.148.031.
   - **Tindak lanjut:** Perlu klarifikasi apakah ada perubahan klasifikasi akun penjualan di Accurate pada 2025 serta rincian transaksi pembentuk `Pendapatan Lain-Lain` Rp 184,35 juta.
2. **Penurunan Tajam Margin Laba Kotor di 2026 (`4,90%`)**:
   - Pada 2022–2024, GPM konsisten berada di kisaran 9,03%–9,62%, lalu turun ke 8,45% (2025) dan anjlok ke 4,90% (Jan–Nov 2026).
   - Pendapatan neto 2026 (Jan–Nov) naik menjadi Rp 28,34 Miliar, namun Laba Kotor turun ke Rp 1,39 Miliar (dari Rp 2,08 Miliar di 2025 dan Rp 2,90–3,01 Miliar di 2022–2024).
   - **Tindak lanjut:** Perlu pengujian HPP, harga jual neto setelah diskon, dan mutasi stok/pembelian.
3. **Nilai Signifikan `Sales Diskon (Pembayaran)` & `Retur - Penjualan KIP` (2022–2026)**:
   - `Sales Diskon (Pembayaran)` konsisten tinggi: Rp 426,24 juta (2022), Rp 441,06 juta (2023), Rp 429,43 juta (2024), Rp 455,35 juta (2025), dan Rp 328,54 juta (Jan–Nov 2026).
   - `Retur - Penjualan KIP` mencapai Rp 558,58 juta (2022), Rp 302,78 juta (2023), Rp 374,55 juta (2024), Rp 238,15 juta (2025), dan Rp 112,58 juta (Jan–Nov 2026).
   - **Tindak lanjut:** Perlu diuji silang dengan *invoice* asli, bukti terima barang retur di gudang, dan rekening koran untuk menguji hipotesis selisih tagihan vs dana masuk bank (± Rp400 juta versi perhitungan internal user).
4. **Anomali Retur, Penyesuaian Persediaan, & Reklasifikasi 2022–2023**:
   - `Retur Penjualan` (non-KIP) mencatat nominal tunggal besar pada Mei 2022 (`Rp -220.000.000`) dan Februari 2023 (`Rp -424.099.100`).
   - `Inventory Adjustment` 2022 sebesar `Rp -91.653.258` (dominan pada Agustus 2022 `Rp -84.877.079`).
   - `Beban Operasional Lainnya` 2022 mencatat debit `Rp 274.954.955` (April 2022) dan kredit pembalik `Rp -275.000.000` (Mei 2022), dengan koreksi `Rp 45.045` (Desember 2022) sehingga saldo akhir neto `Rp 0`.
   - **Tindak lanjut:** Tarik buku besar / jurnal umum terkait pada tanggal/bulan tersebut untuk memastikan keabsahan dokumen sumber dan alasan pembalikan.
