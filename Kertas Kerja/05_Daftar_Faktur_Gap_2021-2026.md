# Daftar Faktur dengan Gap `Total − (Bayar + Piutang)` (2021–2026)

- **Kode KKP:** KKP-TAHAP2-FP-GAP
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Sumber Utama:** CSV hasil ekstraksi `data accurate/faktur_penjualan/csv/` dan ringkasan `Kertas Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md`
- **Status Bukti:** `[TERVERIFIKASI]` *(angka selisih dihitung 1 kali per `Nomor #` faktur dari data Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab gap perlu disandingkan dengan Retur Penjualan, Kredit Memo, Rincian Penerimaan Penjualan, dan Rekening Koran Bank asli)*
- **Kriteria Filter:** `|Total Faktur − (Pembayaran + Piutang + Piutang Pajak)| > Rp 1,00`

---

## Ringkasan per Tahun

| Tahun | Jumlah Faktur Gap | Total Gap `Total − (Bayar+Piutang)` | Status Ekstraksi |
| :---: | ---: | ---: | :--- |
| **2026** | 50 | Rp 92.936.360,19 | `[TERVERIFIKASI]` — Diekstrak dari CSV |
| **2025** | 87 | Rp 193.404.129,93 | `[TERVERIFIKASI]` — Diekstrak dari CSV |
| **2024** | 107 | Rp 228.915.447,26 | `[TERVERIFIKASI]` — Diekstrak dari CSV |
| **2023** | 92 | Rp 752.628.668,55 | `[TERVERIFIKASI]` — Diekstrak dari CSV |
| **2022** | 153 | Rp 651.624.858,26 | `[TERVERIFIKASI]` — Diekstrak dari CSV |
| **2021** | 232 | Rp 892.209.486,20 | `[TERVERIFIKASI]` — Diekstrak dari CSV |

---
## Tahun 2026 (50 Faktur — Rp 92.936.360,19)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/08/2026/00017` | 2026-08-03 | Toko Paramita | Sales 2 | `Lunas` | Rp 6.525.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.525.000,00** |
| 2 | `INV/12/2026/00071` | 2026-12-05 | PT THEA THEO STATIONARY | Sales 2 | `Lunas` | Rp 5.998.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.998.125,00** |
| 3 | `INV/03/2026/00166` | 2026-03-30 | ASIA FOTO | Heroson Widjaja | `Lunas` | Rp 131.692.920,00 | Rp 126.652.920,00 | Rp 0,00 | Rp 0,00 | **Rp 5.040.000,00** |
| 4 | `INV/09/2026/00019` | 2026-09-01 | Sinar Timur | Sales 4 | `Lunas` | Rp 5.012.766,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.012.766,00** |
| 5 | `INV/02/2026/00132` | 2026-02-09 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 4.651.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.651.200,00** |
| 6 | `INV/04/2026/00256` | 2026-04-18 | Ridwan Irfandi | Sales 1 | `Lunas` | Rp 4.584.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.584.000,00** |
| 7 | `INV/12/2026/00101` | 2026-12-09 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Belum Lunas` | Rp 46.908.378,00 | Rp 0,00 | Rp 43.531.128,00 | Rp 0,00 | **Rp 3.377.250,00** |
| 8 | `INV/09/2026/00282` | 2026-09-18 | CYRUS CV | Sales 4 | `Lunas` | Rp 3.280.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.280.500,00** |
| 9 | `INV/07/2026/00155` | 2026-07-10 | Tunsiang | Sales 4 | `Lunas` | Rp 3.028.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.028.125,00** |
| 10 | `INV/02/2026/00031` | 2026-02-03 | Toko Alisa Stationery | Sales 1 | `Lunas` | Rp 3.000.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.000.000,00** |
| 11 | `INV/02/2026/00186` | 2026-02-12 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 2.970.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.970.000,00** |
| 12 | `INV/01/2026/00019` | 2026-01-06 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 6.689.709,83 | Rp 3.782.619,83 | Rp 0,00 | Rp 0,00 | **Rp 2.907.090,00** |
| 13 | `INV/10/2026/00343` | 2026-10-27 | PT Cinter Belosa Jaya | Heroson Widjaja | `Belum Lunas` | Rp 21.626.195,25 | Rp 0,00 | Rp 18.817.895,25 | Rp 0,00 | **Rp 2.808.300,00** |
| 14 | `INV/04/2026/00317` | 2026-04-23 | Triple B | Sales 1 | `Lunas` | Rp 2.721.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.721.600,00** |
| 15 | `INV/05/2026/00034` | 2026-05-05 | Tunsiang | Sales 4 | `Lunas` | Rp 2.418.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.418.900,00** |
| 16 | `INV/01/2026/00390` | 2026-01-31 | CV Cahaya Banten Bersama | Sales 4 | `Lunas` | Rp 2.037.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.037.600,00** |
| 17 | `INV/07/2026/00399` | 2026-07-24 | Tunas Baru | Sales 3 | `Lunas` | Rp 1.813.512,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.813.512,00** |
| 18 | `INV/07/2026/00238` | 2026-07-15 | Laguna | Sales 4 | `Lunas` | Rp 1.789.650,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.789.650,00** |
| 19 | `INV/08/2026/00351` | 2026-08-27 | Toko Moric | Sales 2 | `Lunas` | Rp 1.446.480,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.446.480,00** |
| 20 | `INV/01/2026/00372` | 2026-01-30 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 23.750.331,38 | Rp 22.339.581,38 | Rp 0,00 | Rp 0,00 | **Rp 1.410.750,00** |
| 21 | `INV/05/2026/00196` | 2026-05-20 | PT.BAZIC BANGKIT INDONESIA | Sales 2 | `Lunas` | Rp 6.776.850,00 | Rp 5.404.350,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 22 | `INV/05/2026/00198` | 2026-05-20 | PT.BAZIC BANGKIT INDONESIA | Sales 2 | `Lunas` | Rp 6.173.850,00 | Rp 4.801.350,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 23 | `INV/06/2026/00148` | 2026-06-11 | Citra Stationary | Sales 2 | `Belum Lunas` | Rp 3.981.750,00 | Rp 0,00 | Rp 2.676.750,00 | Rp 0,00 | **Rp 1.305.000,00** |
| 24 | `INV/05/2026/00189` | 2026-05-19 | MARISCA CITRA PRATAMA CV. | Sales 4 | `Lunas` | Rp 5.061.250,00 | Rp 3.805.750,00 | Rp 0,00 | Rp 0,00 | **Rp 1.255.500,00** |
| 25 | `INV/07/2026/00278` | 2026-07-17 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 22.775.360,10 | Rp 21.540.740,10 | Rp 0,00 | Rp 0,00 | **Rp 1.234.620,00** |
| 26 | `INV/11/2026/00338` | 2026-11-28 | SURYA MAS PERKASA CV. | Sales 1 | `Lunas` | Rp 1.197.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.197.000,00** |
| 27 | `INV/07/2026/00021` | 2026-07-02 | CV. Merdeka | Sales 2 | `Lunas` | Rp 2.598.750,00 | Rp 1.404.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.194.750,00** |
| 28 | `INV/08/2026/00261` | 2026-08-20 | PT Arema Makmur Bersaudara | Sales 4 | `Lunas` | Rp 1.111.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.111.500,00** |
| 29 | `INV/04/2026/00187` | 2026-04-14 | CV CITA KARSA BALYA | Sales 3 | `Lunas` | Rp 1.093.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.093.500,00** |
| 30 | `INV/02/2026/00296` | 2026-02-23 | PT Arema Makmur Bersaudara | Sales 4 | `Lunas` | Rp 3.682.192,00 | Rp 2.616.592,00 | Rp 0,00 | Rp 0,00 | **Rp 1.065.600,00** |
| 31 | `INV/01/2026/00378` | 2026-01-30 | BINTANG GEMILANG STATIONERY | Sales 1 | `Lunas` | Rp 1.008.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.008.000,00** |
| 32 | `INV/01/2026/00166` | 2026-01-15 | Aniva Stationery | Sales 2 | `Lunas` | Rp 14.454.008,50 | Rp 13.455.008,50 | Rp 0,00 | Rp 0,00 | **Rp 999.000,00** |
| 33 | `INV/02/2026/00311` | 2026-02-24 | Multi Guna | Sales 2 | `Lunas` | Rp 2.462.400,00 | Rp 1.490.400,00 | Rp 0,00 | Rp 0,00 | **Rp 972.000,00** |
| 34 | `INV/03/2026/00172` | 2026-03-30 | Surya Stationery | Sales 1 | `Lunas` | Rp 1.954.600,00 | Rp 1.031.200,00 | Rp 0,00 | Rp 0,00 | **Rp 923.400,00** |
| 35 | `INV/10/2026/00217` | 2026-10-15 | DWITAMA SENTOSA PT. | Sales 1 | `Lunas` | Rp 909.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 909.900,00** |
| 36 | `INV/10/2026/00284` | 2026-10-21 | Toko Prima Stationery | Sales 2 | `Belum Lunas` | Rp 1.376.400,00 | Rp 0,00 | Rp 521.400,00 | Rp 0,00 | **Rp 855.000,00** |
| 37 | `INV/04/2026/00100` | 2026-04-09 | SAUDARA, TK | Sales 2 | `Lunas` | Rp 1.785.349,44 | Rp 966.026,88 | Rp 0,00 | Rp 0,00 | **Rp 819.322,56** |
| 38 | `INV/07/2026/00388` | 2026-07-24 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 23.328.149,93 | Rp 22.518.571,80 | Rp 0,00 | Rp 0,00 | **Rp 809.578,12** |
| 39 | `INV/07/2026/00231` | 2026-07-15 | Subur, Tk | Sales 2 | `Lunas` | Rp 2.874.840,00 | Rp 2.175.000,00 | Rp 0,00 | Rp 0,00 | **Rp 699.840,00** |
| 40 | `INV/05/2026/00074` | 2026-05-08 | Toko Aida | Sales 2 | `Lunas` | Rp 668.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 668.800,00** |
| 41 | `INV/12/2026/00084` | 2026-12-07 | PT. SALVATOR INTI PRATAMA | Sales 1 | `Lunas` | Rp 651.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 651.750,00** |
| 42 | `INV/01/2026/00075` | 2026-01-09 | Toko Garuda Jaya | Sales 4 | `Lunas` | Rp 7.082.000,00 | Rp 6.474.500,00 | Rp 0,00 | Rp 0,00 | **Rp 607.500,00** |
| 43 | `INV/01/2026/00242` | 2026-01-22 | Toko Moric | Sales 2 | `Lunas` | Rp 574.560,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 574.560,00** |
| 44 | `INV/02/2026/00271` | 2026-02-20 | ATK GOLDEN | Sales 2 | `Lunas` | Rp 2.196.288,00 | Rp 1.647.216,00 | Rp 0,00 | Rp 0,00 | **Rp 549.072,00** |
| 45 | `INV/02/2026/00281` | 2026-02-20 | ATK GOLDEN | Sales 2 | `Lunas` | Rp 549.072,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 549.072,00** |
| 46 | `INV/03/2026/00087` | 2026-03-07 | Ridwan Irfandi | Sales 1 | `Lunas` | Rp 540.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 540.000,00** |
| 47 | `INV/12/2026/00107` | 2026-12-09 | Toko Hen Hen | Sales 1 | `Lunas` | Rp 513.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 513.000,00** |
| 48 | `INV/04/2026/00143` | 2026-04-10 | Gajah Mada ( Serang ) | Sales 4 | `Lunas` | Rp 8.634.255,00 | Rp 8.146.185,00 | Rp 0,00 | Rp 0,00 | **Rp 488.070,00** |
| 49 | `INV/01/2026/00060` | 2026-01-08 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 966.322,50 | Rp 514.545,00 | Rp 0,00 | Rp 0,00 | **Rp 451.777,50** |
| 50 | `INV/10/2026/00270` | 2026-10-20 | CV SALVATORE INTI PRATAMA | Sales 1 | `Lunas` | Rp 323.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 323.400,00** |

## Tahun 2025 (87 Faktur — Rp 193.404.129,93)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/03/2025/00144` | 2025-03-17 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 21.945.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 21.945.000,00** |
| 2 | `INV/09/2025/00404` | 2025-09-30 | Gallery Stationery | Sales 4 | `Lunas` | Rp 53.324.150,10 | Rp 40.293.275,10 | Rp 0,00 | Rp 0,00 | **Rp 13.030.875,00** |
| 3 | `INV/03/2025/00208` | 2025-03-26 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 10.431.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 10.431.000,00** |
| 4 | `INV/05/2025/00360` | 2025-05-31 | KALAWATU PRIMA | Sales 1 | `Lunas` | Rp 18.681.750,00 | Rp 9.340.875,00 | Rp 0,00 | Rp 0,00 | **Rp 9.340.875,00** |
| 5 | `INV/04/2025/00157` | 2025-04-22 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 8.894.778,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 8.894.778,75** |
| 6 | `INV/05/2025/00297` | 2025-05-27 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 6.075.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.075.000,00** |
| 7 | `INV/12/2025/00168` | 2025-12-13 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 30.078.945,00 | Rp 24.037.357,50 | Rp 0,00 | Rp 0,00 | **Rp 6.041.587,50** |
| 8 | `INV/08/2025/00386` | 2025-08-22 | RINI STATIONARY | Sales 4 | `Lunas` | Rp 5.495.853,60 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.495.853,60** |
| 9 | `INV/05/2025/00292` | 2025-05-27 | LESMIGO 3 | Sales 4 | `Lunas` | Rp 5.187.836,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.187.836,00** |
| 10 | `INV/10/2025/00367` | 2025-10-29 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 35.200.788,75 | Rp 30.054.251,25 | Rp 0,00 | Rp 0,00 | **Rp 5.146.537,50** |
| 11 | `INV/10/2025/00076` | 2025-10-07 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 8.253.480,00 | Rp 3.716.280,00 | Rp 0,00 | Rp 0,00 | **Rp 4.537.200,00** |
| 12 | `INV/05/2025/00291` | 2025-05-27 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 26.670.091,00 | Rp 22.911.691,00 | Rp 0,00 | Rp 0,00 | **Rp 3.758.400,00** |
| 13 | `INV/02/2025/00100` | 2025-02-11 | Toko Kartika | Sales 1 | `Lunas` | Rp 5.793.100,00 | Rp 2.099.500,00 | Rp 0,00 | Rp 0,00 | **Rp 3.693.600,00** |
| 14 | `INV/03/2025/00169` | 2025-03-19 | SAMA SAMA SUNLI | Sales 2 | `Lunas` | Rp 7.020.000,00 | Rp 3.465.000,00 | Rp 0,00 | Rp 0,00 | **Rp 3.555.000,00** |
| 15 | `INV/04/2025/00247` | 2025-04-30 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 8.430.228,00 | Rp 5.120.352,00 | Rp 0,00 | Rp 0,00 | **Rp 3.309.876,00** |
| 16 | `INV/11/2025/00131` | 2025-11-13 | PAGI Stationery | Sales 3 | `Lunas` | Rp 4.602.080,00 | Rp 1.308.800,00 | Rp 0,00 | Rp 0,00 | **Rp 3.293.280,00** |
| 17 | `INV/06/2025/00190` | 2025-06-18 | Toko SUMBER | Sales 3 | `Lunas` | Rp 2.700.480,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.700.480,00** |
| 18 | `INV/03/2025/00045` | 2025-03-06 | PD Trijaya Stationery | Sales 1 | `Lunas` | Rp 2.639.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.639.250,00** |
| 19 | `INV/11/2025/00007` | 2025-11-03 | Toko Duta 2000 | Sales 3 | `Lunas` | Rp 2.619.648,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.619.648,00** |
| 20 | `INV/05/2025/00296` | 2025-05-27 | Toko Prima Stationery | Sales 2 | `Lunas` | Rp 2.604.560,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.604.560,00** |
| 21 | `INV/10/2025/00405` | 2025-10-31 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 15.158.686,95 | Rp 12.585.418,20 | Rp 0,00 | Rp 0,00 | **Rp 2.573.268,75** |
| 22 | `INV/03/2025/00120` | 2025-03-13 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 8.092.435,00 | Rp 5.788.660,00 | Rp 0,00 | Rp 0,00 | **Rp 2.303.775,00** |
| 23 | `INV/12/2025/00215` | 2025-12-18 | Tunsiang | Sales 4 | `Lunas` | Rp 2.133.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.133.000,00** |
| 24 | `INV/12/2025/00279` | 2025-12-24 | Duta Stationery (Tangerang) | Sales 2 | `Lunas` | Rp 7.191.234,00 | Rp 5.078.574,00 | Rp 0,00 | Rp 0,00 | **Rp 2.112.660,00** |
| 25 | `INV/08/2025/00466` | 2025-08-26 | Toko Paramita | Sales 2 | `Lunas` | Rp 1.973.520,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.973.520,00** |
| 26 | `INV/08/2025/00246` | 2025-08-13 | Subur Rezeki | Sales 4 | `Lunas` | Rp 3.380.592,00 | Rp 1.522.128,00 | Rp 0,00 | Rp 0,00 | **Rp 1.858.464,00** |
| 27 | `INV/07/2025/00037` | 2025-07-02 | ALESH STATIONERY | Sales 1 | `Lunas` | Rp 2.400.300,00 | Rp 604.800,00 | Rp 0,00 | Rp 0,00 | **Rp 1.795.500,00** |
| 28 | `INV/12/2025/00294` | 2025-12-26 | Shelo Stationery & Fotocopy | Sales 4 | `Lunas` | Rp 13.580.556,10 | Rp 11.790.556,90 | Rp 0,00 | Rp 0,00 | **Rp 1.789.999,20** |
| 29 | `INV/08/2025/00346` | 2025-08-20 | TOKO ABADI | Sales 2 | `Lunas` | Rp 8.852.055,00 | Rp 7.084.230,00 | Rp 0,00 | Rp 0,00 | **Rp 1.767.825,00** |
| 30 | `INV/09/2025/00203` | 2025-09-15 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Belum Lunas` | Rp 2.831.490,00 | Rp 2.831.490,00 | Rp -1.712.700,00 | Rp 0,00 | **Rp 1.712.700,00** |
| 31 | `INV/12/2025/00177` | 2025-12-15 | Toko Sinar Prima | Sales 2 | `Lunas` | Rp 1.694.304,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.694.304,00** |
| 32 | `INV/05/2025/00293` | 2025-05-27 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 1.675.572,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.675.572,00** |
| 33 | `INV/05/2025/00318` | 2025-05-28 | Sinar Kota | Sales 3 | `Lunas` | Rp 1.584.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.584.000,00** |
| 34 | `INV/08/2025/00512` | 2025-08-28 | STAR PRINT | Sales 3 | `Lunas` | Rp 1.464.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 35 | `INV/08/2025/00513` | 2025-08-28 | SADULUR ARENA | Sales 3 | `Lunas` | Rp 1.464.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 36 | `INV/07/2025/00234` | 2025-07-14 | ALESH STATIONERY | Sales 1 | `Lunas` | Rp 3.005.640,00 | Rp 1.580.040,00 | Rp 0,00 | Rp 0,00 | **Rp 1.425.600,00** |
| 37 | `INV/09/2025/00280` | 2025-09-19 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 1.393.920,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.393.920,00** |
| 38 | `INV/06/2025/00183` | 2025-06-18 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 8.315.160,00 | Rp 6.924.360,00 | Rp 0,00 | Rp 0,00 | **Rp 1.390.800,00** |
| 39 | `INV/08/2025/00524` | 2025-08-28 | TOKO ABADI | Sales 2 | `Lunas` | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 40 | `INV/10/2025/00364` | 2025-10-29 | SAUDARA, TK | Sales 2 | `Lunas` | Rp 1.304.160,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.304.160,00** |
| 41 | `INV/09/2025/00142` | 2025-09-10 | PT. SALVATOR INTI PRATAMA | Sales 1 | `Lunas` | Rp 1.280.812,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.280.812,50** |
| 42 | `INV/01/2025/00176` | 2025-01-14 | Target Jaya, Tk | Sales 2 | `Lunas` | Rp 11.921.100,00 | Rp 10.644.675,00 | Rp 0,00 | Rp 0,00 | **Rp 1.276.425,00** |
| 43 | `INV/06/2025/00289` | 2025-06-25 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 2.550.010,00 | Rp 1.354.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.196.010,00** |
| 44 | `INV/11/2025/00193` | 2025-11-18 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 1.179.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.179.900,00** |
| 45 | `INV/08/2025/00351` | 2025-08-21 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 3.340.800,00 | Rp 2.178.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.162.800,00** |
| 46 | `INV/06/2025/00329` | 2025-06-28 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 7.839.778,12 | Rp 6.696.750,00 | Rp 0,00 | Rp 0,00 | **Rp 1.143.028,12** |
| 47 | `INV/07/2025/00100` | 2025-07-05 | CV SALVATORE INTI PRATAMA | Sales 1 | `Lunas` | Rp 1.140.836,40 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.140.836,40** |
| 48 | `INV/03/2025/00139` | 2025-03-17 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 5.738.760,00 | Rp 4.610.160,00 | Rp 0,00 | Rp 0,00 | **Rp 1.128.600,00** |
| 49 | `INV/07/2025/00260` | 2025-07-15 | Multi Kreasi Stationery | Sales 3 | `Lunas` | Rp 1.054.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.054.500,00** |
| 50 | `INV/08/2025/00530` | 2025-08-29 | Dona Toko | Sales 4 | `Lunas` | Rp 18.380.340,00 | Rp 17.328.690,00 | Rp 0,00 | Rp 0,00 | **Rp 1.051.650,00** |
| 51 | `INV/10/2025/00195` | 2025-10-16 | MULIA STATIONARY (Psr Pagi) | Sales 1 | `Lunas` | Rp 1.970.640,00 | Rp 958.320,00 | Rp 0,00 | Rp 0,00 | **Rp 1.012.320,00** |
| 52 | `INV/07/2025/00428` | 2025-07-23 | Toko Maju Jaya Lestari | Sales 3 | `Lunas` | Rp 7.621.000,00 | Rp 6.622.000,00 | Rp 0,00 | Rp 0,00 | **Rp 999.000,00** |
| 53 | `INV/02/2025/00206` | 2025-02-19 | Multi Guna | Sales 2 | `Lunas` | Rp 962.550,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 962.550,00** |
| 54 | `INV/03/2025/00083` | 2025-03-11 | PT ANUGRAH MANUNGGAL SEJAHTERA | Sales 1 | `Lunas` | Rp 950.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 950.400,00** |
| 55 | `INV/01/2025/00318` | 2025-01-24 | Cahaya Surya | Heroson Widjaja | `Lunas` | Rp 5.840.496,00 | Rp 4.919.796,00 | Rp 0,00 | Rp 0,00 | **Rp 920.700,00** |
| 56 | `INV/07/2025/00397` | 2025-07-22 | PJ Paper Work | Sales 1 | `Lunas` | Rp 915.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 915.000,00** |
| 57 | `INV/07/2025/00017` | 2025-07-01 | SAMUDERA ATK | Sales 4 | `Lunas` | Rp 10.129.914,00 | Rp 9.228.978,00 | Rp 0,00 | Rp 0,00 | **Rp 900.936,00** |
| 58 | `INV/07/2025/00528` | 2025-07-28 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 2.985.660,00 | Rp 2.103.300,00 | Rp 0,00 | Rp 0,00 | **Rp 882.360,00** |
| 59 | `INV/07/2025/00405` | 2025-07-22 | Gallery Stationery | Sales 4 | `Lunas` | Rp 22.576.916,70 | Rp 21.736.622,70 | Rp 0,00 | Rp 0,00 | **Rp 840.294,00** |
| 60 | `INV/01/2025/00332` | 2025-01-24 | Tunas Jaya | Sales 1 | `Lunas` | Rp 799.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 799.200,00** |
| 61 | `INV/12/2025/00158` | 2025-12-12 | Toko Sinar Jaya | Sales 4 | `Lunas` | Rp 790.560,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 790.560,00** |
| 62 | `INV/08/2025/00275` | 2025-08-15 | Sinar Abadi Stationery | Sales 3 | `Lunas` | Rp 763.584,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 763.584,00** |
| 63 | `INV/07/2025/00068` | 2025-07-04 | Lisna Fotocopy | Sales 1 | `Lunas` | Rp 14.556.460,00 | Rp 13.807.210,00 | Rp 0,00 | Rp 0,00 | **Rp 749.250,00** |
| 64 | `INV/08/2025/00062` | 2025-08-04 | TOKO RAHMI | Sales 4 | `Lunas` | Rp 6.737.742,00 | Rp 6.039.792,00 | Rp 0,00 | Rp 0,00 | **Rp 697.950,00** |
| 65 | `INV/03/2025/00051` | 2025-03-07 | BLESS | Sales 4 | `Lunas` | Rp 690.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 690.000,00** |
| 66 | `INV/01/2025/00326` | 2025-01-24 | Tunas Jaya | Sales 1 | `Lunas` | Rp 680.760,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 680.760,00** |
| 67 | `INV/08/2025/00008` | 2025-08-01 | Tunas Baru | Sales 3 | `Lunas` | Rp 672.908,40 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 672.908,40** |
| 68 | `INV/08/2025/00357` | 2025-08-21 | Naga Sakti Stationery | Sales 1 | `Lunas` | Rp 615.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 615.600,00** |
| 69 | `INV/07/2025/00432` | 2025-07-23 | Mandes Fotocopy | Sales 2 | `Lunas` | Rp 612.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 612.000,00** |
| 70 | `INV/09/2025/00371` | 2025-09-26 | Toko Aida | Sales 2 | `Lunas` | Rp 603.979,20 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 603.979,20** |
| 71 | `INV/05/2025/00071` | 2025-05-07 | ALOYE STATIONERY | Sales 3 | `Lunas` | Rp 5.817.405,00 | Rp 5.224.905,00 | Rp 0,00 | Rp 0,00 | **Rp 592.500,00** |
| 72 | `INV/08/2025/00139` | 2025-08-07 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 576.576,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 576.576,00** |
| 73 | `INV/06/2025/00207` | 2025-06-19 | PD Jaya Sentosa | Sales 1 | `Lunas` | Rp 576.180,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 576.180,00** |
| 74 | `INV/11/2025/00147` | 2025-11-14 | Tunsiang | Sales 4 | `Lunas` | Rp 576.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 576.000,00** |
| 75 | `INV/10/2025/00238` | 2025-10-20 | CV. PRIMATAMA | Sales 1 | `Lunas` | Rp 524.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 524.400,00** |
| 76 | `INV/10/2025/00158` | 2025-10-13 | PT. SIGMA BERKAT SEJATI | Sales 1 | `Lunas` | Rp 512.325,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 512.325,00** |
| 77 | `INV/11/2025/00045` | 2025-11-06 | Tunsiang | Sales 4 | `Lunas` | Rp 486.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 486.000,00** |
| 78 | `INV/05/2025/00078` | 2025-05-08 | Toko ARIES | Sales 2 | `Lunas` | Rp 1.698.100,00 | Rp 1.262.500,00 | Rp 0,00 | Rp 0,00 | **Rp 435.600,00** |
| 79 | `INV/04/2025/00140` | 2025-04-21 | MAKMUR STATIONERY | Sales 4 | `Lunas` | Rp 6.103.204,00 | Rp 5.679.799,00 | Rp 0,00 | Rp 0,00 | **Rp 423.405,00** |
| 80 | `INV/09/2025/00113` | 2025-09-09 | Subur Rezeki | Sales 4 | `Lunas` | Rp 388.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 388.800,00** |
| 81 | `INV/05/2025/00103` | 2025-05-13 | Target Jaya, Tk | Sales 2 | `Lunas` | Rp 4.540.425,00 | Rp 4.206.300,00 | Rp 0,00 | Rp 0,00 | **Rp 334.125,00** |
| 82 | `INV/03/2025/00146` | 2025-03-17 | TB Surya Baru | Sales 2 | `Lunas` | Rp 309.375,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 309.375,00** |
| 83 | `INV/07/2025/00296` | 2025-07-17 | PT THEA THEO STATIONARY | Sales 2 | `Lunas` | Rp 14.374.688,50 | Rp 14.068.688,50 | Rp 0,00 | Rp 0,00 | **Rp 306.000,00** |
| 84 | `INV/07/2025/00433` | 2025-07-23 | KING MASTRO STATIONERY | Sales 2 | `Lunas` | Rp 1.279.800,00 | Rp 1.012.500,00 | Rp 0,00 | Rp 0,00 | **Rp 267.300,00** |
| 85 | `INV/09/2025/00011` | 2025-09-02 | Target Jaya, Tk | Sales 2 | `Lunas` | Rp 4.380.000,00 | Rp 4.234.200,00 | Rp 0,00 | Rp 0,00 | **Rp 145.800,00** |
| 86 | `INV/05/2025/00200` | 2025-05-21 | Toko Lestari | Sales 1 | `Lunas` | Rp 123.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 123.750,00** |
| 87 | `INV/05/2025/00356` | 2025-05-31 | ATK GOLDEN | Sales 2 | `Lunas` | Rp 61.875,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 61.875,00** |

## Tahun 2024 (107 Faktur — Rp 228.915.447,26)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/03/2024/00327` | 2024-03-26 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 20.353.275,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 20.353.275,00** |
| 2 | `INV/05/2024/00494` | 2024-05-20 | PT Cinter Belosa Jaya | Heroson Widjaja | `Lunas` | Rp 11.655.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 11.655.000,00** |
| 3 | `INV/08/2024/00071` | 2024-08-02 | Sinar Mas Stationery | Sales 4 | `Lunas` | Rp 10.023.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 10.023.750,00** |
| 4 | `INV/03/2024/00328` | 2024-03-28 | Mitra Agung | Sales 1 | `Lunas` | Rp 9.282.735,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 9.282.735,00** |
| 5 | `INV/03/2024/00111` | 2024-03-08 | Wijaya Stationery | Sales 4 | `Lunas` | Rp 7.336.980,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 7.336.980,00** |
| 6 | `INV/08/2024/00512` | 2024-08-23 | Florence,Tk | Sales 3 | `Lunas` | Rp 6.549.300,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.549.300,00** |
| 7 | `INV/08/2024/00513` | 2024-08-23 | Makmur Stationary (Bogor) | Sales 3 | `Lunas` | Rp 6.309.900,00 | Rp 525.825,00 | Rp 0,00 | Rp 0,00 | **Rp 5.784.075,00** |
| 8 | `INV/09/2024/00186` | 2024-09-11 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 34.220.933,25 | Rp 28.555.489,50 | Rp 0,00 | Rp 0,00 | **Rp 5.665.443,75** |
| 9 | `INV/08/2024/00522` | 2024-08-23 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 5.001.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.001.750,00** |
| 10 | `INV/10/2024/00185` | 2024-10-10 | Toko Hen Hen | Sales 1 | `Lunas` | Rp 4.885.650,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.885.650,00** |
| 11 | `INV/08/2024/00089` | 2024-08-05 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 16.094.100,00 | Rp 11.598.600,00 | Rp 0,00 | Rp 0,00 | **Rp 4.495.500,00** |
| 12 | `INV/12/2024/00191` | 2024-12-17 | Sumber Jaya Stationery | Sales 4 | `Lunas` | Rp 4.266.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.266.000,00** |
| 13 | `INV/09/2024/00079` | 2024-09-04 | Jaya Toko | Sales 1 | `Lunas` | Rp 4.187.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.187.700,00** |
| 14 | `INV/08/2024/00664` | 2024-08-31 | ISTANA ATK | Sales 1 | `Lunas` | Rp 4.117.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.117.500,00** |
| 15 | `INV/07/2024/00322` | 2024-07-12 | IDEP Toko | Heroson Widjaja | `Lunas` | Rp 4.882.500,00 | Rp 832.500,00 | Rp 0,00 | Rp 0,00 | **Rp 4.050.000,00** |
| 16 | `INV/09/2024/00252` | 2024-09-13 | Hon Fui | Sales 3 | `Lunas` | Rp 3.796.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.796.200,00** |
| 17 | `INV/05/2024/00039` | 2024-05-03 | Tunas Baru | Sales 3 | `Lunas` | Rp 3.693.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.693.600,00** |
| 18 | `INV/09/2024/00240` | 2024-09-13 | Hon Fui | Sales 3 | `Lunas` | Rp 3.134.430,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.134.430,00** |
| 19 | `INV/04/2024/00199` | 2024-04-26 | BINTANG GEMILANG STATIONERY | Sales 1 | `Lunas` | Rp 2.997.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.997.000,00** |
| 20 | `INV/09/2024/00106` | 2024-09-06 | Toko Lestari | Sales 1 | `Lunas` | Rp 2.997.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.997.000,00** |
| 21 | `INV/01/2024/00335` | 2024-01-25 | Sinar Kota | Sales 3 | `Lunas` | Rp 4.692.000,00 | Rp 1.876.800,00 | Rp 0,00 | Rp 0,00 | **Rp 2.815.200,00** |
| 22 | `INV/07/2024/00095` | 2024-07-02 | CV. Marta Stationary | Sales 1 | `Lunas` | Rp 2.781.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.781.600,00** |
| 23 | `INV/11/2024/00032` | 2024-11-04 | Kosambi jaya | Sales 2 | `Lunas` | Rp 8.535.000,00 | Rp 6.034.125,00 | Rp 0,00 | Rp 0,00 | **Rp 2.500.875,00** |
| 24 | `INV/08/2024/00011` | 2024-08-01 | Florence,Tk | Sales 3 | `Lunas` | Rp 2.453.850,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.453.850,00** |
| 25 | `INV/09/2024/00480` | 2024-09-27 | Makmur (cibinong) | Sales 3 | `Lunas` | Rp 2.359.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.359.800,00** |
| 26 | `INV/08/2024/00090` | 2024-08-05 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 18.674.043,75 | Rp 16.343.043,75 | Rp 0,00 | Rp 0,00 | **Rp 2.331.000,00** |
| 27 | `INV/06/2024/00267` | 2024-06-18 | PT JADIKA VISI MULIA | Sales 4 | `Lunas` | Rp 2.328.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 28 | `INV/10/2024/00019` | 2024-10-01 | TOKO ABADI | Sales 2 | `Lunas` | Rp 2.328.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 29 | `INV/10/2024/00164` | 2024-10-09 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 7.661.250,00 | Rp 5.332.500,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 30 | `INV/09/2024/00350` | 2024-09-20 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 12.475.650,00 | Rp 10.244.400,00 | Rp 0,00 | Rp 0,00 | **Rp 2.231.250,00** |
| 31 | `INV/11/2024/00030` | 2024-11-04 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 2.812.968,75 | Rp 581.718,75 | Rp 0,00 | Rp 0,00 | **Rp 2.231.250,00** |
| 32 | `INV/12/2024/00003` | 2024-12-02 | Toko 21 | Sales 2 | `Lunas` | Rp 5.631.768,00 | Rp 3.464.856,00 | Rp 0,00 | Rp 0,00 | **Rp 2.166.912,00** |
| 33 | `INV/12/2024/00138` | 2024-12-12 | KENCANA INSAN MANDIRI PT. | Sales 3 | `Lunas` | Rp 13.514.750,00 | Rp 11.438.000,00 | Rp 0,00 | Rp 0,00 | **Rp 2.076.750,00** |
| 34 | `INV/01/2024/00342` | 2024-01-25 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 8.108.805,00 | Rp 6.040.875,00 | Rp 0,00 | Rp 0,00 | **Rp 2.067.930,00** |
| 35 | `INV/09/2024/00265` | 2024-09-13 | Mandes Fotocopy | Sales 2 | `Lunas` | Rp 2.067.696,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.067.696,00** |
| 36 | `INV/01/2024/00310` | 2024-01-23 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 8.634.195,00 | Rp 6.657.345,00 | Rp 0,00 | Rp 0,00 | **Rp 1.976.850,00** |
| 37 | `INV/07/2024/00619` | 2024-07-23 | Ekso Stationery | Sales 2 | `Lunas` | Rp 1.944.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.944.000,00** |
| 38 | `INV/09/2024/00228` | 2024-09-12 | Super Media | Sales 4 | `Lunas` | Rp 1.944.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.944.000,00** |
| 39 | `INV/04/2024/00101` | 2024-04-20 | PT. SALVATOR INTI PRATAMA | Sales 1 | `Lunas` | Rp 1.901.280,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.901.280,00** |
| 40 | `INV/09/2024/00453` | 2024-09-25 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 1.898.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.898.100,00** |
| 41 | `INV/07/2024/00583` | 2024-07-22 | BLESS | Sales 4 | `Lunas` | Rp 1.822.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.822.500,00** |
| 42 | `INV/08/2024/00277` | 2024-08-13 | Aniva Stationery | Sales 2 | `Lunas` | Rp 1.822.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.822.500,00** |
| 43 | `INV/08/2024/00504` | 2024-08-22 | Toko Hen Hen | Sales 1 | `Lunas` | Rp 1.755.101,25 | Rp 68.827,50 | Rp 0,00 | Rp 0,00 | **Rp 1.686.273,75** |
| 44 | `INV/01/2024/00391` | 2024-01-30 | Toko Sinar Jaya | Sales 4 | `Lunas` | Rp 1.540.320,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.540.320,00** |
| 45 | `INV/12/2024/00259` | 2024-12-20 | PT Vina General | Sales 1 | `Lunas` | Rp 1.504.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.504.800,00** |
| 46 | `INV/08/2024/00476` | 2024-08-21 | TOKO ABADI | Sales 2 | `Lunas` | Rp 2.508.000,00 | Rp 1.044.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 47 | `INV/06/2024/00117` | 2024-06-07 | Eropa Degital | Sales 4 | `Lunas` | Rp 1.390.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.390.800,00** |
| 48 | `INV/10/2024/00263` | 2024-10-15 | JAYA COMPUTER | Sales 4 | `Lunas` | Rp 5.453.520,00 | Rp 4.062.720,00 | Rp 0,00 | Rp 0,00 | **Rp 1.390.800,00** |
| 49 | `INV/08/2024/00207` | 2024-08-07 | Sukses Stationery | Sales 4 | `Lunas` | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 50 | `INV/09/2024/00360` | 2024-09-20 | CV. Merdeka | Sales 2 | `Lunas` | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 51 | `INV/11/2024/00339` | 2024-11-25 | Toko Duta 18 | Sales 2 | `Lunas` | Rp 3.817.500,00 | Rp 2.445.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 52 | `INV/02/2024/00100` | 2024-02-07 | Tunsiang | Sales 4 | `Lunas` | Rp 3.952.800,00 | Rp 2.635.200,00 | Rp 0,00 | Rp 0,00 | **Rp 1.317.600,00** |
| 53 | `INV/09/2024/00007` | 2024-09-02 | Toko Ikhlas | Sales 3 | `Lunas` | Rp 1.242.144,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.242.144,00** |
| 54 | `INV/08/2024/00077` | 2024-08-02 | Sinar Mas Stationery | Sales 4 | `Lunas` | Rp 1.215.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.215.000,00** |
| 55 | `INV/11/2024/00290` | 2024-11-21 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 2.312.250,00 | Rp 1.115.250,00 | Rp 0,00 | Rp 0,00 | **Rp 1.197.000,00** |
| 56 | `INV/04/2024/00100` | 2024-04-20 | PT. SALVATOR INTI PRATAMA | Sales 1 | `Lunas` | Rp 1.188.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.188.000,00** |
| 57 | `INV/07/2024/00067` | 2024-07-03 | Toko Salam | Sales 3 | `Lunas` | Rp 1.179.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.179.900,00** |
| 58 | `INV/05/2024/00353` | 2024-05-24 | CV CITA KARSA BALYA | Sales 3 | `Lunas` | Rp 4.416.375,00 | Rp 3.252.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.164.375,00** |
| 59 | `INV/06/2024/00097` | 2024-06-06 | SAMA SAMA SUNLI | Sales 2 | `Lunas` | Rp 1.163.437,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.163.437,50** |
| 60 | `INV/11/2024/00243` | 2024-11-18 | Target Jaya, Tk | Sales 2 | `Lunas` | Rp 3.176.550,00 | Rp 2.013.750,00 | Rp 0,00 | Rp 0,00 | **Rp 1.162.800,00** |
| 61 | `INV/10/2024/00520` | 2024-10-31 | Djuwita Halim - Jakarta | Sales 1 | `Lunas` | Rp 1.113.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.113.750,00** |
| 62 | `INV/08/2024/00108` | 2024-08-05 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 4.294.722,00 | Rp 3.188.437,50 | Rp 0,00 | Rp 0,00 | **Rp 1.106.284,50** |
| 63 | `INV/09/2024/00084` | 2024-09-05 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 2.538.409,50 | Rp 1.432.125,00 | Rp 0,00 | Rp 0,00 | **Rp 1.106.284,50** |
| 64 | `INV/07/2024/00453` | 2024-07-17 | PT.BAZIC BANGKIT INDONESIA | Sales 2 | `Lunas` | Rp 4.771.125,00 | Rp 3.746.475,00 | Rp 0,00 | Rp 0,00 | **Rp 1.024.650,00** |
| 65 | `INV/07/2024/00047` | 2024-07-02 | Tunas Jaya | Sales 1 | `Lunas` | Rp 6.916.320,00 | Rp 5.904.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.012.320,00** |
| 66 | `INV/05/2024/00014` | 2024-05-07 | Atlanta Stationery | Sales 1 | `Lunas` | Rp 999.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 999.000,00** |
| 67 | `INV/05/2024/00103` | 2024-05-07 | Atlanta Stationery | Sales 1 | `Lunas` | Rp 999.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 999.000,00** |
| 68 | `INV/07/2024/00620` | 2024-07-23 | Ekso Stationery | Sales 2 | `Lunas` | Rp 993.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 993.600,00** |
| 69 | `INV/08/2024/00606` | 2024-08-28 | Tanoko Toko | Sales 3 | `Lunas` | Rp 990.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 990.000,00** |
| 70 | `INV/08/2024/00481` | 2024-08-21 | Toko Paramita | Sales 2 | `Lunas` | Rp 1.312.320,00 | Rp 373.920,00 | Rp 0,00 | Rp 0,00 | **Rp 938.400,00** |
| 71 | `INV/10/2024/00021` | 2024-10-01 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 4.033.700,00 | Rp 3.129.300,00 | Rp 0,00 | Rp 0,00 | **Rp 904.400,00** |
| 72 | `INV/05/2024/00460` | 2024-05-28 | Target Jaya, Tk | Sales 2 | `Lunas` | Rp 892.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 892.500,00** |
| 73 | `INV/09/2024/00418` | 2024-09-25 | Kancil Jaya | Sales 1 | `Lunas` | Rp 864.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 864.000,00** |
| 74 | `INV/11/2024/00251` | 2024-11-19 | Harapan Kita | Sales 1 | `Lunas` | Rp 847.440,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 847.440,00** |
| 75 | `INV/08/2024/00482` | 2024-08-21 | Toko Prima Stationery | Sales 2 | `Lunas` | Rp 828.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 828.000,00** |
| 76 | `INV/07/2024/00724` | 2024-07-25 | Toko Selecta | Sales 3 | `Lunas` | Rp 821.760,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 821.760,00** |
| 77 | `INV/05/2024/00443` | 2024-05-29 | Tunas Baru | Sales 3 | `Lunas` | Rp 792.053,76 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 792.053,76** |
| 78 | `INV/12/2024/00261` | 2024-12-20 | PT Vina General | Sales 1 | `Lunas` | Rp 752.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 752.400,00** |
| 79 | `INV/08/2024/00274` | 2024-08-13 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 749.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 749.250,00** |
| 80 | `INV/10/2024/00472` | 2024-10-28 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 749.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 749.250,00** |
| 81 | `INV/01/2024/00387` | 2024-01-30 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 714.150,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 714.150,00** |
| 82 | `INV/12/2024/00281` | 2024-12-23 | Kosambi jaya | Sales 2 | `Lunas` | Rp 2.343.150,00 | Rp 1.631.362,50 | Rp 0,00 | Rp 0,00 | **Rp 711.787,50** |
| 83 | `INV/08/2024/00651` | 2024-08-30 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 11.854.815,00 | Rp 11.153.565,00 | Rp 0,00 | Rp 0,00 | **Rp 701.250,00** |
| 84 | `INV/09/2024/00474` | 2024-09-27 | TB Nirwana Agung | Sales 4 | `Lunas` | Rp 2.768.906,25 | Rp 2.067.656,25 | Rp 0,00 | Rp 0,00 | **Rp 701.250,00** |
| 85 | `INV/10/2024/00166` | 2024-10-09 | Mandes Fotocopy | Sales 2 | `Lunas` | Rp 682.560,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 682.560,00** |
| 86 | `INV/07/2024/00208` | 2024-07-09 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 624.720,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 624.720,00** |
| 87 | `INV/09/2024/00203` | 2024-09-11 | Kancil Jaya | Sales 1 | `Lunas` | Rp 624.720,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 624.720,00** |
| 88 | `INV/05/2024/00087` | 2024-05-07 | Aneka Baru | Sales 4 | `Lunas` | Rp 617.625,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 617.625,00** |
| 89 | `INV/07/2024/00133` | 2024-07-05 | Toko 21 | Sales 2 | `Lunas` | Rp 615.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 615.600,00** |
| 90 | `INV/08/2024/00154` | 2024-08-07 | Ratu Cemerlang | Sales 4 | `Lunas` | Rp 593.484,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 593.484,00** |
| 91 | `INV/07/2024/00247` | 2024-07-10 | Multi Guna | Sales 2 | `Lunas` | Rp 588.240,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 588.240,00** |
| 92 | `INV/05/2024/00057` | 2024-05-06 | SAMUDERA ATK | Sales 4 | `Lunas` | Rp 562.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 562.500,00** |
| 93 | `INV/05/2024/00082` | 2024-05-06 | SAMUDERA ATK | Sales 4 | `Lunas` | Rp 531.360,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 531.360,00** |
| 94 | `INV/09/2024/00259` | 2024-09-13 | Sanu Putro Stationary | Sales 3 | `Lunas` | Rp 528.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 528.000,00** |
| 95 | `INV/01/2024/00408` | 2024-01-31 | Makmur Stationary (Bogor) | Sales 3 | `Lunas` | Rp 39.042.540,00 | Rp 38.516.715,00 | Rp 0,00 | Rp 0,00 | **Rp 525.825,00** |
| 96 | `INV/07/2024/00541` | 2024-07-20 | TOKO ABADI | Sales 2 | `Lunas` | Rp 513.456,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 513.456,00** |
| 97 | `INV/03/2024/00259` | 2024-03-21 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 742.500,00 | Rp 247.500,00 | Rp 0,00 | Rp 0,00 | **Rp 495.000,00** |
| 98 | `INV/08/2024/00643` | 2024-08-30 | Inti Jaya | Sales 1 | `Lunas` | Rp 470.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 470.250,00** |
| 99 | `INV/08/2024/00369` | 2024-08-13 | Aniva Stationery | Sales 2 | `Lunas` | Rp 465.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 465.750,00** |
| 100 | `INV/07/2024/00259` | 2024-07-11 | Naga Sakti Stationery | Sales 1 | `Lunas` | Rp 2.775.000,00 | Rp 2.328.750,00 | Rp 0,00 | Rp 0,00 | **Rp 446.250,00** |
| 101 | `INV/08/2024/00528` | 2024-08-23 | Toko Duta 18 | Sales 2 | `Lunas` | Rp 4.757.625,00 | Rp 4.311.375,00 | Rp 0,00 | Rp 0,00 | **Rp 446.250,00** |
| 102 | `INV/08/2024/00455` | 2024-08-21 | Tunas Baru | Sales 3 | `Lunas` | Rp 373.920,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 373.920,00** |
| 103 | `INV/10/2024/00061` | 2024-10-03 | Inti Jaya | Sales 1 | `Lunas` | Rp 350.550,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 350.550,00** |
| 104 | `INV/07/2024/00485` | 2024-07-18 | BLESS | Sales 4 | `Lunas` | Rp 3.034.500,00 | Rp 2.689.500,00 | Rp 0,00 | Rp 0,00 | **Rp 345.000,00** |
| 105 | `INV/12/2024/00109` | 2024-12-10 | Mandes Fotocopy | Sales 2 | `Lunas` | Rp 272.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 272.250,00** |
| 106 | `INV/09/2024/00019` | 2024-09-02 | AA | Heroson Widjaja | `Lunas` | Rp 1.276.987,50 | Rp 1.064.587,50 | Rp 0,00 | Rp 0,00 | **Rp 212.400,00** |
| 107 | `INV/06/2024/00104` | 2024-06-06 | PT.BAZIC BANGKIT INDONESIA | Sales 2 | `Lunas` | Rp 2.025.000,00 | Rp 1.885.275,00 | Rp 0,00 | Rp 0,00 | **Rp 139.725,00** |

## Tahun 2023 (92 Faktur — Rp 752.628.668,55)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/02/2023/00065` | 2023-02-02 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 375.000.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 375.000.000,00** |
| 2 | `INV/02/2023/00066` | 2023-02-02 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 95.750.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 95.750.000,00** |
| 3 | `INV/06/2023/00201` | 2023-06-17 | Megah Jaya Global | Sales 1 | `Lunas` | Rp 48.250.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 48.250.000,00** |
| 4 | `INV/01/2023/00024` | 2023-01-03 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 29.291.625,00 | Rp 1.235.250,00 | Rp 0,00 | Rp 0,00 | **Rp 28.056.375,00** |
| 5 | `INV/01/2023/00112` | 2023-01-10 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 25.479.562,50 | Rp 13.299.187,50 | Rp 0,00 | Rp 0,00 | **Rp 12.180.375,00** |
| 6 | `INV/08/2023/00095` | 2023-08-07 | Megah Jaya Global | Sales 1 | `Lunas` | Rp 13.255.920,00 | Rp 1.575.936,00 | Rp 0,00 | Rp 0,00 | **Rp 11.679.984,00** |
| 7 | `INV/09/2023/00257` | 2023-09-19 | Megah Jaya Global | Sales 1 | `Lunas` | Rp 10.853.370,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 10.853.370,00** |
| 8 | `INV/07/2023/00425` | 2023-07-27 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 12.203.654,40 | Rp 3.536.006,40 | Rp 0,00 | Rp 0,00 | **Rp 8.667.648,00** |
| 9 | `INV/10/2023/00455` | 2023-10-31 | Hon Fui | Sales 3 | `Lunas` | Rp 12.624.930,00 | Rp 5.226.187,50 | Rp 0,00 | Rp 0,00 | **Rp 7.398.742,50** |
| 10 | `INV/05/2023/00133` | 2023-05-12 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 7.361.550,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 7.361.550,00** |
| 11 | `INV/09/2023/00324` | 2023-09-21 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 21.808.741,50 | Rp 14.485.666,50 | Rp 0,00 | Rp 0,00 | **Rp 7.323.075,00** |
| 12 | `INV/07/2023/00081` | 2023-07-06 | Megah Jaya Global | Sales 1 | `Lunas` | Rp 11.636.550,00 | Rp 5.053.050,00 | Rp 0,00 | Rp 0,00 | **Rp 6.583.500,00** |
| 13 | `INV/01/2023/00130` | 2023-01-11 | Kharisma Jaya | Sales 1 | `Lunas` | Rp 6.572.812,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.572.812,50** |
| 14 | `INV/09/2023/00341` | 2023-09-22 | Sumber Jaya Stationery | Sales 4 | `Lunas` | Rp 4.833.450,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.833.450,00** |
| 15 | `INV/09/2023/00254` | 2023-09-19 | PT. HARAPAN AGUNG | Sales 1 | `Lunas` | Rp 4.776.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.776.600,00** |
| 16 | `INV/01/2023/00106` | 2023-01-10 | Toko Alisa Stationery | Sales 1 | `Lunas` | Rp 4.719.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.719.600,00** |
| 17 | `INV/05/2023/00260` | 2023-05-23 | Talenta Stationery | Sales 1 | `Lunas` | Rp 4.719.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.719.600,00** |
| 18 | `INV/01/2023/00040` | 2023-01-03 | Nusantara Grosir ATK | Sales 2 | `Lunas` | Rp 4.232.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.232.250,00** |
| 19 | `INV/04/2023/00003` | 2023-04-03 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 4.125.888,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.125.888,00** |
| 20 | `INV/03/2023/00102` | 2023-03-09 | SEDERHANA ( Tebet ) | Sales 3 | `Lunas` | Rp 5.664.000,00 | Rp 1.560.000,00 | Rp 0,00 | Rp 0,00 | **Rp 4.104.000,00** |
| 21 | `INV/08/2023/00224` | 2023-08-14 | CV SURYA GRAHA PERKASA | Sales 1 | `Lunas` | Rp 3.693.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.693.600,00** |
| 22 | `INV/04/2023/00035` | 2023-04-06 | Hon Fui | Sales 3 | `Lunas` | Rp 3.598.695,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.598.695,00** |
| 23 | `INV/05/2023/00362` | 2023-05-30 | MAXI STATIONERY | Sales 1 | `Lunas` | Rp 3.483.156,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.483.156,00** |
| 24 | `INV/01/2023/00315` | 2023-01-20 | mira | Sales 3 | `Lunas` | Rp 3.312.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.312.000,00** |
| 25 | `INV/10/2023/00469` | 2023-10-25 | PT Cinter Belosa Jaya | Heroson Widjaja | `Lunas` | Rp 3.262.359,38 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.262.359,38** |
| 26 | `INV/06/2023/00094` | 2023-06-09 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 7.708.680,00 | Rp 4.699.080,00 | Rp 0,00 | Rp 0,00 | **Rp 3.009.600,00** |
| 27 | `INV/07/2023/00085` | 2023-07-06 | Toko Ikhlas | Sales 3 | `Lunas` | Rp 2.928.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.928.000,00** |
| 28 | `INV/07/2023/00298` | 2023-07-20 | Globe Stationery | Sales 2 | `Lunas` | Rp 6.327.000,00 | Rp 3.505.500,00 | Rp 0,00 | Rp 0,00 | **Rp 2.821.500,00** |
| 29 | `INV/07/2023/00394` | 2023-07-26 | Sinar Abadi Stationery | Sales 3 | `Lunas` | Rp 6.237.350,40 | Rp 3.492.595,20 | Rp 0,00 | Rp 0,00 | **Rp 2.744.755,20** |
| 30 | `INV/09/2023/00378` | 2023-09-26 | PT Cinter Belosa Jaya | Heroson Widjaja | `Lunas` | Rp 2.625.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.625.000,00** |
| 31 | `INV/10/2023/00023` | 2023-10-03 | TB Dell Comp Express | Sales 3 | `Lunas` | Rp 2.547.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.547.200,00** |
| 32 | `INV/01/2023/00173` | 2023-01-12 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 2.470.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.470.500,00** |
| 33 | `INV/05/2023/00183` | 2023-05-16 | PD Trijaya Stationery | Sales 1 | `Lunas` | Rp 2.437.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.437.500,00** |
| 34 | `INV/01/2023/00052` | 2023-01-04 | Sukses Stationery | Sales 4 | `Lunas` | Rp 8.150.625,00 | Rp 5.821.875,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 35 | `INV/10/2023/00255` | 2023-10-17 | Toko Lestari | Sales 1 | `Lunas` | Rp 12.346.425,00 | Rp 10.017.675,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 36 | `INV/01/2023/00267` | 2023-01-18 | Insan Stationery | Sales 2 | `Lunas` | Rp 2.086.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.086.200,00** |
| 37 | `INV/07/2023/00456` | 2023-07-29 | Toko Talago | Sales 2 | `Lunas` | Rp 10.443.146,40 | Rp 8.401.946,40 | Rp 0,00 | Rp 0,00 | **Rp 2.041.200,00** |
| 38 | `INV/02/2023/00237` | 2023-02-21 | Toko Kartika | Sales 1 | `Lunas` | Rp 1.990.440,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.990.440,00** |
| 39 | `INV/09/2023/00220` | 2023-09-15 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 2.832.000,00 | Rp 1.080.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.752.000,00** |
| 40 | `INV/01/2023/00345` | 2023-01-25 | Toko Kartika | Sales 1 | `Lunas` | Rp 7.394.484,60 | Rp 5.836.524,12 | Rp 0,00 | Rp 0,00 | **Rp 1.557.960,48** |
| 41 | `INV/05/2023/00279` | 2023-05-23 | Ani Jaya ( cibitung ) | Sales 4 | `Lunas` | Rp 4.480.350,00 | Rp 2.962.350,00 | Rp 0,00 | Rp 0,00 | **Rp 1.518.000,00** |
| 42 | `INV/08/2023/00435` | 2023-08-29 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 1.464.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 43 | `INV/01/2023/00341` | 2023-01-24 | PT ANUGRAH MANUNGGAL SEJAHTERA | Sales 1 | `Lunas` | Rp 1.423.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.423.125,00** |
| 44 | `INV/01/2023/00250` | 2023-01-17 | IDEP Toko | Heroson Widjaja | `Lunas` | Rp 9.773.775,00 | Rp 8.396.775,00 | Rp 0,00 | Rp 0,00 | **Rp 1.377.000,00** |
| 45 | `INV/09/2023/00062` | 2023-09-06 | CV CITA KARSA BALYA | Sales 3 | `Lunas` | Rp 2.009.520,00 | Rp 655.200,00 | Rp 0,00 | Rp 0,00 | **Rp 1.354.320,00** |
| 46 | `INV/08/2023/00199` | 2023-08-11 | Laguna | Sales 4 | `Lunas` | Rp 1.346.112,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.346.112,00** |
| 47 | `INV/04/2023/00044` | 2023-04-06 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 8.160.000,00 | Rp 6.864.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.296.000,00** |
| 48 | `INV/02/2023/00332` | 2023-02-28 | Toko Ananda | Sales 4 | `Lunas` | Rp 1.248.120,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.120,00** |
| 49 | `INV/10/2023/00130` | 2023-10-09 | Sumber Jaya Stationery | Sales 4 | `Lunas` | Rp 1.235.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.235.250,00** |
| 50 | `INV/05/2023/00024` | 2023-05-03 | Tommy Wijaya | Sales 1 | `Lunas` | Rp 1.188.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.188.000,00** |
| 51 | `INV/01/2023/00260` | 2023-01-18 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 3.376.687,50 | Rp 2.212.312,50 | Rp 0,00 | Rp 0,00 | **Rp 1.164.375,00** |
| 52 | `INV/10/2023/00450` | 2023-10-31 | Toko Lestari | Sales 1 | `Lunas` | Rp 1.164.375,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.164.375,00** |
| 53 | `INV/01/2023/00222` | 2023-01-14 | Jaya Artha Sejahtera | Sales 1 | `Lunas` | Rp 999.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 999.000,00** |
| 54 | `INV/06/2023/00127` | 2023-06-13 | Lili Jaya | Sales 3 | `Lunas` | Rp 984.960,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 984.960,00** |
| 55 | `INV/03/2023/00109` | 2023-03-13 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 5.840.220,00 | Rp 4.865.520,00 | Rp 0,00 | Rp 0,00 | **Rp 974.700,00** |
| 56 | `INV/02/2023/00113` | 2023-02-09 | Makmur (cibinong) | Sales 3 | `Lunas` | Rp 10.399.080,00 | Rp 9.441.480,00 | Rp 0,00 | Rp 0,00 | **Rp 957.600,00** |
| 57 | `INV/09/2023/00091` | 2023-09-07 | Sinar Makmur (Munjul) | Sales 4 | `Lunas` | Rp 953.040,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 953.040,00** |
| 58 | `INV/09/2023/00063` | 2023-09-06 | Tunas Baru | Sales 3 | `Lunas` | Rp 1.291.050,00 | Rp 350.550,00 | Rp 0,00 | Rp 0,00 | **Rp 940.500,00** |
| 59 | `INV/10/2023/00219` | 2023-10-13 | PD Cahaya Subur | Sales 1 | `Lunas` | Rp 932.580,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 932.580,00** |
| 60 | `INV/07/2023/00348` | 2023-07-24 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 905.625,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 905.625,00** |
| 61 | `INV/03/2023/00259` | 2023-03-20 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 902.880,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 902.880,00** |
| 62 | `INV/02/2023/00149` | 2023-02-13 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 884.925,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 884.925,00** |
| 63 | `INV/02/2023/00151` | 2023-02-13 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 884.925,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 884.925,00** |
| 64 | `INV/04/2023/00023` | 2023-04-05 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 847.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 847.800,00** |
| 65 | `INV/02/2023/00194` | 2023-02-16 | Sukses Stationery | Sales 4 | `Lunas` | Rp 832.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 832.500,00** |
| 66 | `INV/05/2023/00352` | 2023-05-29 | Laguna | Sales 4 | `Lunas` | Rp 1.357.500,00 | Rp 525.000,00 | Rp 0,00 | Rp 0,00 | **Rp 832.500,00** |
| 67 | `INV/05/2023/00350` | 2023-05-29 | Subur, Tk | Sales 2 | `Lunas` | Rp 810.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 810.000,00** |
| 68 | `INV/01/2023/00093` | 2023-01-09 | Toko Baru Stationery | Sales 3 | `Lunas` | Rp 806.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 806.400,00** |
| 69 | `INV/06/2023/00098` | 2023-06-09 | Makmur Stationary (Bogor) | Sales 3 | `Lunas` | Rp 2.255.400,00 | Rp 1.485.000,00 | Rp 0,00 | Rp 0,00 | **Rp 770.400,00** |
| 70 | `INV/07/2023/00317` | 2023-07-20 | SAMUDERA ATK | Sales 4 | `Lunas` | Rp 9.015.667,20 | Rp 8.257.248,00 | Rp 0,00 | Rp 0,00 | **Rp 758.419,20** |
| 71 | `INV/05/2023/00393` | 2023-05-16 | Makmur Stationary (Bogor) | Sales 3 | `Lunas` | Rp 742.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 742.500,00** |
| 72 | `INV/07/2023/00016` | 2023-07-03 | Toko Ikhlas | Sales 3 | `Lunas` | Rp 736.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 736.000,00** |
| 73 | `INV/10/2023/00410` | 2023-10-27 | Inti Jaya | Sales 1 | `Lunas` | Rp 701.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 701.100,00** |
| 74 | `INV/08/2023/00244` | 2023-08-15 | BLESS | Sales 4 | `Lunas` | Rp 682.030,08 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 682.030,08** |
| 75 | `INV/08/2023/00478` | 2023-08-31 | Surya Stationery (Cibinong) | Sales 3 | `Lunas` | Rp 1.863.000,00 | Rp 1.185.840,00 | Rp 0,00 | Rp 0,00 | **Rp 677.160,00** |
| 76 | `INV/10/2023/00350` | 2023-10-24 | ALOYE STATIONERY | Sales 3 | `Lunas` | Rp 1.138.176,00 | Rp 513.456,00 | Rp 0,00 | Rp 0,00 | **Rp 624.720,00** |
| 77 | `INV/05/2023/00202` | 2023-05-17 | Subur, Tk | Sales 2 | `Lunas` | Rp 1.145.250,00 | Rp 528.750,00 | Rp 0,00 | Rp 0,00 | **Rp 616.500,00** |
| 78 | `INV/10/2023/00173` | 2023-10-11 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 616.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 616.500,00** |
| 79 | `INV/09/2023/00307` | 2023-09-21 | Prapatan Stationery | Sales 4 | `Lunas` | Rp 599.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 599.250,00** |
| 80 | `INV/07/2023/00157` | 2023-07-11 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 590.976,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 590.976,00** |
| 81 | `INV/02/2023/00289` | 2023-02-24 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 583.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 583.200,00** |
| 82 | `INV/02/2023/00288` | 2023-02-25 | KAMBOJA JAYA | Sales 1 | `Lunas` | Rp 583.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 583.200,00** |
| 83 | `INV/03/2023/00245` | 2023-03-27 | PT Berkat Karya Nusantara | Sales 1 | `Lunas` | Rp 583.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 583.200,00** |
| 84 | `INV/04/2023/00001` | 2023-04-01 | Bunda Stationary | Sales 3 | `Lunas` | Rp 545.292,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 545.292,00** |
| 85 | `INV/07/2023/00329` | 2023-07-21 | KING MASTRO STATIONERY | Sales 2 | `Lunas` | Rp 853.084,80 | Rp 314.640,00 | Rp 0,00 | Rp 0,00 | **Rp 538.444,80** |
| 86 | `INV/09/2023/00070` | 2023-09-06 | PAGI Stationery | Sales 3 | `Lunas` | Rp 470.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 470.250,00** |
| 87 | `INV/06/2023/00362` | 2023-06-30 | Eropa Degital | Sales 4 | `Lunas` | Rp 3.273.131,52 | Rp 3.091.256,83 | Rp 0,00 | Rp 0,00 | **Rp 181.874,69** |
| 88 | `INV/02/2023/00303` | 2023-02-27 | Toko Kartika | Sales 1 | `Lunas` | Rp 1.992.440,70 | Rp 1.819.333,98 | Rp 0,00 | Rp 0,00 | **Rp 173.106,72** |
| 89 | `INV/10/2023/00428` | 2023-10-30 | CV TRI ELOK JAYA | Sales 4 | `Lunas` | Rp 1.379.160,00 | Rp 1.223.640,00 | Rp 0,00 | Rp 0,00 | **Rp 155.520,00** |
| 90 | `INV/07/2023/00192` | 2023-07-13 | Eropa Degital | Sales 4 | `Lunas` | Rp 682.030,08 | Rp 579.725,57 | Rp 0,00 | Rp 0,00 | **Rp 102.304,51** |
| 91 | `INV/01/2023/00394` | 2023-01-30 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 6.412.500,00 | Rp 6.329.137,50 | Rp 0,00 | Rp 0,00 | **Rp 83.362,50** |
| 92 | `INV/03/2023/00013` | 2023-03-02 | Cintya | Sales 3 | `Lunas` | Rp 2.763.360,00 | Rp 2.686.600,00 | Rp 0,00 | Rp 0,00 | **Rp 76.760,00** |

## Tahun 2022 (153 Faktur — Rp 651.624.858,26)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/05/2022/00240` | 2022-05-23 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 244.200.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 244.200.000,00** |
| 2 | `INV-Mksr/01/2022/00005` | 2022-01-21 | CV.SURYA JAYA ABADI | (Kosong) | `Lunas` | Rp 349.885.174,54 | Rp 219.671.157,04 | Rp 0,00 | Rp 0,00 | **Rp 130.214.017,50** |
| 3 | `INV/01/2022/00317` | 2022-01-17 | Multi Karya Utama | Sales 2 | `Lunas` | Rp 21.007.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 21.007.125,00** |
| 4 | `INV/02/2022/00194` | 2022-02-15 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 18.124.650,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 18.124.650,00** |
| 5 | `INV/03/2022/00439` | 2022-03-31 | PT Mulia Makmur Lestari | Heroson Widjaja | `Lunas` | Rp 9.593.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 9.593.100,00** |
| 6 | `INV/03/2022/00103` | 2022-03-08 | Joy Jaya Karya | Sales 1 | `Lunas` | Rp 7.149.318,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 7.149.318,75** |
| 7 | `INV/08/2022/00448` | 2022-08-26 | Makmur Stationary (Bogor) | Sales 3 | `Lunas` | Rp 10.995.300,00 | Rp 4.132.800,00 | Rp 0,00 | Rp 0,00 | **Rp 6.862.500,00** |
| 8 | `INV/02/2022/00385` | 2022-02-25 | Makmur (cibinong) | Sales 3 | `Lunas` | Rp 5.924.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.924.200,00** |
| 9 | `INV/07/2022/00132` | 2022-07-08 | CYRUS CV | Sales 4 | `Lunas` | Rp 5.350.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.350.500,00** |
| 10 | `INV/08/2022/00334` | 2022-08-19 | CV Hidup Baru | Sales 1 | `Lunas` | Rp 4.812.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.812.750,00** |
| 11 | `INV/01/2022/00289` | 2022-01-15 | DAMAI STATIONERY (ITC) | Sales 1 | `Lunas` | Rp 4.522.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.522.500,00** |
| 12 | `INV/09/2022/00359` | 2022-09-22 | Toko Djaya Makmur | Sales 1 | `Lunas` | Rp 4.278.375,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.278.375,00** |
| 13 | `INV/01/2022/00111` | 2022-01-06 | PT THEA THEO STATIONARY | Sales 2 | `Lunas` | Rp 4.020.825,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.020.825,00** |
| 14 | `INV/08/2022/00065` | 2022-08-04 | ASOOY STATIONERY | Sales 2 | `Lunas` | Rp 3.938.016,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.938.016,00** |
| 15 | `INV/10/2022/00296` | 2022-10-19 | KARYA INDAH CV. | Sales 3 | `Lunas` | Rp 3.568.032,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.568.032,00** |
| 16 | `INV/02/2022/00136` | 2022-02-11 | PT Vina General | Sales 1 | `Lunas` | Rp 3.121.472,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.121.472,00** |
| 17 | `INV/03/2022/00426` | 2022-03-31 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 16.753.950,00 | Rp 13.797.450,00 | Rp 0,00 | Rp 0,00 | **Rp 2.956.500,00** |
| 18 | `INV/08/2022/00431` | 2022-08-25 | Jaya Artha Sejahtera | Sales 1 | `Lunas` | Rp 2.925.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.925.000,00** |
| 19 | `INV/08/2022/00529` | 2022-08-31 | Mitra Stationery | Sales 4 | `Lunas` | Rp 2.804.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.804.400,00** |
| 20 | `INV/09/2022/00405` | 2022-09-24 | SAKTI AGUNG LESTARI PT. | Sales 2 | `Lunas` | Rp 2.779.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.779.200,00** |
| 21 | `INV/08/2022/00444` | 2022-08-26 | ABC ( Bogor) | Sales 3 | `Lunas` | Rp 3.494.100,00 | Rp 741.000,00 | Rp 0,00 | Rp 0,00 | **Rp 2.753.100,00** |
| 22 | `INV/05/2022/00126` | 2022-05-18 | TULIP Stationery | Sales 3 | `Lunas` | Rp 2.683.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.683.200,00** |
| 23 | `INV/09/2022/00099` | 2022-09-08 | Tunas Baru | Sales 3 | `Lunas` | Rp 2.553.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.553.600,00** |
| 24 | `INV/03/2022/00228` | 2022-03-17 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 13.981.950,00 | Rp 11.506.950,00 | Rp 0,00 | Rp 0,00 | **Rp 2.475.000,00** |
| 25 | `INV/07/2022/00151` | 2022-07-08 | Villa Mas Tk | Sales 1 | `Lunas` | Rp 5.657.400,00 | Rp 3.182.400,00 | Rp 0,00 | Rp 0,00 | **Rp 2.475.000,00** |
| 26 | `INV/02/2022/00422` | 2022-02-26 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 4.187.250,00 | Rp 1.743.750,00 | Rp 0,00 | Rp 0,00 | **Rp 2.443.500,00** |
| 27 | `INV/09/2022/00121` | 2022-09-09 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 6.318.000,00 | Rp 3.948.750,00 | Rp 0,00 | Rp 0,00 | **Rp 2.369.250,00** |
| 28 | `INV/08/2022/00290` | 2022-08-18 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 10.349.437,50 | Rp 8.020.687,50 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 29 | `INV/10/2022/00177` | 2022-10-13 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 2.587.500,00 | Rp 258.750,00 | Rp 0,00 | Rp 0,00 | **Rp 2.328.750,00** |
| 30 | `INV/03/2022/00037` | 2022-03-02 | Toko My Habib | Sales 4 | `Lunas` | Rp 2.323.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.323.200,00** |
| 31 | `INV/10/2022/00266` | 2022-10-18 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 3.613.950,00 | Rp 1.293.750,00 | Rp 0,00 | Rp 0,00 | **Rp 2.320.200,00** |
| 32 | `INV/07/2022/00033` | 2022-07-02 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 19.839.960,00 | Rp 17.531.460,00 | Rp 0,00 | Rp 0,00 | **Rp 2.308.500,00** |
| 33 | `INV/01/2022/00218` | 2022-01-12 | Toko ATK Jalan Baru | Sales 3 | `Lunas` | Rp 2.304.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.304.000,00** |
| 34 | `INV/10/2022/00037` | 2022-10-04 | Toko Kartika | Sales 1 | `Lunas` | Rp 2.280.182,40 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.280.182,40** |
| 35 | `INV/02/2022/00220` | 2022-02-16 | Toko Ananda Stationery | Sales 1 | `Lunas` | Rp 2.265.408,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.265.408,00** |
| 36 | `INV/02/2022/00171` | 2022-02-14 | Inti Jaya | Sales 1 | `Lunas` | Rp 2.188.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.188.800,00** |
| 37 | `INV-Mksr/01/2022/00008` | 2022-01-21 | CV.SURYA JAYA ABADI | (Kosong) | `Lunas` | Rp 10.589.627,72 | Rp 8.453.519,44 | Rp 0,00 | Rp 0,00 | **Rp 2.136.108,28** |
| 38 | `INV/09/2022/00430` | 2022-09-27 | Toko Salam | Sales 3 | `Lunas` | Rp 2.134.080,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.134.080,00** |
| 39 | `INV/10/2022/00307` | 2022-10-20 | KENCANA INSAN MANDIRI PT. | Sales 3 | `Lunas` | Rp 2.118.150,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.118.150,00** |
| 40 | `INV/02/2022/00300` | 2022-02-21 | Toko 21 | Sales 2 | `Lunas` | Rp 2.088.750,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.088.750,00** |
| 41 | `INV/08/2022/00196` | 2022-08-11 | Tunas Jaya | Sales 1 | `Lunas` | Rp 2.086.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.086.200,00** |
| 42 | `INV/08/2022/00403` | 2022-08-24 | Maju Jaya Fotocopy | Sales 3 | `Lunas` | Rp 2.086.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.086.200,00** |
| 43 | `INV/06/2022/00246` | 2022-06-17 | Insan Stationery | Sales 2 | `Lunas` | Rp 2.061.120,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.061.120,00** |
| 44 | `INV/02/2022/00342` | 2022-02-23 | KALAWATU PRIMA | Sales 1 | `Lunas` | Rp 7.603.372,50 | Rp 5.583.435,00 | Rp 0,00 | Rp 0,00 | **Rp 2.019.937,50** |
| 45 | `INV/09/2022/00494` | 2022-09-30 | Mindo Fotocopy | Sales 3 | `Lunas` | Rp 1.980.288,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.980.288,00** |
| 46 | `INV/09/2022/00102` | 2022-09-08 | Toko ARIES | Sales 2 | `Lunas` | Rp 1.955.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.955.700,00** |
| 47 | `INV/07/2022/00138` | 2022-07-08 | Sumber Jaya PD | Sales 3 | `Lunas` | Rp 1.837.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.837.800,00** |
| 48 | `INV/05/2022/00119` | 2022-05-18 | Abang Adek (Ruko) | Sales 3 | `Lunas` | Rp 1.824.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.824.000,00** |
| 49 | `INV/08/2022/00272` | 2022-08-16 | Toko Maju Jaya Lestari | Sales 3 | `Lunas` | Rp 5.922.000,00 | Rp 4.162.500,00 | Rp 0,00 | Rp 0,00 | **Rp 1.759.500,00** |
| 50 | `INV/03/2022/00392` | 2022-03-29 | PD Trijaya Stationery | Sales 1 | `Lunas` | Rp 1.749.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.749.600,00** |
| 51 | `INV/09/2022/00515` | 2022-09-30 | Toko Kartika | Sales 1 | `Lunas` | Rp 1.719.370,80 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.719.370,80** |
| 52 | `INV/05/2022/00245` | 2022-05-27 | Toko Sanitas | Sales 3 | `Lunas` | Rp 1.701.375,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.701.375,00** |
| 53 | `INV/01/2022/00537` | 2022-01-27 | CV Hidup Baru | Sales 1 | `Lunas` | Rp 1.656.562,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.656.562,50** |
| 54 | `INV/02/2022/00184` | 2022-02-15 | Surya Mas (Bekasi) | Sales 4 | `Lunas` | Rp 3.816.562,50 | Rp 2.160.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.656.562,50** |
| 55 | `INV/03/2022/00055` | 2022-03-04 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 1.608.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.608.000,00** |
| 56 | `INV/09/2022/00391` | 2022-09-23 | Tiv Stationery | Sales 4 | `Lunas` | Rp 4.665.514,60 | Rp 3.058.848,00 | Rp 0,00 | Rp 0,00 | **Rp 1.606.666,60** |
| 57 | `INV/09/2022/00108` | 2022-09-09 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 4.538.250,00 | Rp 2.956.500,00 | Rp 0,00 | Rp 0,00 | **Rp 1.581.750,00** |
| 58 | `INV/05/2022/00218` | 2022-05-24 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 4.041.150,00 | Rp 2.484.900,00 | Rp 0,00 | Rp 0,00 | **Rp 1.556.250,00** |
| 59 | `INV/09/2022/00249` | 2022-09-15 | KALAWATU PRIMA | Sales 1 | `Lunas` | Rp 14.921.866,12 | Rp 13.410.226,12 | Rp 0,00 | Rp 0,00 | **Rp 1.511.640,00** |
| 60 | `INV/02/2022/00421` | 2022-02-26 | PT.BAZIC BANGKIT INDONESIA | Sales 2 | `Lunas` | Rp 1.507.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.507.500,00** |
| 61 | `INV/06/2022/00353` | 2022-06-27 | PT Vina General | Sales 1 | `Lunas` | Rp 1.489.980,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.489.980,00** |
| 62 | `INV/10/2022/00415` | 2022-10-26 | Toko Maju Jaya Lestari | Sales 3 | `Lunas` | Rp 1.485.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.485.000,00** |
| 63 | `INV/06/2022/00058` | 2022-06-06 | Toko Jaya Stationery | Sales 2 | `Lunas` | Rp 1.464.240,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.240,00** |
| 64 | `INV/09/2022/00412` | 2022-09-26 | Arindah Karya Toko | Sales 1 | `Lunas` | Rp 1.464.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 65 | `INV/10/2022/00403` | 2022-10-26 | PT Arema Makmur Bersaudara | Sales 4 | `Lunas` | Rp 1.464.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.000,00** |
| 66 | `INV/01/2022/00381` | 2022-01-19 | Toko Duta 2000 | Sales 3 | `Lunas` | Rp 1.416.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.416.000,00** |
| 67 | `INV/08/2022/00151` | 2022-08-09 | Toko Maju Jaya Lestari | Sales 3 | `Lunas` | Rp 1.395.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.395.900,00** |
| 68 | `INV/07/2022/00479` | 2022-07-28 | Arta Media | Sales 2 | `Lunas` | Rp 3.279.780,00 | Rp 1.888.980,00 | Rp 0,00 | Rp 0,00 | **Rp 1.390.800,00** |
| 69 | `INV/08/2022/00185` | 2022-08-11 | Inti Jaya | Sales 1 | `Lunas` | Rp 3.431.250,00 | Rp 2.058.750,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 70 | `INV/08/2022/00354` | 2022-08-22 | Laguna | Sales 4 | `Lunas` | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 71 | `INV/09/2022/00458` | 2022-09-28 | CV Hidup Baru | Sales 1 | `Lunas` | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 72 | `INV/10/2022/00095` | 2022-10-07 | Laguna | Sales 4 | `Lunas` | Rp 2.317.500,00 | Rp 945.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 73 | `INV/10/2022/00448` | 2022-10-28 | Laguna | Sales 4 | `Lunas` | Rp 2.205.000,00 | Rp 832.500,00 | Rp 0,00 | Rp 0,00 | **Rp 1.372.500,00** |
| 74 | `INV/04/2022/00028` | 2022-04-04 | Jaya Abadi. TB | Sales 4 | `Lunas` | Rp 2.553.600,00 | Rp 1.276.800,00 | Rp 0,00 | Rp 0,00 | **Rp 1.276.800,00** |
| 75 | `INV/10/2022/00362` | 2022-10-24 | Toko Lebong | Sales 3 | `Lunas` | Rp 1.862.400,00 | Rp 622.080,00 | Rp 0,00 | Rp 0,00 | **Rp 1.240.320,00** |
| 76 | `INV/02/2022/00057` | 2022-02-07 | Kertas Sahabat Toko | Sales 4 | `Lunas` | Rp 1.236.480,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.236.480,00** |
| 77 | `INV/08/2022/00492` | 2022-08-29 | SEDERHANA ( Tebet ) | Sales 3 | `Lunas` | Rp 1.231.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.231.200,00** |
| 78 | `INV/05/2022/00291` | 2022-05-30 | Toko Duta 2000 | Sales 3 | `Lunas` | Rp 3.504.000,00 | Rp 2.313.600,00 | Rp 0,00 | Rp 0,00 | **Rp 1.190.400,00** |
| 79 | `INV/07/2022/00170` | 2022-07-12 | Maria | Sales 2 | `Lunas` | Rp 1.190.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.190.400,00** |
| 80 | `INV/05/2022/00279` | 2022-05-30 | Prapatan Stationery | Sales 4 | `Lunas` | Rp 1.180.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.180.800,00** |
| 81 | `INV/09/2022/00100` | 2022-09-08 | Abang Adek (Ruko) | Sales 3 | `Lunas` | Rp 1.894.050,00 | Rp 731.250,00 | Rp 0,00 | Rp 0,00 | **Rp 1.162.800,00** |
| 82 | `INV/01/2022/00242` | 2022-01-13 | ESA Stationery | Sales 2 | `Lunas` | Rp 1.152.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.152.000,00** |
| 83 | `INV/01/2022/00350` | 2022-01-18 | ALOYE STATIONERY | Sales 3 | `Lunas` | Rp 1.152.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.152.000,00** |
| 84 | `INV/03/2022/00248` | 2022-03-18 | Laguna | Sales 4 | `Lunas` | Rp 2.232.000,00 | Rp 1.116.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.116.000,00** |
| 85 | `INV/05/2022/00202` | 2022-05-23 | ISTANA ATK | Sales 1 | `Lunas` | Rp 4.890.150,00 | Rp 3.774.150,00 | Rp 0,00 | Rp 0,00 | **Rp 1.116.000,00** |
| 86 | `INV/09/2022/00240` | 2022-09-15 | Mindo Fotocopy | Sales 3 | `Lunas` | Rp 1.108.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.108.800,00** |
| 87 | `INV/09/2022/00500` | 2022-09-30 | Toko ATK Jalan Baru | Sales 3 | `Lunas` | Rp 1.108.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.108.800,00** |
| 88 | `INV/10/2022/00129` | 2022-10-11 | Bintang Sukses | Sales 1 | `Lunas` | Rp 1.108.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.108.800,00** |
| 89 | `INV/02/2022/00230` | 2022-02-11 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 1.107.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.107.000,00** |
| 90 | `INV/02/2022/00098` | 2022-02-09 | Prapatan Stationery | Sales 4 | `Lunas` | Rp 1.094.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.700,00** |
| 91 | `INV/01/2022/00454` | 2022-01-22 | Inti Jaya | Sales 1 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 92 | `INV/02/2022/00155` | 2022-02-14 | MULIA STATIONARY (Psr Pagi) | Sales 1 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 93 | `INV/03/2022/00016` | 2022-03-01 | CV CITA KARSA BALYA | Sales 3 | `Lunas` | Rp 3.240.000,00 | Rp 2.160.000,00 | Rp 0,00 | Rp 0,00 | **Rp 1.080.000,00** |
| 94 | `INV/04/2022/00013` | 2022-04-01 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 2.571.750,00 | Rp 1.505.250,00 | Rp 0,00 | Rp 0,00 | **Rp 1.066.500,00** |
| 95 | `INV/01/2022/00182` | 2022-01-10 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 3.708.040,00 | Rp 2.690.400,00 | Rp 0,00 | Rp 0,00 | **Rp 1.017.640,00** |
| 96 | `INV/09/2022/00436` | 2022-09-27 | Sinar Mentari (Arifin) | Sales 2 | `Lunas` | Rp 1.009.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.009.800,00** |
| 97 | `INV/02/2022/00412` | 2022-02-22 | SEDERHANA DAGANG HUTAMA PT | Sales 3 | `Lunas` | Rp 984.960,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 984.960,00** |
| 98 | `INV/10/2022/00402` | 2022-10-26 | Tiv Stationery | Sales 4 | `Lunas` | Rp 959.310,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 959.310,00** |
| 99 | `INV/06/2022/00178` | 2022-06-14 | METRO STATIONERY | Sales 1 | `Lunas` | Rp 950.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 950.400,00** |
| 100 | `INV/08/2022/00336` | 2022-08-19 | ISTANA ATK | Sales 1 | `Lunas` | Rp 1.438.312,50 | Rp 491.625,00 | Rp 0,00 | Rp 0,00 | **Rp 946.687,50** |
| 101 | `INV/09/2022/00517` | 2022-09-30 | ISTANA ATK | Sales 1 | `Lunas` | Rp 946.687,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 946.687,50** |
| 102 | `INV/01/2022/00011` | 2022-01-03 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 864.120,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 864.120,00** |
| 103 | `INV/08/2022/00085` | 2022-08-05 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 864.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 864.000,00** |
| 104 | `INV/09/2022/00348` | 2022-09-22 | Duta Stationery (Tangerang) | Sales 2 | `Lunas` | Rp 4.248.000,00 | Rp 3.400.200,00 | Rp 0,00 | Rp 0,00 | **Rp 847.800,00** |
| 105 | `INV/10/2022/00172` | 2022-10-13 | AXELOUIS PERKASA ABADI PT | Sales 1 | `Lunas` | Rp 843.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 843.600,00** |
| 106 | `INV/10/2022/00014` | 2022-10-03 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 12.831.491,25 | Rp 11.998.991,25 | Rp 0,00 | Rp 0,00 | **Rp 832.500,00** |
| 107 | `INV/02/2022/00182` | 2022-02-15 | Tiv Stationery | Sales 4 | `Lunas` | Rp 1.891.488,00 | Rp 1.059.288,00 | Rp 0,00 | Rp 0,00 | **Rp 832.200,00** |
| 108 | `INV/02/2022/00052` | 2022-02-05 | Inti Jaya | Sales 1 | `Lunas` | Rp 827.640,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 827.640,00** |
| 109 | `INV/01/2022/00023` | 2022-01-04 | Jaya Artha Sejahtera | Sales 1 | `Lunas` | Rp 820.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 820.800,00** |
| 110 | `INV/05/2022/00141` | 2022-05-19 | Immanuel Stationery | Sales 2 | `Lunas` | Rp 8.888.352,00 | Rp 8.067.552,00 | Rp 0,00 | Rp 0,00 | **Rp 820.800,00** |
| 111 | `INV/06/2022/00358` | 2022-06-28 | BLESS | Sales 4 | `Lunas` | Rp 2.698.836,00 | Rp 1.892.628,00 | Rp 0,00 | Rp 0,00 | **Rp 806.208,00** |
| 112 | `INV/06/2022/00350` | 2022-06-27 | Toko Lestari | Sales 1 | `Lunas` | Rp 799.425,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 799.425,00** |
| 113 | `INV/02/2022/00423` | 2022-02-26 | TOKO ABADI | Sales 2 | `Lunas` | Rp 6.314.925,00 | Rp 5.518.125,00 | Rp 0,00 | Rp 0,00 | **Rp 796.800,00** |
| 114 | `INV/09/2022/00497` | 2022-09-30 | RIMA STATIONERI | Sales 3 | `Lunas` | Rp 792.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 792.000,00** |
| 115 | `INV/10/2022/00299` | 2022-10-19 | Sanu Putro Stationary | Sales 3 | `Lunas` | Rp 792.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 792.000,00** |
| 116 | `INV/10/2022/00413` | 2022-10-26 | ANDALAN ATK | Sales 3 | `Lunas` | Rp 792.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 792.000,00** |
| 117 | `INV/08/2022/00302` | 2022-08-18 | Subur, Tk | Sales 2 | `Lunas` | Rp 2.148.750,00 | Rp 1.372.500,00 | Rp 0,00 | Rp 0,00 | **Rp 776.250,00** |
| 118 | `INV/01/2022/00007` | 2022-01-03 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 2.126.175,00 | Rp 1.380.975,00 | Rp 0,00 | Rp 0,00 | **Rp 745.200,00** |
| 119 | `INV/01/2022/00115` | 2022-01-06 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 2.874.150,00 | Rp 2.128.950,00 | Rp 0,00 | Rp 0,00 | **Rp 745.200,00** |
| 120 | `INV/02/2022/00157` | 2022-02-14 | Toko Sama Jaya Abadi | Sales 2 | `Lunas` | Rp 743.280,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 743.280,00** |
| 121 | `INV/07/2022/00452` | 2022-07-26 | Mitra Jaya Stationery | Sales 1 | `Lunas` | Rp 4.457.400,00 | Rp 3.716.400,00 | Rp 0,00 | Rp 0,00 | **Rp 741.000,00** |
| 122 | `INV/09/2022/00437` | 2022-09-27 | Toko 21 | Sales 2 | `Lunas` | Rp 2.833.704,00 | Rp 2.092.704,00 | Rp 0,00 | Rp 0,00 | **Rp 741.000,00** |
| 123 | `INV/10/2022/00232` | 2022-10-17 | Eropa Degital | Sales 4 | `Lunas` | Rp 1.550.856,00 | Rp 843.600,00 | Rp 0,00 | Rp 0,00 | **Rp 707.256,00** |
| 124 | `INV/01/2022/00064` | 2022-01-04 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 706.420,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 706.420,00** |
| 125 | `INV/08/2022/00222` | 2022-08-12 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 3.765.750,00 | Rp 3.064.500,00 | Rp 0,00 | Rp 0,00 | **Rp 701.250,00** |
| 126 | `INV/08/2022/00259` | 2022-08-16 | Inti Jaya | Sales 1 | `Lunas` | Rp 686.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 686.250,00** |
| 127 | `INV/05/2022/00182` | 2022-05-23 | ALOYE STATIONERY | Sales 3 | `Lunas` | Rp 2.001.600,00 | Rp 1.344.000,00 | Rp 0,00 | Rp 0,00 | **Rp 657.600,00** |
| 128 | `INV/03/2022/00329` | 2022-03-23 | F3 Jaya | Sales 1 | `Lunas` | Rp 624.375,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 624.375,00** |
| 129 | `INV/01/2022/00003` | 2022-01-03 | Maria | Sales 2 | `Lunas` | Rp 607.406,25 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 607.406,25** |
| 130 | `INV/02/2022/00208` | 2022-02-16 | REZKY UTAMA STATIONERY | Sales 3 | `Lunas` | Rp 603.840,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 603.840,00** |
| 131 | `INV/05/2022/00317` | 2022-05-31 | Toko 21 | Sales 2 | `Lunas` | Rp 600.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 600.000,00** |
| 132 | `INV/04/2022/00239` | 2022-04-21 | Toko Moric | Sales 2 | `Lunas` | Rp 2.979.504,00 | Rp 2.381.232,00 | Rp 0,00 | Rp 0,00 | **Rp 598.272,00** |
| 133 | `INV/08/2022/00360` | 2022-08-22 | Surya Stationery | Sales 1 | `Lunas` | Rp 590.976,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 590.976,00** |
| 134 | `INV/10/2022/00376` | 2022-10-25 | BINTANG GEMILANG STATIONERY | Sales 1 | `Lunas` | Rp 3.545.856,00 | Rp 2.954.880,00 | Rp 0,00 | Rp 0,00 | **Rp 590.976,00** |
| 135 | `INV/08/2022/00047` | 2022-08-03 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 7.228.950,00 | Rp 6.645.750,00 | Rp 0,00 | Rp 0,00 | **Rp 583.200,00** |
| 136 | `INV/03/2022/00002` | 2022-03-01 | Anugrah Jaya | Sales 1 | `Lunas` | Rp 551.760,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 551.760,00** |
| 137 | `INV/01/2022/00112` | 2022-01-06 | Sahabat Stationery | Sales 2 | `Lunas` | Rp 544.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 544.500,00** |
| 138 | `INV/09/2022/00036` | 2022-09-05 | Toko Bina Suara | Sales 1 | `Lunas` | Rp 522.720,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 522.720,00** |
| 139 | `INV/05/2022/00032` | 2022-05-11 | Jaya Makmur Mandiri | Sales 2 | `Lunas` | Rp 522.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 522.000,00** |
| 140 | `INV/10/2022/00459` | 2022-10-28 | SPEKTRUM Stationery | Sales 3 | `Lunas` | Rp 504.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 504.000,00** |
| 141 | `INV/01/2022/00411` | 2022-01-20 | Duta Stationery (Tangerang) | Sales 2 | `Lunas` | Rp 480.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 480.000,00** |
| 142 | `INV/03/2022/00391` | 2022-03-29 | ISTANA ATK | Sales 1 | `Lunas` | Rp 475.593,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 475.593,75** |
| 143 | `INV/08/2022/00385` | 2022-08-23 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 1.530.900,00 | Rp 1.058.400,00 | Rp 0,00 | Rp 0,00 | **Rp 472.500,00** |
| 144 | `INV/02/2022/00065` | 2022-02-07 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 6.962.568,75 | Rp 6.508.968,75 | Rp 0,00 | Rp 0,00 | **Rp 453.600,00** |
| 145 | `INV/01/2022/00056` | 2022-01-04 | Laguna | Sales 4 | `Lunas` | Rp 425.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 425.250,00** |
| 146 | `INV/04/2022/00036` | 2022-04-04 | BERKAHATI CV. | Sales 3 | `Lunas` | Rp 320.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 320.000,00** |
| 147 | `INV/10/2022/00371` | 2022-10-25 | Toko Aida | Sales 2 | `Lunas` | Rp 311.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 311.250,00** |
| 148 | `INV/05/2022/00136` | 2022-05-18 | ACC | Sales 3 | `Lunas` | Rp 886.080,00 | Rp 622.080,00 | Rp 0,00 | Rp 0,00 | **Rp 264.000,00** |
| 149 | `INV/06/2022/00283` | 2022-06-22 | Inti Jaya | Sales 1 | `Lunas` | Rp 250.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 250.800,00** |
| 150 | `INV/02/2022/00272` | 2022-02-18 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 5.019.060,00 | Rp 4.780.380,00 | Rp 0,00 | Rp 0,00 | **Rp 238.680,00** |
| 151 | `INV/07/2022/00273` | 2022-07-15 | PT. SALVATOR INTI PRATAMA | Sales 1 | `Lunas` | Rp 2.937.096,00 | Rp 2.756.474,40 | Rp 0,00 | Rp 0,00 | **Rp 180.621,60** |
| 152 | `INV/01/2022/00248` | 2022-01-13 | Multi Guna | Sales 2 | `Lunas` | Rp 99.000,82 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 99.000,82** |
| 153 | `INV/08/2022/00326` | 2022-08-19 | Tunas Baru | Sales 3 | `Lunas` | Rp 3.359.310,00 | Rp 3.284.910,00 | Rp 0,00 | Rp 0,00 | **Rp 74.400,00** |

## Tahun 2021 (232 Faktur — Rp 892.209.486,20)

| No | Nomor Faktur | Tanggal | Pelanggan | Sales | Status | Total Faktur | Pembayaran | Piutang | Piutang Pajak | Gap `Total − (Bayar+Piutang)` |
| ---: | :--- | :---: | :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `INV/07/2021/00360` | 2021-07-16 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 298.320.000,00 | Rp 88.491.500,00 | Rp 0,00 | Rp 0,00 | **Rp 209.828.500,00** |
| 2 | `INV/05/2021/00238` | 2021-05-28 | Median Toko | (Kosong) | `Lunas` | Rp 124.146.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 124.146.000,00** |
| 3 | `INV/09/2021/00689` | 2021-09-28 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 64.449.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 64.449.000,00** |
| 4 | `INV/09/2021/00183` | 2021-09-03 | PT KHARISMA INTERPLAST PRATAMA | (Kosong) | `Lunas` | Rp 62.370.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 62.370.000,00** |
| 5 | `INV/06/2021/00233` | 2021-06-07 | DAKSA KARYA SAHAJA CV | (Kosong) | `Lunas` | Rp 29.944.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 29.944.800,00** |
| 6 | `INV/02/2021/00494` | 2021-02-25 | Melati Rico | Sales 2 | `Lunas` | Rp 21.785.997,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 21.785.997,75** |
| 7 | `INV/12/2021/00224` | 2021-12-11 | Bumi Putera Raya, CV | (Kosong) | `Lunas` | Rp 14.722.650,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 14.722.650,00** |
| 8 | `INV/01/2021/00351` | 2021-01-18 | Indo Prima. CV | (Kosong) | `Lunas` | Rp 10.199.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 10.199.100,00** |
| 9 | `INV/11/2021/00008` | 2021-10-28 | Gallery Stationery | Sales 5 | `Lunas` | Rp 9.495.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 9.495.900,00** |
| 10 | `INV-Mksr/12/2021/00007` | 2021-12-14 | TOKO AGUNG | Sales Mksr 2 | `Lunas` | Rp 8.723.212,88 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 8.723.212,88** |
| 11 | `INV/02/2021/00064` | 2021-02-03 | PD Embun Pagi | Sales 1 | `Lunas` | Rp 7.405.875,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 7.405.875,00** |
| 12 | `INV/03/2021/00099` | 2021-03-04 | PT CYGNUS CYRUS CEMERLANG | Sales 4 | `Lunas` | Rp 6.597.450,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.597.450,00** |
| 13 | `INV/02/2021/00194` | 2021-02-09 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 6.047.168,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 6.047.168,00** |
| 14 | `INV/08/2021/00257` | 2021-08-19 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 5.912.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.912.800,00** |
| 15 | `INV/07/2021/00002` | 2021-07-01 | PD Dian Stationery | Sales 4 | `Lunas` | Rp 6.357.600,00 | Rp 846.180,00 | Rp 0,00 | Rp 0,00 | **Rp 5.511.420,00** |
| 16 | `INV/06/2021/00169` | 2021-06-11 | Sukses Stationery | Sales 4 | `Lunas` | Rp 5.481.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.481.500,00** |
| 17 | `INV/07/2021/00028` | 2021-07-03 | PT THEA THEO STATIONARY | Sales 2 | `Lunas` | Rp 5.294.437,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.294.437,50** |
| 18 | `INV-Mksr/11/2021/00008` | 2021-11-15 | Autoprint | Sales Mksr 2 | `Lunas` | Rp 5.189.184,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.189.184,00** |
| 19 | `INV/04/2021/00068` | 2021-04-06 | Laguna | Sales 4 | `Lunas` | Rp 5.130.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.130.000,00** |
| 20 | `INV/02/2021/00051` | 2021-02-03 | Tunas Baru | Sales 3 | `Lunas` | Rp 5.030.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 5.030.700,00** |
| 21 | `INV/07/2021/00122` | 2021-07-13 | Sumber Jaya PD | Sales 3 | `Lunas` | Rp 4.738.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.738.500,00** |
| 22 | `INV/05/2021/00136` | 2021-05-20 | Sinar Mas Stationery | Sales 4 | `Lunas` | Rp 4.618.687,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.618.687,50** |
| 23 | `INV/11/2021/00197` | 2021-11-11 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 4.515.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.515.600,00** |
| 24 | `INV/03/2021/00087` | 2021-03-04 | PT. SIGMA BERKAT SEJATI | Sales 1 | `Lunas` | Rp 4.442.625,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.442.625,00** |
| 25 | `INV/05/2021/00141` | 2021-05-20 | PD Dian Stationery | Sales 4 | `Lunas` | Rp 6.270.585,00 | Rp 1.957.533,75 | Rp 0,00 | Rp 0,00 | **Rp 4.313.051,25** |
| 26 | `INV/01/2021/00053` | 2021-01-08 | Tunas Baru | Sales 3 | `Lunas` | Rp 4.186.444,80 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.186.444,80** |
| 27 | `INV/09/2021/00463` | 2021-09-22 | KALAWATU PRIMA | Sales 1 | `Lunas` | Rp 4.072.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 4.072.500,00** |
| 28 | `INV/09/2021/00095` | 2021-09-04 | Ermich Karya Abadi PT | Sales 5 | `Lunas` | Rp 3.996.840,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.996.840,00** |
| 29 | `INV/10/2021/00163` | 2021-10-07 | PD Sinar Selatan | Sales 1 | `Lunas` | Rp 3.894.240,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.894.240,00** |
| 30 | `INV/12/2021/00388` | 2021-12-23 | Sumber Jaya Stationery | Sales 4 | `Lunas` | Rp 3.865.312,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.865.312,50** |
| 31 | `INV/07/2021/00031` | 2021-07-03 | Sutiman | Sales 2 | `Lunas` | Rp 3.727.080,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.727.080,00** |
| 32 | `INV/01/2021/00002` | 2021-01-05 | CENTRAL MAKMUR PD. | Sales 1 | `Lunas` | Rp 3.681.060,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.681.060,00** |
| 33 | `INV/09/2021/00002` | 2021-09-01 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 3.440.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.440.700,00** |
| 34 | `INV/10/2021/00064` | 2021-10-04 | Toko Sejati Stationery | Sales 2 | `Lunas` | Rp 3.430.944,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.430.944,00** |
| 35 | `INV/04/2021/00297` | 2021-04-22 | DWI BHAKTI | Sales 3 | `Lunas` | Rp 3.285.760,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.285.760,00** |
| 36 | `INV/08/2021/00459` | 2021-08-30 | DAMAI SEJAHTERA | Sales 1 | `Lunas` | Rp 3.221.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.221.250,00** |
| 37 | `INV/01/2021/00219` | 2021-01-21 | PT.Tri Dapati Jaya | Sales 4 | `Lunas` | Rp 3.152.812,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.152.812,50** |
| 38 | `INV/05/2021/00118` | 2021-05-19 | CENTRAL MAKMUR PD. | Sales 1 | `Lunas` | Rp 3.119.040,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 3.119.040,00** |
| 39 | `INV/12/2021/00375` | 2021-12-22 | Sinar Fotocopy | Sales 3 | `Lunas` | Rp 2.953.425,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.953.425,00** |
| 40 | `INV/01/2021/00134` | 2021-01-13 | Toko Hen Hen | Sales 1 | `Lunas` | Rp 2.864.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.864.250,00** |
| 41 | `INV/02/2021/00060` | 2021-02-03 | Sarana Mandiri Statuonery | Sales 3 | `Lunas` | Rp 2.827.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.827.200,00** |
| 42 | `INV/09/2021/00245` | 2021-09-10 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 2.783.040,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.783.040,00** |
| 43 | `INV/12/2021/00272` | 2021-12-15 | DWI BHAKTI | Sales 3 | `Lunas` | Rp 2.774.850,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.774.850,00** |
| 44 | `INV/02/2021/00428` | 2021-02-22 | Idola Stationery | Sales 2 | `Lunas` | Rp 2.692.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.692.125,00** |
| 45 | `INV/03/2021/00044` | 2021-03-03 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 2.688.975,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.688.975,00** |
| 46 | `INV/07/2021/00119` | 2021-07-13 | JAYA ABADI STATIONERY | Sales 2 | `Lunas` | Rp 2.551.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.551.500,00** |
| 47 | `INV/05/2021/00192` | 2021-05-27 | Kemenangan Lima Jaya | Sales 5 | `Lunas` | Rp 2.544.780,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.544.780,00** |
| 48 | `INV/01/2021/00293` | 2021-01-26 | Sinar Mas Stationery | Sales 4 | `Lunas` | Rp 2.525.625,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.525.625,00** |
| 49 | `INV/06/2021/00313` | 2021-06-18 | Top One Toko | Sales 5 | `Lunas` | Rp 2.497.968,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.497.968,00** |
| 50 | `INV/09/2021/00294` | 2021-09-14 | Sinar Stationery | Sales 5 | `Lunas` | Rp 2.497.968,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.497.968,00** |
| 51 | `INV/02/2021/00119` | 2021-02-05 | Laguna | Sales 4 | `Lunas` | Rp 2.474.437,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.474.437,50** |
| 52 | `INV/05/2021/00125` | 2021-05-19 | Cahaya Sukses (Akau) | Sales 1 | `Lunas` | Rp 2.415.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.415.000,00** |
| 53 | `INV/02/2021/00482` | 2021-02-25 | TB AZZAM | Sales 2 | `Lunas` | Rp 2.270.880,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.270.880,00** |
| 54 | `INV/10/2021/00491` | 2021-10-23 | Era Sukses | Sales 4 | `Lunas` | Rp 2.189.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.189.400,00** |
| 55 | `INV/10/2021/00456` | 2021-10-22 | PUTRA JAYA, TK | Sales 1 | `Lunas` | Rp 2.188.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.188.800,00** |
| 56 | `INV/10/2021/00043` | 2021-10-02 | TOKO ABADI | Sales 2 | `Lunas` | Rp 2.180.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.180.500,00** |
| 57 | `INV/07/2021/00364` | 2021-07-31 | DAMAI STATIONERY (ITC) | Sales 1 | `Lunas` | Rp 4.560.000,00 | Rp 2.400.000,00 | Rp 0,00 | Rp 0,00 | **Rp 2.160.000,00** |
| 58 | `INV/02/2021/00140` | 2021-02-06 | Toko Alisa Stationery | Sales 1 | `Lunas` | Rp 2.116.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.116.600,00** |
| 59 | `INV/08/2021/00290` | 2021-08-23 | Abang Adek (Ruko) | Sales 3 | `Lunas` | Rp 2.090.304,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.090.304,00** |
| 60 | `INV/01/2021/00092` | 2021-01-12 | Sinar Stationery | Sales 4 | `Lunas` | Rp 2.052.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.052.000,00** |
| 61 | `INV/02/2021/00264` | 2021-02-11 | Toko Maju Bersama | Sales 4 | `Lunas` | Rp 2.052.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.052.000,00** |
| 62 | `INV/10/2021/00345` | 2021-10-15 | Era Sukses | Sales 4 | `Lunas` | Rp 2.008.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.008.500,00** |
| 63 | `INV/10/2021/00437` | 2021-10-21 | Era Sukses | Sales 4 | `Lunas` | Rp 2.008.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 2.008.500,00** |
| 64 | `INV-Mksr/01/2021/00013` | 2021-01-23 | ELANG | (Kosong) | `Lunas` | Rp 1.945.350,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.945.350,00** |
| 65 | `INV/01/2021/00025` | 2021-01-06 | TB Dell Comp Express | Sales 3 | `Lunas` | Rp 1.933.516,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.933.516,00** |
| 66 | `INV/05/2021/00202` | 2021-05-28 | Rezky Berkah Stationery | Sales 3 | `Lunas` | Rp 1.931.480,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.931.480,00** |
| 67 | `INV/07/2021/00319` | 2021-07-29 | PD ERACA | Sales 3 | `Lunas` | Rp 1.927.740,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.927.740,00** |
| 68 | `INV/07/2021/00146` | 2021-07-15 | Sinar Jaya Abadi | Sales 5 | `Lunas` | Rp 1.926.154,38 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.926.154,38** |
| 69 | `INV/05/2021/00031` | 2021-05-05 | SADULUR | Sales 3 | `Lunas` | Rp 1.741.328,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.741.328,00** |
| 70 | `INV/03/2021/00061` | 2021-03-04 | Sinar Stationery | Sales 4 | `Lunas` | Rp 1.721.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.721.250,00** |
| 71 | `INV/12/2021/00200` | 2021-12-10 | Makmur (cibinong) | Sales 3 | `Lunas` | Rp 4.070.256,00 | Rp 2.349.312,00 | Rp 0,00 | Rp 0,00 | **Rp 1.720.944,00** |
| 72 | `INV/11/2021/00497` | 2021-11-26 | TULIP Stationery | Sales 3 | `Lunas` | Rp 2.147.580,00 | Rp 477.180,00 | Rp 0,00 | Rp 0,00 | **Rp 1.670.400,00** |
| 73 | `INV/01/2021/00313` | 2021-01-27 | Abang Adek (Ruko) | Sales 3 | `Lunas` | Rp 1.666.725,60 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.666.725,60** |
| 74 | `INV/07/2021/00222` | 2021-07-23 | Raihan Toko | Sales 5 | `Lunas` | Rp 1.650.004,38 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.650.004,38** |
| 75 | `INV/06/2021/00473` | 2021-06-29 | MAP SUSU | Sales 5 | `Lunas` | Rp 2.258.430,00 | Rp 615.030,00 | Rp 0,00 | Rp 0,00 | **Rp 1.643.400,00** |
| 76 | `INV/10/2021/00159` | 2021-10-07 | BLESS | Sales 4 | `Lunas` | Rp 1.642.880,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.642.880,00** |
| 77 | `INV/11/2021/00178` | 2021-11-11 | MARISCA CITRA PRATAMA CV. | Sales 4 | `Lunas` | Rp 1.642.880,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.642.880,00** |
| 78 | `INV/03/2021/00200` | 2021-03-10 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 1.634.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.634.200,00** |
| 79 | `INV/02/2021/00103` | 2021-02-04 | Tunas Jaya | Sales 1 | `Lunas` | Rp 1.620.890,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.620.890,00** |
| 80 | `INV/10/2021/00242` | 2021-10-12 | AXELOUIS PERKASA ABADI PT | Sales 1 | `Lunas` | Rp 1.584.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.584.000,00** |
| 81 | `INV/06/2021/00155` | 2021-06-10 | Densico | Sales 2 | `Lunas` | Rp 1.545.300,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.545.300,00** |
| 82 | `INV/10/2021/00151` | 2021-10-07 | KAMBOJA JAYA | Sales 1 | `Lunas` | Rp 1.540.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.540.200,00** |
| 83 | `INV/06/2021/00168` | 2021-06-11 | Sukses Stationery | Sales 4 | `Lunas` | Rp 1.521.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.521.900,00** |
| 84 | `INV/08/2021/00409` | 2021-08-27 | Murni, Tk | Sales 4 | `Lunas` | Rp 1.521.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.521.900,00** |
| 85 | `INV/09/2021/00510` | 2021-09-23 | Murni, Tk | Sales 4 | `Lunas` | Rp 1.521.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.521.900,00** |
| 86 | `INV/10/2021/00247` | 2021-10-12 | Toko Ananda Stationery | Sales 1 | `Lunas` | Rp 1.510.272,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.510.272,00** |
| 87 | `INV/06/2021/00467` | 2021-06-29 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 1.464.672,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.464.672,00** |
| 88 | `INV/05/2021/00053` | 2021-05-06 | AHAD ATK | Sales 2 | `Lunas` | Rp 1.436.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.436.400,00** |
| 89 | `INV/01/2021/00113` | 2021-01-12 | Toko Maju Jaya Lestari | Sales 3 | `Lunas` | Rp 1.432.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.432.125,00** |
| 90 | `INV/12/2021/00079` | 2021-12-03 | Nusantara Kertas (Depok) | Sales 3 | `Lunas` | Rp 1.366.875,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.366.875,00** |
| 91 | `INV/03/2021/00095` | 2021-03-04 | Toko AnugerahStationery | Sales 1 | `Lunas` | Rp 1.352.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.352.800,00** |
| 92 | `INV/01/2021/00295` | 2021-01-26 | TB Nirwana Agung | Sales 4 | `Lunas` | Rp 1.254.240,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.254.240,00** |
| 93 | `INV/07/2021/00147` | 2021-07-15 | Sinar Jaya Abadi | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 94 | `INV/08/2021/00281` | 2021-08-21 | Agen Murah Murah | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 95 | `INV/08/2021/00356` | 2021-08-25 | Gama ATK | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 96 | `INV/08/2021/00417` | 2021-08-27 | Makmur Toko | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 97 | `INV/08/2021/00418` | 2021-08-27 | Jaya Elektrik | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 98 | `INV/08/2021/00430` | 2021-08-28 | Jaya Listrik | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 99 | `INV/08/2021/00504` | 2021-08-30 | Agen Elektrik | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 100 | `INV/08/2021/00505` | 2021-08-30 | Indah Toko | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 101 | `INV/09/2021/00376` | 2021-09-17 | Sinar Cahaya Terang | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 102 | `INV/09/2021/00452` | 2021-09-21 | Arman Listrik Toko | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 103 | `INV/09/2021/00480` | 2021-09-22 | Elvina Elektrik Toko | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 104 | `INV/09/2021/00523` | 2021-09-23 | Berkat Toko | Sales 5 | `Lunas` | Rp 1.248.984,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.248.984,00** |
| 105 | `INV/06/2021/00138` | 2021-06-09 | Tk Al-Amin | Sales 1 | `Lunas` | Rp 1.223.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.223.600,00** |
| 106 | `INV-Mksr/05/2021/00002` | 2021-05-06 | ELANG | Sales Mksr 1 | `Lunas` | Rp 1.219.428,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.219.428,00** |
| 107 | `INV/03/2021/00486` | 2021-03-24 | Stamsett Indo Sukses | Sales 1 | `Lunas` | Rp 4.856.723,00 | Rp 3.649.178,00 | Rp 0,00 | Rp 0,00 | **Rp 1.207.545,00** |
| 108 | `INV/10/2021/00244` | 2021-10-12 | TIMUR SEJAHTERA | Sales 1 | `Lunas` | Rp 1.207.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.207.500,00** |
| 109 | `INV/10/2021/00440` | 2021-10-21 | Laguna | Sales 4 | `Lunas` | Rp 1.200.825,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.200.825,00** |
| 110 | `INV/01/2021/00169` | 2021-01-15 | PD Sinar Laut Stationary | Sales 1 | `Lunas` | Rp 1.468.928,00 | Rp 275.424,00 | Rp 0,00 | Rp 0,00 | **Rp 1.193.504,00** |
| 111 | `INV/07/2021/00215` | 2021-07-21 | Dunia Susu | Sales 5 | `Lunas` | Rp 1.188.009,90 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.188.009,90** |
| 112 | `INV/10/2021/00121` | 2021-10-06 | Sarah | Sales 2 | `Lunas` | Rp 1.175.460,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.175.460,00** |
| 113 | `INV/10/2021/00362` | 2021-10-16 | LIA FotoCopy | Sales 2 | `Lunas` | Rp 1.152.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.152.000,00** |
| 114 | `INV/03/2021/00576` | 2021-03-31 | STAR PRINT | Sales 3 | `Lunas` | Rp 1.128.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.128.600,00** |
| 115 | `INV/10/2021/00314` | 2021-10-14 | KALAWATU PRIMA | Sales 1 | `Lunas` | Rp 1.116.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.116.000,00** |
| 116 | `INV/05/2021/00109` | 2021-05-18 | Eropa Degital | Sales 4 | `Lunas` | Rp 1.111.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.111.500,00** |
| 117 | `INV/02/2021/00347` | 2021-02-18 | Lili Jaya | Sales 3 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 118 | `INV/04/2021/00005` | 2021-04-01 | Pramudya | Sales 2 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 119 | `INV/04/2021/00022` | 2021-04-01 | PT Arema Makmur Bersaudara | Sales 4 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 120 | `INV/11/2021/00053` | 2021-11-03 | Inti Jaya | Sales 1 | `Lunas` | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.094.400,00** |
| 121 | `INV-Mksr/07/2021/00017` | 2021-07-21 | TK.HIDAYAH | Sales Mksr 1 | `Lunas` | Rp 1.055.520,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.055.520,00** |
| 122 | `INV/03/2021/00445` | 2021-03-23 | SENTOSA ( Jatinegara) | Sales 4 | `Lunas` | Rp 1.026.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.026.000,00** |
| 123 | `INV/04/2021/00389` | 2021-04-30 | Sinar Stationery | Sales 4 | `Lunas` | Rp 1.026.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.026.000,00** |
| 124 | `INV/06/2021/00025` | 2021-06-03 | TB Nirwana Agung | Sales 4 | `Lunas` | Rp 5.447.062,50 | Rp 4.421.062,50 | Rp 0,00 | Rp 0,00 | **Rp 1.026.000,00** |
| 125 | `INV/09/2021/00156` | 2021-09-08 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 1.017.640,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.017.640,00** |
| 126 | `INV/07/2021/00314` | 2021-07-29 | PD ERACA | Sales 3 | `Lunas` | Rp 1.014.600,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.014.600,00** |
| 127 | `INV/07/2021/00142` | 2021-07-15 | Subur, Tk | Sales 2 | `Lunas` | Rp 1.004.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 1.004.250,00** |
| 128 | `INV/05/2021/00075` | 2021-05-07 | Toko Kartika | Sales 1 | `Lunas` | Rp 998.092,80 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 998.092,80** |
| 129 | `INV-Mksr/06/2021/00020` | 2021-06-14 | DC 2 ATK | Sales Mksr 2 | `Lunas` | Rp 937.417,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 937.417,50** |
| 130 | `INV-Mksr/06/2021/00007` | 2021-06-07 | DC 2 ATK | Sales Mksr 2 | `Lunas` | Rp 899.920,80 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 899.920,80** |
| 131 | `INV/01/2021/00068` | 2021-01-11 | Cahaya Central Cemerlang | Sales 1 | `Lunas` | Rp 889.350,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 889.350,00** |
| 132 | `INV/02/2021/00028` | 2021-02-02 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 6.490.685,62 | Rp 5.607.185,62 | Rp 0,00 | Rp 0,00 | **Rp 883.500,00** |
| 133 | `INV/02/2021/00207` | 2021-02-10 | Era Sukses | Sales 4 | `Lunas` | Rp 883.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 883.500,00** |
| 134 | `INV/03/2021/00437` | 2021-03-22 | PJ Paper Work | Sales 1 | `Lunas` | Rp 876.546,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 876.546,00** |
| 135 | `INV/02/2021/00508` | 2021-02-26 | Eropa Degital | Sales 4 | `Lunas` | Rp 876.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 876.000,00** |
| 136 | `INV/04/2021/00254` | 2021-04-19 | Lotus Stationnary | Sales 4 | `Lunas` | Rp 871.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 871.200,00** |
| 137 | `INV/06/2021/00461` | 2021-06-29 | YEN  YEN | Sales 1 | `Lunas` | Rp 851.700,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 851.700,00** |
| 138 | `INV/09/2021/00638` | 2021-09-29 | ABC ( Bogor) | Sales 3 | `Lunas` | Rp 842.688,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 842.688,00** |
| 139 | `INV/08/2021/00412` | 2021-08-27 | AZZA MART | Sales 5 | `Lunas` | Rp 907.200,00 | Rp 67.025,00 | Rp 0,00 | Rp 0,00 | **Rp 840.175,00** |
| 140 | `INV/01/2021/00363` | 2021-01-28 | Sinar Mas Stationery | Sales 4 | `Lunas` | Rp 837.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 837.000,00** |
| 141 | `INV/08/2021/00380` | 2021-08-26 | ABC ( Bogor) | Sales 3 | `Lunas` | Rp 1.926.600,00 | Rp 1.094.400,00 | Rp 0,00 | Rp 0,00 | **Rp 832.200,00** |
| 142 | `INV/03/2021/00060` | 2021-03-04 | TB Sumber Ilmu | Sales 4 | `Lunas` | Rp 831.937,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 831.937,50** |
| 143 | `INV/11/2021/00225` | 2021-11-12 | Toko Moric | Sales 2 | `Lunas` | Rp 821.440,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 821.440,00** |
| 144 | `INV/02/2021/00325` | 2021-02-17 | Laguna | Sales 4 | `Lunas` | Rp 3.182.700,00 | Rp 2.361.450,00 | Rp 0,00 | Rp 0,00 | **Rp 821.250,00** |
| 145 | `INV/11/2021/00329` | 2021-11-19 | Laguna | Sales 4 | `Lunas` | Rp 821.250,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 821.250,00** |
| 146 | `INV/04/2021/00305` | 2021-04-22 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 2.712.487,50 | Rp 1.891.687,50 | Rp 0,00 | Rp 0,00 | **Rp 820.800,00** |
| 147 | `INV/06/2021/00406` | 2021-06-24 | CLORIS | Sales 4 | `Lunas` | Rp 3.283.200,00 | Rp 2.462.400,00 | Rp 0,00 | Rp 0,00 | **Rp 820.800,00** |
| 148 | `INV/08/2021/00388` | 2021-08-24 | Bintang Abadi Sukses Selalu PT | Sales 1 | `Lunas` | Rp 819.720,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 819.720,00** |
| 149 | `INV/08/2021/00394` | 2021-08-26 | Bintang Abadi Sukses Selalu PT | Sales 1 | `Lunas` | Rp 819.720,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 819.720,00** |
| 150 | `INV/10/2021/00065` | 2021-10-04 | Arta Media | Sales 2 | `Lunas` | Rp 814.112,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 814.112,00** |
| 151 | `INV/02/2021/00484` | 2021-02-25 | Melati Rico | Sales 2 | `Lunas` | Rp 808.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 808.500,00** |
| 152 | `INV/12/2021/00015` | 2021-12-01 | Toko Duta 2000 | Sales 3 | `Lunas` | Rp 804.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 804.000,00** |
| 153 | `INV/12/2021/00448` | 2021-12-30 | AHAD ATK | Sales 2 | `Lunas` | Rp 804.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 804.000,00** |
| 154 | `INV/07/2021/00014` | 2021-07-01 | CV. Merdeka | Sales 2 | `Lunas` | Rp 798.300,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 798.300,00** |
| 155 | `INV/12/2021/00271` | 2021-12-15 | Bahari Makmur | Sales 3 | `Lunas` | Rp 793.440,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 793.440,00** |
| 156 | `INV/03/2021/00232` | 2021-03-12 | TOKO LUWES | Sales 1 | `Lunas` | Rp 782.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 782.400,00** |
| 157 | `INV/03/2021/00028` | 2021-03-02 | Citra Stationary | Sales 2 | `Lunas` | Rp 780.368,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 780.368,00** |
| 158 | `INV/05/2021/00208` | 2021-05-28 | Palito Susu Toko | Sales 5 | `Lunas` | Rp 1.694.790,00 | Rp 915.420,00 | Rp 0,00 | Rp 0,00 | **Rp 779.370,00** |
| 159 | `INV/01/2021/00404` | 2021-01-29 | JBC STATIONERY | Sales 1 | `Lunas` | Rp 773.120,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 773.120,00** |
| 160 | `INV/02/2021/00324` | 2021-02-17 | Laguna | Sales 4 | `Lunas` | Rp 770.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 770.100,00** |
| 161 | `INV/07/2021/00324` | 2021-07-29 | Laguna | Sales 4 | `Lunas` | Rp 770.100,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 770.100,00** |
| 162 | `INV/01/2021/00389` | 2021-01-28 | AHAD ATK | Sales 2 | `Lunas` | Rp 763.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 763.800,00** |
| 163 | `INV/02/2021/00128` | 2021-02-05 | Rezky Berkah Stationery | Sales 3 | `Lunas` | Rp 763.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 763.800,00** |
| 164 | `INV/08/2021/00187` | 2021-08-14 | Insan Stationery | Sales 2 | `Lunas` | Rp 763.800,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 763.800,00** |
| 165 | `INV-Mksr/05/2021/00010` | 2021-05-20 | TK. SURYA KENCANA | Sales Mksr 2 | `Lunas` | Rp 742.590,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 742.590,00** |
| 166 | `INV/12/2021/00120` | 2021-12-06 | Subur, Tk | Sales 2 | `Lunas` | Rp 735.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 735.000,00** |
| 167 | `INV/11/2021/00139` | 2021-11-09 | Laguna | Sales 4 | `Lunas` | Rp 2.648.737,50 | Rp 1.926.037,50 | Rp 0,00 | Rp 0,00 | **Rp 722.700,00** |
| 168 | `INV-Mksr/10/2021/00018` | 2021-10-29 | PLUTO STATIONARY | Sales Mksr 2 | `Lunas` | Rp 719.652,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 719.652,00** |
| 169 | `INV/02/2021/00533` | 2021-02-26 | AHAD ATK | Sales 2 | `Lunas` | Rp 716.300,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 716.300,00** |
| 170 | `INV/06/2021/00079` | 2021-06-07 | BINTANG JAKARTA | Sales 3 | `Lunas` | Rp 716.300,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 716.300,00** |
| 171 | `INV/07/2021/00317` | 2021-07-29 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 706.420,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 706.420,00** |
| 172 | `INV/07/2021/00318` | 2021-07-29 | SINAR KENCANA CV. | Sales 3 | `Lunas` | Rp 706.420,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 706.420,00** |
| 173 | `INV/02/2021/00453` | 2021-02-23 | Citra Stationary | Sales 2 | `Lunas` | Rp 1.395.481,60 | Rp 697.740,80 | Rp 0,00 | Rp 0,00 | **Rp 697.740,80** |
| 174 | `INV/03/2021/00506` | 2021-03-25 | KAMBOJA JAYA | Sales 1 | `Lunas` | Rp 697.125,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 697.125,00** |
| 175 | `INV/04/2021/00133` | 2021-04-10 | TOKO LUWES | Sales 1 | `Lunas` | Rp 1.548.600,00 | Rp 876.000,00 | Rp 0,00 | Rp 0,00 | **Rp 672.600,00** |
| 176 | `INV/11/2021/00345` | 2021-11-19 | MITRA KARYA RAWAPANJANG PT. | Sales 4 | `Lunas` | Rp 656.122,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 656.122,50** |
| 177 | `INV-Mksr/07/2021/00014` | 2021-07-17 | TK.HIDAYAH | Sales Mksr 1 | `Lunas` | Rp 638.380,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 638.380,00** |
| 178 | `INV/10/2021/00358` | 2021-10-16 | Toko Paramita | Sales 2 | `Lunas` | Rp 636.240,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 636.240,00** |
| 179 | `INV/03/2021/00051` | 2021-03-03 | Usaha Makmur | Sales 2 | `Lunas` | Rp 2.349.280,00 | Rp 1.731.040,00 | Rp 0,00 | Rp 0,00 | **Rp 618.240,00** |
| 180 | `INV/11/2021/00204` | 2021-11-12 | AXELOUIS PERKASA ABADI PT | Sales 1 | `Lunas` | Rp 607.406,25 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 607.406,25** |
| 181 | `INV/11/2021/00500` | 2021-11-27 | TOKO ABADI | Sales 2 | `Lunas` | Rp 603.840,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 603.840,00** |
| 182 | `INV/09/2021/00027` | 2021-09-02 | Dunia Baru Toko. | Sales 4 | `Lunas` | Rp 1.590.225,00 | Rp 993.750,00 | Rp 0,00 | Rp 0,00 | **Rp 596.475,00** |
| 183 | `INV/11/2021/00029` | 2021-11-02 | Dunia Baru Toko. | Sales 4 | `Lunas` | Rp 596.475,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 596.475,00** |
| 184 | `INV/02/2021/00101` | 2021-02-04 | Lim Yuliawati | Sales 1 | `Lunas` | Rp 581.210,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 581.210,00** |
| 185 | `INV/07/2021/00034` | 2021-07-03 | Lim Yuliawati | Sales 1 | `Lunas` | Rp 558.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 558.000,00** |
| 186 | `INV/03/2021/00118` | 2021-03-05 | ACC PUTRA | Sales 3 | `Lunas` | Rp 557.118,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 557.118,00** |
| 187 | `INV/07/2021/00043` | 2021-07-06 | Noval Toko | Sales 5 | `Lunas` | Rp 554.403,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 554.403,50** |
| 188 | `INV/07/2021/00090` | 2021-07-06 | Noval Toko | Sales 5 | `Lunas` | Rp 554.403,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 554.403,50** |
| 189 | `INV/07/2021/00198` | 2021-07-21 | Sukses Cemerlang | Sales 2 | `Lunas` | Rp 544.500,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 544.500,00** |
| 190 | `INV-Mksr/01/2021/00021` | 2021-01-26 | ANDINI FOTO COPY | (Kosong) | `Lunas` | Rp 543.799,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 543.799,00** |
| 191 | `INV/02/2021/00281` | 2021-02-15 | Kenzie Stationery | Sales 3 | `Lunas` | Rp 541.424,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 541.424,00** |
| 192 | `INV/10/2021/00422` | 2021-10-19 | PT Vina General | Sales 1 | `Lunas` | Rp 541.424,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 541.424,00** |
| 193 | `INV-Mksr/04/2021/00001` | 2021-04-07 | KPRI UNM | (Kosong) | `Lunas` | Rp 540.900,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 540.900,00** |
| 194 | `INV/09/2021/00509` | 2021-09-23 | Wijaya  TK. | Sales 4 | `Lunas` | Rp 3.637.725,00 | Rp 3.131.475,00 | Rp 0,00 | Rp 0,00 | **Rp 506.250,00** |
| 195 | `INV/11/2021/00141` | 2021-11-09 | KARUNIA GEMILANG MANDIRI PT. | Sales 4 | `Lunas` | Rp 501.187,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 501.187,50** |
| 196 | `INV-Mksr/09/2021/00001` | 2021-09-07 | FC SINAR REJEKI | Sales Mksr 1 | `Lunas` | Rp 490.050,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 490.050,00** |
| 197 | `INV/05/2021/00018` | 2021-05-04 | Anugrah Jaya | Sales 1 | `Lunas` | Rp 486.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 486.400,00** |
| 198 | `INV/10/2021/00444` | 2021-10-21 | GANIF CEMERLANG | Sales 4 | `Lunas` | Rp 486.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 486.000,00** |
| 199 | `INV/08/2021/00454` | 2021-08-30 | CV Bina Mandiri Stationery | Sales 1 | `Lunas` | Rp 480.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 480.000,00** |
| 200 | `INV/09/2021/00502` | 2021-09-23 | SAMURAH | Sales 4 | `Lunas` | Rp 480.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 480.000,00** |
| 201 | `INV/02/2021/00326` | 2021-02-17 | Laguna | Sales 4 | `Lunas` | Rp 475.593,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 475.593,75** |
| 202 | `INV/11/2021/00107` | 2021-11-08 | Joy Jaya Karya | Sales 1 | `Lunas` | Rp 475.593,75 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 475.593,75** |
| 203 | `INV/04/2021/00371` | 2021-04-28 | MURNI Toko | Sales 3 | `Lunas` | Rp 460.350,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 460.350,00** |
| 204 | `INV/07/2021/00049` | 2021-07-06 | Haji Musa Toko | Sales 5 | `Lunas` | Rp 459.902,62 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 459.902,62** |
| 205 | `INV/08/2021/00282` | 2021-08-21 | Listrik Toko | Sales 5 | `Lunas` | Rp 441.408,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 441.408,00** |
| 206 | `INV-Mksr/10/2021/00007` | 2021-10-15 | FC.PUTRA SEHATI | Sales Mksr 2 | `Lunas` | Rp 697.756,50 | Rp 258.556,50 | Rp 0,00 | Rp 0,00 | **Rp 439.200,00** |
| 207 | `INV-Mksr/06/2021/00031` | 2021-06-22 | FC CAHAYA ANUGERAH | Sales Mksr 1 | `Lunas` | Rp 761.305,50 | Rp 327.168,00 | Rp 0,00 | Rp 0,00 | **Rp 434.137,50** |
| 208 | `INV/07/2021/00224` | 2021-07-23 | AL Fajri Halim 3 | Sales 5 | `Lunas` | Rp 420.003,50 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 420.003,50** |
| 209 | `INV/03/2021/00528` | 2021-03-27 | PT ICON GEMILANG | Sales 2 | `Lunas` | Rp 3.522.866,00 | Rp 3.132.682,00 | Rp 0,00 | Rp 0,00 | **Rp 390.184,00** |
| 210 | `INV/12/2021/00188` | 2021-12-09 | ISTANA ATK | Sales 1 | `Lunas` | Rp 819.600,00 | Rp 471.840,00 | Rp 0,00 | Rp 0,00 | **Rp 347.760,00** |
| 211 | `INV/04/2021/00351` | 2021-04-27 | LIA FotoCopy | Sales 2 | `Lunas` | Rp 334.080,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 334.080,00** |
| 212 | `INV/06/2021/00211` | 2021-06-12 | Sumber jaya Agung | Sales 5 | `Lunas` | Rp 331.056,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 331.056,00** |
| 213 | `INV/05/2021/00207` | 2021-05-28 | ROS Toko | Sales 5 | `Lunas` | Rp 316.154,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 316.154,00** |
| 214 | `INV/06/2021/00380` | 2021-06-23 | Tunsiang | Sales 4 | `Lunas` | Rp 290.400,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 290.400,00** |
| 215 | `INV/02/2021/00429` | 2021-02-22 | BERKAHATI CV. | Sales 3 | `Lunas` | Rp 264.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 264.000,00** |
| 216 | `INV/07/2021/00089` | 2021-07-06 | Haji Musa Toko | Sales 5 | `Lunas` | Rp 459.902,62 | Rp 197.400,44 | Rp 0,00 | Rp 0,00 | **Rp 262.502,19** |
| 217 | `INV/09/2021/00239` | 2021-09-10 | Toko Pandawa Stationery Shop | Sales 1 | `Lunas` | Rp 4.723.300,00 | Rp 4.480.100,00 | Rp 0,00 | Rp 0,00 | **Rp 243.200,00** |
| 218 | `INV/07/2021/00223` | 2021-07-23 | Olahraga dan Sport Toko | Sales 5 | `Lunas` | Rp 441.408,00 | Rp 211.508,00 | Rp 0,00 | Rp 0,00 | **Rp 229.900,00** |
| 219 | `INV/07/2021/00008` | 2021-07-01 | PRIDAV TOKO | Sales 5 | `Lunas` | Rp 220.704,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 220.704,00** |
| 220 | `INV/08/2021/00098` | 2021-08-07 | Syifa Toko | Sales 5 | `Lunas` | Rp 220.704,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 220.704,00** |
| 221 | `INV/08/2021/00411` | 2021-08-27 | AZZA MART | Sales 5 | `Lunas` | Rp 220.704,00 | Rp 9.196,00 | Rp 0,00 | Rp 0,00 | **Rp 211.508,00** |
| 222 | `INV/08/2021/00099` | 2021-08-07 | Syifa Toko | Sales 5 | `Lunas` | Rp 210.001,75 | Rp 7.500,06 | Rp 0,00 | Rp 0,00 | **Rp 202.501,69** |
| 223 | `INV/03/2021/00240` | 2021-03-12 | Duta Stationery (Psr Minggu) | Sales 3 | `Lunas` | Rp 200.640,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 200.640,00** |
| 224 | `INV-Mksr/03/2021/00001` | 2021-03-01 | TK.RAHMAT JAYA | (Kosong) | `Lunas` | Rp 1.275.458,25 | Rp 1.094.693,25 | Rp 0,00 | Rp 0,00 | **Rp 180.765,00** |
| 225 | `INV/02/2021/00359` | 2021-02-18 | Anugerah Prima Indojaya | Sales 1 | `Lunas` | Rp 315.000,00 | Rp 157.500,00 | Rp 0,00 | Rp 0,00 | **Rp 157.500,00** |
| 226 | `INV/07/2021/00148` | 2021-07-15 | Lilis Kosmetik Toko | Sales 5 | `Lunas` | Rp 344.401,75 | Rp 195.001,62 | Rp 0,00 | Rp 0,00 | **Rp 149.400,12** |
| 227 | `INV/05/2021/00196` | 2021-05-27 | Bintang Stationery (Roni) | Sales 1 | `Lunas` | Rp 4.046.062,50 | Rp 3.923.812,50 | Rp 0,00 | Rp 0,00 | **Rp 122.250,00** |
| 228 | `INV/07/2021/00009` | 2021-07-01 | Permai Toko | Sales 5 | `Lunas` | Rp 220.704,00 | Rp 101.156,00 | Rp 0,00 | Rp 0,00 | **Rp 119.548,00** |
| 229 | `INV/10/2021/00214` | 2021-10-09 | Anugerah Prima Indojaya | Sales 1 | `Lunas` | Rp 105.000,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 105.000,00** |
| 230 | `INV/08/2021/00049` | 2021-08-05 | PT Arema Makmur Bersaudara | Sales 4 | `Lunas` | Rp 89.200,00 | Rp 0,00 | Rp 0,00 | Rp 0,00 | **Rp 89.200,00** |
| 231 | `INV/02/2021/00156` | 2021-02-06 | Ridwan Irfandi | Sales 2 | `Lunas` | Rp 10.047.307,50 | Rp 9.963.517,50 | Rp 0,00 | Rp 0,00 | **Rp 83.790,00** |
| 232 | `INV/06/2021/00084` | 2021-06-07 | PD Dian Stationery | Sales 4 | `Lunas` | Rp 1.155.937,50 | Rp 1.131.787,50 | Rp 0,00 | Rp 0,00 | **Rp 24.150,00** |
