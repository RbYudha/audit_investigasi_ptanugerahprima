# Kertas Kerja Pemeriksaan — Rincian Faktur Penjualan Tahunan

- **Kode KKP:** KKP-TAHAP2-FP
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Format Dokumen:** Dokumen konsolidasi tahunan (*satu file `.md`*) — hasil tahun berikutnya (2025, 2024, dst.) akan ditambahkan langsung sebagai bagian baru di file ini.
- **Prinsip Pembacaan:** Seluruh nominal dihitung **1 kali per `Nomor #` faktur** (bukan dijumlah ulang per baris item) dan wajib disandingkan dengan **Rincian Penerimaan Penjualan**, **Retur Penjualan**, serta **Rekening Koran Bank asli** sebelum menyimpulkan adanya selisih kas/bank.

---

## Ringkasan Lintas Tahun

| Tahun | Cakupan Tanggal | Jumlah Faktur | Pelanggan Unik | Total Faktur (`Header Total`) | Diskon/Pengurang Header (`Sub+Biaya−Total`) | Gap `Total − (Bayar+Piutang)` | Piutang Lewat Jatuh Tempo | Status |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **2026** | 05 Jan–22 Des 2026 | 4.400 | 343 | Rp 33.481.566.039,64 | Rp 1.147.581.300,00 *(2.004 faktur)* | Rp 92.936.360,19 *(50 faktur)* | Rp 9.563.407.466,41 *(1.140 faktur)* | Selesai |
| **2025** | 02 Jan–31 Des 2025 | 4.514 | 362 | Rp 26.891.251.208,16 | Rp 1.319.338.500,00 *(2.120 faktur)* | Rp 193.404.129,93 *(87 faktur)* | Rp 246.607.939,55 *(37 faktur)* | Selesai |
| **2024** | 02 Jan–31 Des 2024 | 5.753 | 384 | Rp 36.475.921.461,16 | Rp 1.261.607.700,00 *(1.697 faktur)* | Rp 228.915.447,26 *(107 faktur)* | Rp 2.488.900,00 *(2 faktur)* | Selesai |
| **2023** *(s/d Okt)* | 02 Jan–31 Okt 2023* | 3.822 | 362 | Rp 29.140.912.347,62 | Rp 429.147.000,10 *(455 faktur)* | Rp 752.628.668,56 *(92 faktur)** | Rp 0,00 *(0 faktur)* | Selesai *(Nov–Des belum ada)* |
| **2022** *(s/d Okt)* | 03 Jan–31 Okt 2022* | 4.554 | 399 | Rp 31.221.054.123,07 | Rp -366.300,00 *(1 faktur)*** | Rp 651.624.858,26 *(153 faktur)*** | Rp 0,00 *(0 faktur)* | Selesai *(Nov–Des belum ada)* |
| **2021** | 05 Jan–31 Des 2021 | 6.192 | 553 | Rp 33.184.337.433,89 | Rp -348.749.213,36 *(68 faktur)**** | Rp 892.209.486,20 *(232 faktur)* | Rp 0,00 *(0 faktur)* | Selesai |
| **2020** *(Nov–Des)* | 26 Nov–23 Des 2020 | 329 | 157 | Rp 940.082.086,74 | Rp 0,00 *(0 faktur)* | Rp 6.588.592,50 *(4 faktur)* | Rp 0,00 *(0 faktur)* | Selesai |
| **Total 2020–2026** | — | **29.564** | — | **Rp 191.335.124.700,28** | **Rp 3.808.558.986,74 *(6.345 faktur)*** | **Rp 2.818.307.542,90 *(725 faktur)*** | **Rp 9.812.504.305,96 *(1.179 faktur)*** | **Lengkap** |

*(\*Catatan 2023: data CSV hanya mencakup Jan–Okt 2023; dan Rp 470,75 jt dari Gap 2023 cocok secara DPP dengan `Retur Penjualan (Umum)` Feb 2023 Rp -424,10 jt. \*\*Catatan 2022: data CSV hanya mencakup Jan–Okt 2022; tidak terdapat pengurang header (1 faktur berselisih `-Rp 366.300,00` atau +11% PPN di atas SubTotal); dan Rp 244,20 jt dari Gap 2022 cocok secara DPP dengan `Retur Penjualan` Mei 2022 Rp -220,00 jt. \*\*\*Catatan 2021: selisih header negatif `-Rp 348,75 jt` berasal dari penambahan PPN 10% di atas `SubTotal` pada faktur `PT KHARISMA INTERPLAST PRA` Mei–Agt 2021. Seluruh rentang tahun 2020–2026 yang tersedia telah selesai diperiksa.)*

---

## Tahun 2026

- **Sumber Data:** `data accurate/faktur_penjualan/rincian_faktur_penjualan_ptanugerahprima_2026.xlsx` (93.829 baris XML, tercetak 23 Des 2026 pukul 15:08)
- **Cut-Off Pengujian Jatuh Tempo:** 23 Desember 2026
- **Status Dokumen:** `[TERVERIFIKASI]` *(angka saldo & penjumlahan di file Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab pengurang faktur, gap pelunasan, dan piutang lewat jatuh tempo)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **4.400 / 343** | Rentang: `2026-01-05` s/d `2026-12-22` |
| Nilai Bruto (`Qty × @Harga`) | 45.997.116.788,92 | — |
| Diskon Item | 13.477.987.615,39 | 29,30% dari nilai bruto |
| `Header SubTotal` | 34.629.147.339,64 | — |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **33.481.566.039,64** | — |
| **Selisih `SubTotal + Biaya − Total`** | **1.147.581.300,00** | Muncul di **2.004 faktur** (45,5% dari total faktur) — indikasi diskon/potongan tingkat faktur |
| `Total Pembayaran` (di modul Faktur) | 20.571.901.720,97 | — |
| `Total Piutang` | 12.816.727.958,48 | Termasuk `Rp 9.563.407.466,41` lewat jatuh tempo |
| `Total Piutang Pajak` | 0,00 | — |
| **Gap `Total − (Pembayaran + Piutang + Piutang Pajak)`** | **92.936.360,19** | Muncul di **50 faktur** (`> Rp 1`) — `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| `Sum Penjualan` (DPP)* | 28.320.041.521,65 | *Partial pada faktur multi-halaman (lihat Catatan Teknis)* |
| `Sum PPN Barang`* | 3.115.102.529,22 | *Partial pada faktur multi-halaman (lihat Catatan Teknis)* |

### 2. Rekapitulasi per Status Faktur (`[TERVERIFIKASI]`)

| Status | Jumlah Faktur | Total Faktur (Rp) | Pembayaran (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: |
| `Lunas` | 2.899 | 20.214.252.977,99 | 20.129.662.167,80 | 0,00 |
| `Belum Lunas` | 1.501 | 13.267.313.061,65 | 442.239.553,17 | 12.816.727.958,48 |

> **Perhatian:** Pada status **`Lunas`** sendiri terdapat selisih `Total − Pembayaran` sebesar **Rp 84.590.810,19** (sisanya Rp 8.345.550,00 berada pada status `Belum Lunas`). Ini perlu segera disandingkan dengan **Retur Penjualan / Kredit Memo / Penerimaan Penjualan** untuk memastikan tidak ada pengurangan tagihan tanpa bukti sah. `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

### 3. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | Belum Lunas | SubTotal (Rp) | Pengurang Header (Rp) | % Pengurang Header | Total (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `Sales 1` | 1.488 | 445 | 9.438.470.719,74 | 322.103.600,00 | 3,41% | 9.116.367.119,74 | 3.808.142.622,43 |
| `Heroson Widjaja` | 348 | 145 | 7.970.004.464,90 | 133.303.800,00 | 1,67% | 7.836.700.664,90 | 3.094.619.279,71 |
| `Sales 2` | 1.092 | 353 | 7.405.314.226,28 | 243.753.600,00 | 3,29% | 7.161.560.626,28 | 2.471.526.255,91 |
| `Sales 3` | 778 | 271 | 5.101.638.859,85 | 280.251.600,00 | **5,49%** | 4.821.387.259,85 | 1.368.011.184,09 |
| `Sales 4` | 676 | 281 | 4.543.247.863,70 | 168.168.700,00 | 3,70% | 4.375.079.163,70 | 1.992.724.056,40 |
| `Sales 5` | 13 | 3 | 162.481.267,66 | 0,00 | 0,00% | 162.481.267,66 | 75.923.521,40 |
| `(Kosong)` | 5 | 3 | 7.989.937,50 | 0,00 | 0,00% | 7.989.937,50 | 5.781.038,54 |

- **Catatan Pengendalian Internal:** Penggunaan label generik `Sales 1` s/d `Sales 5` (dan 5 faktur tanpa nama *sales*) menyulitkan penelusuran tanggung jawab personal; perlu daftar pemetaan resmi nama personel di balik label tersebut. `[PERLU KONFIRMASI]`
- **Pola Rasio:** `Sales 3` memiliki persentase pengurang header tertinggi (**5,49%**), jauh di atas rata-rata gabungan (3,31%) maupun `Heroson Widjaja` (1,67%). `[INDIKASI/HIPOTESIS]`

### 4. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Pengurang Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Miranda` | 4.234 | 32.025.781.528,66 | 1.112.984.100,00 |
| `Lastri Accounting` | 166 | 1.455.784.510,97 | 34.597.200,00 |

| Bulan | Faktur | SubTotal (Rp) | Pengurang Header (Rp) | Total (Rp) | Piutang (Rp) |
| :---: | ---: | ---: | ---: | ---: | ---: |
| `2026-01` | 391 | 2.590.255.223,38 | 146.462.100,00 | 2.443.793.123,38 | 71.569.485,34 |
| `2026-02` | 365 | 2.496.096.284,08 | 98.246.600,00 | 2.397.849.684,08 | 63.701.585,00 |
| `2026-03` | 201 | 1.484.772.892,64 | 63.674.300,00 | 1.421.098.592,64 | 4.796.526,18 |
| `2026-04` | 409 | 3.074.094.178,17 | 116.507.600,00 | 2.957.586.578,17 | 334.909.475,50 |
| `2026-05` | 300 | 2.588.099.570,97 | 73.884.000,00 | 2.514.215.570,97 | 131.782.626,38 |
| `2026-06` | 397 | 3.167.845.431,59 | 91.460.900,00 | 3.076.384.531,59 | 458.809.710,38 |
| `2026-07` | 533 | 5.049.721.912,46 | 173.787.900,00 | 4.875.934.012,46 | 1.833.394.151,59 |
| `2026-08` | 396 | 3.586.520.181,92 | 115.904.500,00 | 3.470.615.681,92 | 1.514.054.060,15 |
| `2026-09` | 423 | 3.082.106.521,53 | 106.772.700,00 | 2.975.333.821,53 | 1.663.966.028,73 |
| `2026-10` | 410 | 3.201.658.853,54 | 85.574.200,00 | 3.116.084.653,54 | 2.757.976.878,89 |
| `2026-11` | 347 | 2.791.048.687,98 | 69.577.300,00 | 2.721.471.387,98 | 2.524.904.188,98 |
| `2026-12` | 228 | 1.516.927.601,38 | 5.729.200,00 | 1.511.198.401,38 | 1.456.863.241,38 |

---

### 5. Temuan Prioritas & Daftar Sampel Uji Lanjut

#### A. Gap `Total − (Pembayaran + Piutang + Piutang Pajak)` = **Rp 92.936.360,19** (50 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 15 faktur dengan selisih terbesar (perlu dicek apakah tertutup oleh Retur Penjualan / Kredit Memo / Uang Muka, atau ada ketidaksesuaian pencatatan):

| No. Faktur | Tanggal | Pelanggan | Sales | Status | Total (Rp) | Pembayaran (Rp) | Piutang (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `INV/08/2026/00017` | 2026-08-03 | Toko Paramita | `Sales 2` | `Lunas` | 6.525.000,00 | 0,00 | 0,00 | **6.525.000,00** |
| `INV/12/2026/00071` | 2026-12-05 | PT THEA THEO STATIONARY | `Sales 2` | `Lunas` | 5.998.125,00 | 0,00 | 0,00 | **5.998.125,00** |
| `INV/03/2026/00166` | 2026-03-30 | ASIA FOTO | `Heroson Widjaja` | `Lunas` | 131.692.920,00 | 126.652.920,00 | 0,00 | **5.040.000,00** |
| `INV/09/2026/00019` | 2026-09-01 | Sinar Timur | `Sales 4` | `Lunas` | 5.012.766,00 | 0,00 | 0,00 | **5.012.766,00** |
| `INV/02/2026/00132` | 2026-02-09 | Wijaya TK. | `Sales 4` | `Lunas` | 4.651.200,00 | 0,00 | 0,00 | **4.651.200,00** |
| `INV/04/2026/00256` | 2026-04-18 | Ridwan Irfandi | `Sales 1` | `Lunas` | 4.584.000,00 | 0,00 | 0,00 | **4.584.000,00** |
| `INV/12/2026/00101` | 2026-12-09 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | `Belum Lunas` | 46.908.378,00 | 0,00 | 43.531.128,00 | **3.377.250,00** |
| `INV/09/2026/00282` | 2026-09-18 | CYRUS CV | `Sales 4` | `Lunas` | 3.280.500,00 | 0,00 | 0,00 | **3.280.500,00** |
| `INV/07/2026/00155` | 2026-07-10 | Tunsiang | `Sales 4` | `Lunas` | 3.028.125,00 | 0,00 | 0,00 | **3.028.125,00** |
| `INV/02/2026/00031` | 2026-02-03 | Toko Alisa Stationery | `Sales 1` | `Lunas` | 3.000.000,00 | 0,00 | 0,00 | **3.000.000,00** |
| `INV/02/2026/00186` | 2026-02-12 | Wijaya TK. | `Sales 4` | `Lunas` | 2.970.000,00 | 0,00 | 0,00 | **2.970.000,00** |
| `INV/01/2026/00019` | 2026-01-06 | Ridwan Irfandi | `Sales 2` | `Lunas` | 6.689.709,83 | 3.782.619,83 | 0,00 | **2.907.090,00** |
| `INV/10/2026/00343` | 2026-10-27 | PT Cinter Belosa Jaya | `Heroson Widjaja` | `Belum Lunas` | 21.626.195,25 | 0,00 | 18.817.895,25 | **2.808.300,00** |
| `INV/04/2026/00317` | 2026-04-23 | Triple B | `Sales 1` | `Lunas` | 2.721.600,00 | 0,00 | 0,00 | **2.721.600,00** |
| `INV/05/2026/00034` | 2026-05-05 | Tunsiang | `Sales 4` | `Lunas` | 2.418.900,00 | 0,00 | 0,00 | **2.418.900,00** |

#### B. Pengurang Header Faktur (`SubTotal + Biaya − Total`) = **Rp 1.147.581.300,00** (2.004 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 10 faktur dengan pengurang tingkat faktur terbesar (perlu konfirmasi apakah seluruhnya diskon program resmi atau ada potongan di luar otorisasi SOP):

| No. Faktur | Tanggal | Pelanggan | Sales | SubTotal (Rp) | Total (Rp) | Pengurang (Rp) | % |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :---: |
| `INV/08/2026/00210` | 2026-08-15 | PT Berkat Karya Nusantara | `Sales 1` | 123.387.331,95 | 109.857.331,95 | 13.530.000,00 | 11,0% |
| `INV/04/2026/00167` | 2026-04-13 | CV BELANJA INDO GLOBAL | `Sales 1` | 52.740.112,50 | 43.470.112,50 | 9.270.000,00 | 17,6% |
| `INV/08/2026/00252` | 2026-08-19 | CV BELANJA INDO GLOBAL | `Sales 1` | 65.634.933,60 | 58.386.933,60 | 7.248.000,00 | 11,0% |
| `INV/09/2026/00321` | 2026-09-21 | AA | `Heroson Widjaja` | 77.133.060,00 | 70.413.060,00 | 6.720.000,00 | 8,7% |
| `INV/05/2026/00166` | 2026-05-18 | AA | `Heroson Widjaja` | 56.656.314,00 | 50.936.314,00 | 5.720.000,00 | 10,1% |
| `INV/09/2026/00343` | 2026-09-24 | KALAWATU PRIMA | `Sales 1` | 103.455.180,12 | 97.793.980,12 | 5.661.200,00 | 5,5% |
| `INV/07/2026/00031` | 2026-07-03 | Toko Buku AnenStationery | `Sales 3` | 51.207.660,00 | 45.937.660,00 | 5.270.000,00 | 10,3% |
| `INV/09/2026/00031` | 2026-09-02 | AA | `Heroson Widjaja` | 73.406.947,50 | 68.264.947,50 | 5.142.000,00 | 7,0% |
| `INV/05/2026/00168` | 2026-05-19 | SENTOSA ( Jatinegara) | `Sales 4` | 49.555.800,00 | 44.455.800,00 | 5.100.000,00 | 10,3% |
| `INV/06/2026/00268` | 2026-06-22 | Toko Buku AnenStationery | `Sales 3` | 47.903.940,00 | 42.973.940,00 | 4.930.000,00 | 10,3% |

#### C. Piutang Lewat Jatuh Tempo per 23 Des 2026 — **Rp 9.563.407.466,41** (1.140 faktur) `[PERLU KONFIRMASI]`
Top 10 pelanggan dengan piutang lewat jatuh tempo terbesar *(prioritas utama surat konfirmasi pelanggan untuk menguji apakah ada pembayaran yang sudah diterima pihak sales namun belum diinput lunas)*:

| Pelanggan | Faktur Overdue | Piutang Overdue (Rp) |
| :--- | ---: | ---: |
| CV BELANJA INDO GLOBAL | 41 | 982.567.534,90 |
| IDEP Toko | 17 | 941.805.504,37 |
| KALAWATU PRIMA | 27 | 616.817.835,90 |
| Nusantara Grosir ATK | 34 | 421.718.031,41 |
| JAYA ABADI STATIONERY | 29 | 362.092.699,13 |
| SEDERHANA DAGANG HUTAMA PT | 16 | 355.539.570,90 |
| CV MULTI PAPER STATIONERY | 17 | 322.403.812,30 |
| PT Cinter Belosa Jaya | 19 | 289.765.221,60 |
| You Stationery Shop | 22 | 286.693.186,26 |
| PT SUNLI SAMA SUKSES | 3 | 252.000.000,00 |

Contoh faktur *overdue* besar (> 80 hari):
- `INV/06/2026/00100` (JT `2026-08-07`, 138 hari) — `IDEP Toko` (`Heroson Widjaja`): **Rp 59.875.200,00**
- `INV/07/2026/00012` (JT `2026-08-30`, 115 hari) — `IDEP Toko` (`Heroson Widjaja`): **Rp 110.993.155,84**
- `INV/07/2026/00010` (JT `2026-08-30`, 115 hari) — `IDEP Toko` (`Heroson Widjaja`): **Rp 91.084.236,75**
- `INV/07/2026/00005` (JT `2026-08-30`, 115 hari) — `PT Cinter Belosa Jaya` (`Heroson Widjaja`): **Rp 79.620.999,79**
- `INV/07/2026/00041` (JT `2026-09-01`, 113 hari) — `IDEP Toko` (`Heroson Widjaja`): **Rp 77.204.498,12**
- `INV/08/2026/00304` (JT `2026-09-20`, 94 hari) — `PT SUNLI SAMA SUKSES` (`Sales 2`): **Rp 62.920.000,00** *(dari Total Rp 80.000.000,00)*
- `INV/08/2026/00375` (JT `2026-09-27`, 87 hari) — `PT SUNLI SAMA SUKSES` (`Sales 2`): **Rp 113.560.000,00**
- `INV/09/2026/00023` (JT `2026-10-01`, 83 hari) — `PT SUNLI SAMA SUKSES` (`Sales 2`): **Rp 75.520.000,00**

#### D. Anomali Formula Diskon Item (2 baris) `[INDIKASI/HIPOTESIS]`
Ditemukan 2 baris dengan string diskon bertingkat yang terpotong tanda titik di akhir (sehingga hasil aktual lebih kecil dari formula persen):
- `INV/01/2026/00062` (2026-01-08, `FFBFA503`, `2 × 1.350.000`, `Disc: 25+2.`): Ekspektasi `1.984.500,00` vs Aktual `1.723.629,38` (**selisih `-260.870,63`**)
- `INV/08/2026/00262` (2026-08-20, `FFCS804A`, `2 × 870.000`, `Disc: 25+7.`): Ekspektasi `1.213.650,00` vs Aktual `999.499,50` (**selisih `-214.150,50`**)

---

### 6. Catatan Teknis Pengolahan Data
- **Faktur multi-halaman (`ItemSum vs SubTotal`):** 272 faktur menampilkan selisih antara penjumlahan baris item vs `Header SubTotal` akibat pemisahan halaman ekspor Excel (`ACCURATE Accounting System Report`) di tengah daftar barang. Angka **`Header SubTotal`, `Header Total`, `Pembayaran`, `Piutang`, `Pengurang Header`, dan `Gap Pelunasan`** tidak terdampak karena diambil dari blok header faktur dan baris pertama tiap `Nomor #` unik.
- **Perbedaan `DPP + PPN` vs `Total Harga` per baris:** Terjadi pada baris faktur yang memiliki pengurang/diskon tingkat faktur (contoh `INV/07/2026/00491` menunjukkan selisih tepat `Rp 2.550.000,00`) karena Accurate memproratakan pengurang faktur ke nilai DPP/PPN barang.

### 7. Langkah Tindak Lanjut Tahun 2026
1. Tarik **`Rincian Penerimaan Penjualan`** dan **`Rincian Retur Penjualan`** tahun 2026 (`.xlsx`) untuk menguji:
   - Apakah 50 faktur pada **Gap Rp 92,94 juta** tertutup oleh retur/kredit memo sah atau ada selisih setor.
   - Ke mana uang masuk atas **Rp 20,57 Miliar** `Pembayaran` faktur 2026 (Bank resmi vs Kas/perantara) — lalu cocokkan dengan **Rekening Koran Bank asli**.
2. Konfirmasi tertulis kepada **10 pelanggan *overdue* terbesar** (terutama `CV BELANJA INDO GLOBAL`, `IDEP Toko`, `KALAWATU PRIMA`, `Nusantara Grosir ATK`, dan `PT SUNLI SAMA SUKSES`).
3. Minta dokumen persetujuan/kebijakan diskon untuk memverifikasi **Rp 1,15 Miliar pengurang tingkat faktur**.
4. Lanjutkan pemeriksaan tahun berikutnya (`2025` — lihat bagian di bawah ini).

---

## Tahun 2025

- **Sumber Data:** 2 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2025_1.csv` & `rincian_faktur_penjualan_ptanugerahprima_2025_2.csv`; total 23.640 baris item, *overlap* 0 baris)
- **Cut-Off Pengujian Jatuh Tempo:** 23 Desember 2026
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV Accurate sangat bersih: `ItemSum vs SubTotal > Rp 1 = 0` faktur)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab pengurang faktur, gap pelunasan, dan piutang lewat jatuh tempo)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **4.514 / 362** | Rentang: `2025-01-02` s/d `2025-12-31` |
| Nilai Bruto (`Qty × @Harga`) | 39.389.518.758,00 | — |
| Diskon Item | 11.178.929.049,84 | 28,38% dari nilai bruto |
| `Header SubTotal` | 28.210.589.708,16 | Cocok 100% dengan jumlah baris item (`0` selisih > Rp 1) |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **26.891.251.208,16** | — |
| **Selisih `SubTotal + Biaya − Total`** | **1.319.338.500,00** | Muncul di **2.120 faktur** (47,0% dari total faktur) — indikasi diskon/potongan tingkat faktur |
| `Total Pembayaran` (di modul Faktur) | 26.452.951.838,68 | — |
| `Total Piutang` | 244.895.239,55 | Neto *(terdapat saldo negatif `-Rp 1.712.700,00` pada faktur tanpa nama sales; piutang overdue bruto = `Rp 246.607.939,55`)* |
| `Total Piutang Pajak` | 0,00 | — |
| **Gap `Total − (Pembayaran + Piutang + Piutang Pajak)`** | **193.404.129,93** | Muncul di **87 faktur** (`> Rp 1`), **99,1% (`Rp 191.691.429,93`) pada status `Lunas`** — `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| `Sum Penjualan` (DPP) | 24.226.352.453,16 | — |
| `Sum PPN Barang` | 2.664.898.768,38 | `DPP + PPN = Rp 26.891.251.221,54` *(selisih pembulatan Rp 13,38 vs `Header Total`!)* |

### 2. Rekapitulasi per Status Faktur (`[TERVERIFIKASI]`)

| Status | Jumlah Faktur | Total Faktur (Rp) | Pembayaran (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: |
| `Lunas` | 4.476 | 26.521.093.728,50 | 26.329.402.298,58 | 0,00 |
| `Belum Lunas` | 38 | 370.157.479,66 | 123.549.540,10 | 244.895.239,55 |

### 3. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | Belum Lunas | SubTotal (Rp) | Pengurang Header (Rp) | % Pengurang Header | Total (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `Sales 2` | 1.099 | 1 | 6.916.951.099,57 | 310.098.500,00 | 4,48% | 6.606.852.599,57 | 1.585.600,00 |
| `Sales 1` | 1.499 | 23 | 6.858.605.723,18 | 353.567.700,00 | 5,16% | 6.505.038.023,18 | 177.375.970,99 |
| `Heroson Widjaja` | 419 | 5 | 5.551.415.917,00 | 142.299.000,00 | 2,56% | 5.409.116.917,00 | 27.448.329,56 |
| `Sales 3` | 731 | 2 | 4.422.513.690,60 | 291.768.100,00 | **6,60%** | 4.130.745.590,60 | 1.801.990,00 |
| `Sales 4` | 755 | 6 | 4.227.857.752,26 | 221.605.200,00 | 5,24% | 4.006.252.552,26 | 38.396.049,00 |
| `(Kosong)` | 11 | 1 | 233.245.525,56 | 0,00 | 0,00% | 233.245.525,56 | -1.712.700,00 |

- **Pola Konsisten dengan 2026:** `Sales 3` kembali mencatat **rasio pengurang header tertinggi** (**6,60%** di 2025 dan **5,49%** di 2026), dibanding `Heroson Widjaja` (2,56% di 2025 dan 1,67% di 2026). `[INDIKASI/HIPOTESIS]`

### 4. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Pengurang Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Miranda` | 3.851 | 22.927.021.609,63 | 1.081.425.000,00 |
| `Desyana Ayu Wulandari` | 634 | 3.653.119.765,78 | 228.763.300,00 |
| `Lastri Accounting` | 29 | 311.109.832,75 | 9.150.200,00 |

| Bulan | Faktur | SubTotal (Rp) | Pengurang Header (Rp) | Total (Rp) | Piutang (Rp) |
| :---: | ---: | ---: | ---: | ---: | ---: |
| `2025-01` | 372 | 2.525.230.288,12 | 166.649.000,00 | 2.358.581.288,12 | 0,00 |
| `2025-02` | 303 | 1.676.417.329,56 | 75.435.900,00 | 1.600.981.429,56 | 2.722.415,00 |
| `2025-03` | 212 | 1.194.272.504,55 | 55.211.600,00 | 1.139.060.904,55 | 0,00 |
| `2025-04` | 266 | 1.675.751.934,74 | 84.617.000,00 | 1.591.134.934,74 | 1.585.600,00 |
| `2025-05` | 362 | 2.187.253.234,95 | 95.061.000,00 | 2.092.192.234,95 | 0,00 |
| `2025-06` | 352 | 2.516.694.743,71 | 102.282.700,00 | 2.414.412.043,71 | 0,00 |
| `2025-07` | 616 | 3.734.051.402,88 | 177.394.200,00 | 3.556.657.202,88 | 3.686.128,00 |
| `2025-08` | 544 | 3.124.646.134,08 | 140.247.800,00 | 2.984.398.334,08 | 2.510.150,00 |
| `2025-09` | 424 | 2.582.647.746,59 | 106.202.000,00 | 2.476.445.746,59 | 23.103.735,20 |
| `2025-10` | 408 | 2.636.671.459,06 | 112.401.300,00 | 2.524.270.159,06 | 91.772.971,15 |
| `2025-11` | 347 | 2.064.620.731,96 | 99.525.700,00 | 1.965.095.031,96 | 66.278.601,48 |
| `2025-12` | 308 | 2.292.332.197,97 | 104.310.300,00 | 2.188.021.897,97 | 53.235.638,73 |

### 5. Temuan Prioritas & Daftar Sampel Uji Lanjut

#### A. Gap `Total − (Pembayaran + Piutang + Piutang Pajak)` = **Rp 193.404.129,93** (87 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 15 faktur (seluruhnya berstatus **`Lunas`** — perlu segera dicocokkan ke **Retur Penjualan / Kredit Memo / Uang Muka / Penerimaan Penjualan**):

| No. Faktur | Tanggal | Pelanggan | Sales | Status | Total (Rp) | Pembayaran (Rp) | Piutang (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `INV/03/2025/00144` | 2025-03-17 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | `Lunas` | 21.945.000,00 | 0,00 | 0,00 | **21.945.000,00** |
| `INV/09/2025/00404` | 2025-09-30 | Gallery Stationery | `Sales 4` | `Lunas` | 53.324.150,10 | 40.293.275,10 | 0,00 | **13.030.875,00** |
| `INV/03/2025/00208` | 2025-03-26 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | `Lunas` | 10.431.000,00 | 0,00 | 0,00 | **10.431.000,00** |
| `INV/05/2025/00360` | 2025-05-31 | KALAWATU PRIMA | `Sales 1` | `Lunas` | 18.681.750,00 | 9.340.875,00 | 0,00 | **9.340.875,00** |
| `INV/04/2025/00157` | 2025-04-22 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | `Lunas` | 8.894.778,75 | 0,00 | 0,00 | **8.894.778,75** |
| `INV/05/2025/00297` | 2025-05-27 | Toko Sejati Stationery | `Sales 2` | `Lunas` | 6.075.000,00 | 0,00 | 0,00 | **6.075.000,00** |
| `INV/12/2025/00168` | 2025-12-13 | JAYA ABADI STATIONERY | `Sales 2` | `Lunas` | 30.078.945,00 | 24.037.357,50 | 0,00 | **6.041.587,50** |
| `INV/08/2025/00386` | 2025-08-22 | RINI STATIONARY | `Sales 4` | `Lunas` | 5.495.853,60 | 0,00 | 0,00 | **5.495.853,60** |
| `INV/05/2025/00292` | 2025-05-27 | LESMIGO 3 | `Sales 4` | `Lunas` | 5.187.836,00 | 0,00 | 0,00 | **5.187.836,00** |
| `INV/10/2025/00367` | 2025-10-29 | JAYA ABADI STATIONERY | `Sales 2` | `Lunas` | 35.200.788,75 | 30.054.251,25 | 0,00 | **5.146.537,50** |
| `INV/10/2025/00076` | 2025-10-07 | SINAR KENCANA CV. | `Sales 3` | `Lunas` | 8.253.480,00 | 3.716.280,00 | 0,00 | **4.537.200,00** |
| `INV/05/2025/00291` | 2025-05-27 | SINAR KENCANA CV. | `Sales 3` | `Lunas` | 26.670.091,00 | 22.911.691,00 | 0,00 | **3.758.400,00** |
| `INV/02/2025/00100` | 2025-02-11 | Toko Kartika | `Sales 1` | `Lunas` | 5.793.100,00 | 2.099.500,00 | 0,00 | **3.693.600,00** |
| `INV/03/2025/00169` | 2025-03-19 | SAMA SAMA SUNLI | `Sales 2` | `Lunas` | 7.020.000,00 | 3.465.000,00 | 0,00 | **3.555.000,00** |
| `INV/04/2025/00247` | 2025-04-30 | SINAR KENCANA CV. | `Sales 3` | `Lunas` | 8.430.228,00 | 5.120.352,00 | 0,00 | **3.309.876,00** |

> *Sorotan pola:* **`SEDERHANA DAGANG HUTAMA PT` (`Sales 3`)** muncul 3 kali di Top 5 (`INV/03/2025/00144`, `INV/03/2025/00208`, `INV/04/2025/00157`) dengan total **`Rp 41.270.778,75`** berstatus `Lunas` namun `Pembayaran = 0`. Pelanggan ini wajib diprioritaskan pada uji silang retur & konfirmasi pelanggan.

#### B. Pengurang Header Faktur (`SubTotal + Biaya − Total`) = **Rp 1.319.338.500,00** (2.120 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 10 faktur dengan pengurang tingkat faktur terbesar:

| No. Faktur | Tanggal | Pelanggan | Sales | SubTotal (Rp) | Total (Rp) | Pengurang (Rp) | % |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :---: |
| `INV/09/2025/00038` | 2025-09-03 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | 77.598.517,50 | 69.201.317,50 | 8.397.200,00 | 10,8% |
| `INV/08/2025/00358` | 2025-08-21 | IDEP Toko | `Heroson Widjaja` | 53.719.782,19 | 47.089.782,19 | 6.630.000,00 | 12,3% |
| `INV/06/2025/00196` | 2025-06-19 | AA | `Heroson Widjaja` | 49.005.000,00 | 43.285.000,00 | 5.720.000,00 | 11,7% |
| `INV/12/2025/00021` | 2025-12-02 | AA | `Heroson Widjaja` | 78.286.601,25 | 72.696.601,25 | 5.590.000,00 | 7,1% |
| `INV/05/2025/00193` | 2025-05-21 | Hon Fui | `Sales 3` | 68.913.957,60 | 63.392.957,60 | 5.521.000,00 | 8,0% |
| `INV/11/2025/00240` | 2025-11-20 | Toko Kartika | `Sales 1` | 29.548.800,00 | 24.993.800,00 | 4.555.000,00 | 15,4% |
| `INV/01/2025/00034` | 2025-01-06 | TIMUR SEJAHTERA | `Sales 1` | 27.562.500,00 | 23.012.500,00 | 4.550.000,00 | 16,5% |
| `INV/09/2025/00180` | 2025-09-12 | Hon Fui | `Sales 3` | 43.435.265,40 | 38.939.265,40 | 4.496.000,00 | 10,4% |
| `INV/01/2025/00305` | 2025-01-23 | Hon Fui | `Sales 3` | 49.099.230,00 | 44.655.030,00 | 4.444.200,00 | 9,1% |
| `INV/08/2025/00330` | 2025-08-19 | CV KAKA | `Heroson Widjaja` | 36.731.475,00 | 32.311.475,00 | 4.420.000,00 | 12,0% |

#### C. Piutang Lewat Jatuh Tempo per 23 Des 2026 — **Rp 246.607.939,55** (37 faktur) `[PERLU KONFIRMASI]`
Top 10 pelanggan *overdue* 2025 *(sudah menunggak **311–432 hari** — sangat prioritas untuk dikonfirmasi apakah benar belum dibayar atau sudah dibayar lewat sales)*:

| Pelanggan | Faktur Overdue | Piutang Overdue (Rp) |
| :--- | ---: | ---: |
| **KALAWATU PRIMA** | **21** | **175.932.365,99** *(71,3%)* |
| Toko Buku Ani Jaya | 4 | 32.652.224,00 |
| GALERI PENA | 1 | 12.881.331,60 |
| Bangkit Mandiri Wibawa | 3 | 7.548.628,00 |
| PT Mulia Makmur Lestari | 1 | 7.018.369,96 |
| Sahabat Stationery | 1 | 3.581.400,00 |
| PT Dutha Citras Servindo | 1 | 2.162.425,00 |
| Toko 21 | 1 | 1.585.600,00 |
| Toko Alisa Stationery | 1 | 1.278.600,00 |
| RIMA STATIONERI | 1 | 1.242.000,00 |

> *Lintas tahun:* **`KALAWATU PRIMA` (`Sales 1`)** memiliki piutang *overdue* **Rp 175,93 jt (2025)** + **Rp 616,82 jt (2026)** = **Rp 792.750.201,89 (48 faktur)**.

#### D. Anomali Formula Diskon Item & Diskon Efektif Tinggi `[INDIKASI/HIPOTESIS]`
- **Formula diskon terpotong titik (1 baris):** `INV/12/2025/00285` (2025-12-24, `FFBFA509`, `2 × 1.350.000`, `Disc: 25+2.`): Ekspektasi `1.984.500,00` vs Aktual `1.723.629,38` (**selisih `-260.870,63`** — pola identik dengan `INV/01/2026/00062` di tahun 2026).
- **Diskon efektif > 50% (1 faktur):** `INV/11/2025/00271` (2025-11-24, `Nusantara Grosir ATK`, `Sales 2`): Gross `3.537.600,00` → Total `1.368.678,00` (**61,3%**).

### 6. Catatan Teknis Pengolahan Data 2025
- Kedua file CSV sangat bersih: **`ItemSum vs SubTotal > Rp 1 = 0`**, **0 *overlap*** antar file, dan **`DPP + PPN` cocok dengan `Header Total`** (selisih pembulatan total hanya Rp 13,38 dari Rp 26,89 Miliar).
- Terlihat satu faktur berlabel tenaga penjual `(Kosong)` yang menyumbang **saldo piutang negatif `-Rp 1.712.700,00`** sehingga saldo piutang neto (`Rp 244,90 jt`) lebih kecil daripada total piutang overdue bruto (`Rp 246,61 jt`).

---

## Tahun 2024

- **Sumber Data:** 2 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2024_1.csv` & `rincian_faktur_penjualan_ptanugerahprima_2024_2.csv`; total 23.766 baris item, *overlap* 0 baris)
- **Cut-Off Pengujian Jatuh Tempo:** 23 Desember 2026
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV Accurate sangat bersih: `ItemSum vs SubTotal > Rp 1 = 0` faktur)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab pengurang faktur, gap pelunasan, dan faktur tanpa nama tenaga penjual)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **5.753 / 384** | Rentang: `2024-01-02` s/d `2024-12-31` |
| Nilai Bruto (`Qty × @Harga`) | 48.043.042.526,00 | — |
| Diskon Item | 10.305.513.364,84 | 21,45% dari nilai bruto |
| `Header SubTotal` | 37.737.529.161,16 | Cocok 100% dengan jumlah baris item (`0` selisih > Rp 1) |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **36.475.921.461,16** | — |
| **Selisih `SubTotal + Biaya − Total`** | **1.261.607.700,00** | Muncul di **1.697 faktur** (29,5% dari total faktur) — indikasi diskon/potongan tingkat faktur |
| `Total Pembayaran` (di modul Faktur) | 36.244.517.113,90 | — |
| `Total Piutang` | 2.488.900,00 | Seluruhnya overdue (2 faktur) |
| `Total Piutang Pajak` | 0,00 | — |
| **Gap `Total − (Pembayaran + Piutang + Piutang Pajak)`** | **228.915.447,26** | Muncul di **107 faktur** (`> Rp 1`), **100% berstatus `Lunas`** — `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| `Sum Penjualan` (DPP) | 32.861.482.673,16 | — |
| `Sum PPN Barang` | 3.614.441.506,96 | `DPP + PPN = Rp 36.475.924.180,12` *(selisih pembulatan Rp 2.718,96 vs `Header Total`)* |

### 2. Rekapitulasi per Status Faktur (`[TERVERIFIKASI]`)

| Status | Jumlah Faktur | Total Faktur (Rp) | Pembayaran (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: |
| `Lunas` | 5.751 | 36.469.418.061,16 | 36.240.502.613,90 | 0,00 |
| `Belum Lunas` | 2 | 6.503.400,00 | 4.014.500,00 | 2.488.900,00 |

### 3. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | Belum Lunas | SubTotal (Rp) | Pengurang Header (Rp) | % Pengurang Header | Total (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `(Kosong)` | 105 | 0 | **12.440.891.550,00** | 0,00 | 0,00% | 12.440.891.550,00 | 0,00 |
| `Heroson Widjaja` | 562 | 1 | 6.025.920.555,23 | 186.988.000,00 | 3,10% | 5.838.932.555,23 | 259.000,00 |
| `Sales 2` | 1.527 | 0 | 6.013.100.725,02 | 280.079.600,00 | 4,66% | 5.733.021.125,02 | 0,00 |
| `Sales 1` | 1.651 | 0 | 5.770.164.278,46 | 318.555.400,00 | 5,52% | 5.451.608.878,46 | 0,00 |
| `Sales 3` | 1.040 | 1 | 4.452.473.076,33 | 264.518.300,00 | **5,94%** | 4.187.954.776,33 | 2.229.900,00 |
| `Sales 4` | 868 | 0 | 3.034.978.976,13 | 211.466.400,00 | **6,97%** | 2.823.512.576,13 | 0,00 |

- **Temuan Korelasi Laba/Rugi 2024 vs 2025:** Sebanyak **105 faktur** tanpa nama tenaga penjual (`(Kosong)`) bernilai **Rp 12,44 Miliar** (34,1% omzet 2024) dengan diskon header 0%. Angka ini sejalan dengan saldo akun `Penjualan` (non-KIP) pada L/R 2024 sebesar **Rp 11,19 Miliar** yang kemudian turun menjadi **Rp 0** pada L/R 2025 *(Sumber: [01_Penelaahan_Laba_Rugi_2020-2026.md](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md#L25))*. `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

### 4. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Pengurang Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Desyana Ayu Wulandari` | 5.701 | 36.189.343.467,18 | 1.236.305.900,00 |
| `Lastri Accounting` | 49 | 258.536.243,98 | 22.571.800,00 |
| `Admin` | 3 | 28.041.750,00 | 2.730.000,00 |

| Bulan | Faktur | SubTotal (Rp) | Pengurang Header (Rp) | Total (Rp) | Piutang (Rp) |
| :---: | ---: | ---: | ---: | ---: | ---: |
| `2024-01` | 429 | 3.313.639.759,95 | 23.738.000,00 | 3.289.901.759,95 | 2.229.900,00 |
| `2024-02` | 402 | 3.414.004.643,91 | 28.570.000,00 | 3.385.434.643,91 | 0,00 |
| `2024-03` | 337 | 3.846.860.642,33 | 27.145.000,00 | 3.819.715.642,33 | 0,00 |
| `2024-04` | 246 | 1.907.852.714,83 | 56.399.200,00 | 1.851.453.514,83 | 0,00 |
| `2024-05` | 496 | 3.394.490.891,51 | 113.643.800,00 | 3.280.847.091,51 | 0,00 |
| `2024-06` | 505 | 3.253.597.996,53 | 128.286.600,00 | 3.125.311.396,53 | 0,00 |
| `2024-07` | 882 | 4.433.027.319,11 | 219.394.200,00 | 4.213.633.119,11 | 0,00 |
| `2024-08` | 675 | 3.215.304.005,66 | 127.607.500,00 | 3.087.696.505,66 | 0,00 |
| `2024-09` | 539 | 3.409.464.430,36 | 174.700.800,00 | 3.234.763.630,36 | 0,00 |
| `2024-10` | 528 | 3.590.688.769,43 | 146.115.200,00 | 3.444.573.569,43 | 259.000,00 |
| `2024-11` | 399 | 2.104.239.511,06 | 113.719.600,00 | 1.990.519.911,06 | 0,00 |
| `2024-12` | 315 | 1.854.358.476,49 | 102.287.800,00 | 1.752.070.676,49 | 0,00 |

### 5. Temuan Prioritas & Daftar Sampel Uji Lanjut

#### A. Gap `Total − (Pembayaran + Piutang + Piutang Pajak)` = **Rp 228.915.447,26** (107 faktur — 100% `Lunas`) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 15 faktur dengan selisih terbesar:

| No. Faktur | Tanggal | Pelanggan | Sales | Status | Total (Rp) | Pembayaran (Rp) | Piutang (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `INV/03/2024/00327` | 2024-03-26 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | `Lunas` | 20.353.275,00 | 0,00 | 0,00 | **20.353.275,00** |
| `INV/05/2024/00494` | 2024-05-20 | PT Cinter Belosa Jaya | `Heroson Widjaja` | `Lunas` | 11.655.000,00 | 0,00 | 0,00 | **11.655.000,00** |
| `INV/08/2024/00071` | 2024-08-02 | Sinar Mas Stationery | `Sales 4` | `Lunas` | 10.023.750,00 | 0,00 | 0,00 | **10.023.750,00** |
| `INV/03/2024/00328` | 2024-03-28 | Mitra Agung | `Sales 1` | `Lunas` | 9.282.735,00 | 0,00 | 0,00 | **9.282.735,00** |
| `INV/03/2024/00111` | 2024-03-08 | Wijaya Stationery | `Sales 4` | `Lunas` | 7.336.980,00 | 0,00 | 0,00 | **7.336.980,00** |
| `INV/08/2024/00512` | 2024-08-23 | Florence,Tk | `Sales 3` | `Lunas` | 6.549.300,00 | 0,00 | 0,00 | **6.549.300,00** |
| `INV/08/2024/00513` | 2024-08-23 | Makmur Stationary (Bogor) | `Sales 3` | `Lunas` | 6.309.900,00 | 525.825,00 | 0,00 | **5.784.075,00** |
| `INV/09/2024/00186` | 2024-09-11 | Nusantara Grosir ATK | `Sales 2` | `Lunas` | 34.220.933,25 | 28.555.489,50 | 0,00 | **5.665.443,75** |
| `INV/08/2024/00522` | 2024-08-23 | JAYA ABADI STATIONERY | `Sales 2` | `Lunas` | 5.001.750,00 | 0,00 | 0,00 | **5.001.750,00** |
| `INV/10/2024/00185` | 2024-10-10 | Toko Hen Hen | `Sales 1` | `Lunas` | 4.885.650,00 | 0,00 | 0,00 | **4.885.650,00** |
| `INV/08/2024/00089` | 2024-08-05 | Ridwan Irfandi | `Sales 2` | `Lunas` | 16.094.100,00 | 11.598.600,00 | 0,00 | **4.495.500,00** |
| `INV/12/2024/00191` | 2024-12-17 | Sumber Jaya Stationery | `Sales 4` | `Lunas` | 4.266.000,00 | 0,00 | 0,00 | **4.266.000,00** |
| `INV/09/2024/00079` | 2024-09-04 | Jaya Toko | `Sales 1` | `Lunas` | 4.187.700,00 | 0,00 | 0,00 | **4.187.700,00** |
| `INV/08/2024/00664` | 2024-08-31 | ISTANA ATK | `Sales 1` | `Lunas` | 4.117.500,00 | 0,00 | 0,00 | **4.117.500,00** |
| `INV/07/2024/00322` | 2024-07-12 | IDEP Toko | `Heroson Widjaja` | `Lunas` | 4.882.500,00 | 832.500,00 | 0,00 | **4.050.000,00** |

> *Pola berulang lintas tahun:* **`SEDERHANA DAGANG HUTAMA PT` (`Sales 3`)** kembali menjadi **Gap #1** (setelah juga menempati #1 di 2025). Gabungan Gap 2024 + 2025 + 2026 kini mencapai **Rp 515.255.937,38 (244 faktur)**.

#### B. Pengurang Header Faktur (`SubTotal + Biaya − Total`) = **Rp 1.261.607.700,00** (1.697 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 10 faktur dengan pengurang tingkat faktur terbesar:

| No. Faktur | Tanggal | Pelanggan | Sales | SubTotal (Rp) | Total (Rp) | Pengurang (Rp) | % |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :---: |
| `INV/09/2024/00015` | 2024-09-02 | AA | `Heroson Widjaja` | 76.848.750,00 | 66.153.750,00 | 10.695.000,00 | 13,9% |
| `INV/11/2024/00037` | 2024-11-04 | CV HARUM SARI PRIMA | `Sales 1` | 60.417.000,00 | 52.257.000,00 | 8.160.000,00 | 13,5% |
| `INV/06/2024/00259` | 2024-06-18 | AA | `Heroson Widjaja` | 55.588.050,00 | 48.201.850,00 | 7.386.200,00 | 13,3% |
| `INV/09/2024/00465` | 2024-09-26 | AA | `Heroson Widjaja` | 51.232.500,00 | 44.102.500,00 | 7.130.000,00 | 13,9% |
| `INV/10/2024/00217` | 2024-10-12 | CV BELANJA INDO GLOBAL | `Sales 1` | 30.375.000,00 | 23.375.000,00 | 7.000.000,00 | **23,0%** |
| `INV/09/2024/00035` | 2024-09-03 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | 43.865.775,00 | 37.475.775,00 | 6.390.000,00 | 14,6% |
| `INV/11/2024/00036` | 2024-11-04 | CV HARUM SARI PRIMA | `Sales 1` | 48.657.600,00 | 42.571.200,00 | 6.086.400,00 | 12,5% |
| `INV/06/2024/00368` | 2024-06-24 | Hon Fui | `Sales 3` | 37.599.480,00 | 32.051.880,00 | 5.547.600,00 | 14,8% |
| `INV/06/2024/00011` | 2024-06-03 | IDEP Toko | `Heroson Widjaja` | 54.945.000,00 | 49.665.000,00 | 5.280.000,00 | 9,6% |
| `INV/11/2024/00334` | 2024-11-25 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | 34.023.015,00 | 28.816.215,00 | 5.206.800,00 | 15,3% |

#### C. Piutang Lewat Jatuh Tempo per 23 Des 2026 — **Rp 2.488.900,00** (2 faktur) `[PERLU KONFIRMASI]`
- `INV/01/2024/00409` (JT `2024-03-01`, 1.027 hari) — `WIDYA GRAHA PD.` (`Sales 3`): **Rp 2.229.900,00** *(dari Total Rp 5.229.900,00)*
- `INV/10/2024/00282` (JT `2024-12-15`, 738 hari) — `YENI ROSWITA` (`Heroson Widjaja`): **Rp 259.000,00** *(dari Total Rp 1.273.500,00)*

#### D. Anomali Formula Diskon Item & Diskon Efektif Tinggi `[INDIKASI/HIPOTESIS]`
- **5 baris tanpa string `Diskon %`, namun `Total Harga < Qty × @Harga`:**
  - `INV/07/2024/00390` (`FIBF5004`): `1 × 1.830.000` → `1.390.800,00` (selisih `-439.200,00`)
  - `INV/04/2024/00068` (`FFDA4012`): `1 × 1.173.000` → `793.974,38` (selisih `-379.025,63`)
  - `INV/02/2024/00083` (`FICH4052`): `1 × 284.400` → `213.300,00` (selisih `-71.100,00`)
  - `INV/05/2024/00113` (`FINBS012`): `12 × 11.800` → `97.704,00` (selisih `-43.896,00`)
  - `INV/06/2024/00227` (`FIEFM002`): `4 × 14.000` → `42.000,00` (selisih `-14.000,00`)
- **2 faktur dengan diskon efektif > 50%:**
  - `INV/09/2024/00162` (2024-09-09, `Ani Jaya ( cibitung )`, `Sales 4`): Gross `1.830.000,00` → Total `532.500,00` (**70,9%**)
  - `INV/09/2024/00379` (2024-09-23, `HIDUP BARU Stationery`, `Sales 4`): Gross `6.990.000,00` → Total `3.261.720,00` (**53,3%**)

### 6. Catatan Teknis Pengolahan Data 2024
- Kedua file CSV sangat bersih: **`ItemSum vs SubTotal > Rp 1 = 0`**, **0 *overlap*** antar file, dan **`DPP + PPN` cocok dengan `Header Total`** (selisih pembulatan total Rp 2.718,96 dari Rp 36,48 Miliar).

---

## Tahun 2023 *(Januari–Oktober)*

- **Sumber Data:** 2 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2023_1.csv` & `rincian_faktur_penjualan_ptanugerahprima_2023_2.csv`; total 18.049 baris item unik setelah melewati **8.580 baris *overlap*** antar file)
- **Peringatan Cakupan Data:** `[PERLU KONFIRMASI]` Data hanya mencakup **`2023-01-02` s/d `2023-10-31`** — transaksi **November dan Desember 2023 belum tersedia** di file ekspor.
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV bersih: `ItemSum vs SubTotal > Rp 1 = 0` faktur)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab pengurang faktur, gap pelunasan, dan anomali harga item)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **3.822 / 362** | Rentang: `2023-01-02` s/d `2023-10-31` *(Nov–Des belum ada)* |
| Nilai Bruto (`Qty × @Harga`) | 37.771.948.641,00 | — |
| Diskon Item | 8.201.889.293,28 | 21,71% dari nilai bruto |
| `Header SubTotal` | 29.570.059.347,72 | Cocok 100% dengan jumlah baris item (`0` selisih > Rp 1) |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **29.140.912.347,62** | — |
| **Selisih `SubTotal + Biaya − Total`** | **429.147.000,10** | Muncul di **455 faktur** *(baru dimulai sejak **April 2023**; Jan–Mar Rp 0)* |
| `Total Pembayaran` (di modul Faktur) | 28.388.283.679,06 | — |
| `Total Piutang` | 0,00 | Seluruh 3.822 faktur berstatus **`Lunas`** |
| **Gap `Total − (Pembayaran + Piutang)`** | **752.628.668,56** | **92 faktur (`100% Lunas`)** — *Rp 470,75 jt di antaranya terindikasi retur penuh Feb 2023 (lihat 5.A); sisa **Rp 281,88 jt** masih perlu ditelusuri* |
| `Sum Penjualan` (DPP) | 26.253.142.001,62 | — |
| `Sum PPN Barang` | 2.887.772.156,12 | `DPP + PPN = Rp 29.140.914.157,74` *(selisih pembulatan Rp 1.810,12)* |

### 2. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | SubTotal (Rp) | Pengurang Header (Rp) | % Pengurang Header | Total (Rp) |
| :--- | ---: | ---: | ---: | :---: | ---: |
| `(Kosong)` | 56 | 9.906.770.407,75 | 0,00 | 0,00% | 9.906.770.407,75 |
| `Sales 2` | 1.077 | 4.829.054.953,90 | 110.490.000,00 | 2,29% | 4.718.564.953,90 |
| `Sales 1` | 1.030 | 4.373.738.577,32 | 145.109.000,00 | **3,32%** | 4.228.629.577,32 |
| `Sales 3` | 785 | 3.901.255.911,46 | 27.293.000,10 | 0,70% | 3.873.962.911,36 |
| `Heroson Widjaja` | 252 | 3.918.943.209,96 | 91.535.000,00 | 2,34% | 3.827.408.209,96 |
| `Sales 4` | 622 | 2.640.296.287,34 | 54.720.000,00 | 2,07% | 2.585.576.287,34 |

### 3. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Pengurang Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Desyana Ayu Wulandari` | 3.808 | 29.095.076.723,62 | 427.702.000,10 |
| `Lastri Accounting` | 14 | 45.835.624,00 | 1.445.000,00 |

| Bulan | Faktur | SubTotal (Rp) | Pengurang Header (Rp) | Total (Rp) |
| :---: | ---: | ---: | ---: | ---: |
| `2023-01` | 425 | 2.796.196.176,68 | 0,00 | 2.796.196.176,68 |
| `2023-02` | 338 | 2.731.464.939,30 | 0,00 | 2.731.464.939,30 |
| `2023-03` | 293 | 3.039.953.275,58 | 0,00 | 3.039.953.275,58 |
| `2023-04` | 91 | 1.726.464.086,63 | **27.477.000,00** | 1.698.987.086,63 |
| `2023-05` | 394 | 3.473.427.145,75 | 75.223.000,00 | 3.398.204.145,75 |
| `2023-06` | 372 | 3.867.593.579,68 | 81.367.000,00 | 3.786.226.579,68 |
| `2023-07` | 488 | 2.711.295.293,63 | 76.408.000,00 | 2.634.887.293,63 |
| `2023-08` | 491 | 2.278.595.655,88 | 70.390.000,00 | 2.208.205.655,88 |
| `2023-09` | 461 | 3.230.743.024,39 | 53.593.000,10 | 3.177.150.024,29 |
| `2023-10` | 469 | 3.714.326.170,22 | 44.689.000,00 | 3.669.637.170,22 |

> **Temuan Tren:** Praktik **pengurang tingkat faktur (`SubTotal − Total`) baru muncul mulai April 2023** (Jan–Mar 2023 bernilai Rp 0).

### 4. Temuan Prioritas & Korelasi Laba/Rugi

#### A. Gap `Total − (Pembayaran + Piutang)` = **Rp 752.628.668,56** (92 faktur — 100% `Lunas`) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Korelasi Kuat dengan L/R Februari 2023 (`Retur Penjualan Umum Rp -424.099.100`):**
  - Dua faktur `PT KHARISMA INTERPLAST PRA` (`(Kosong)`) tanggal **02 Feb 2023** tercatat `Lunas` dengan `Pembayaran = 0`:
    - `INV/02/2023/00065`: **Rp 375.000.000,00**
    - `INV/02/2023/00066`: **Rp 95.750.000,00**
  - Total bruto kedua faktur = **Rp 470.750.000,00**, yang nilai DPP-nya (`÷ 1,11`) = **Rp 424.099.099,10** — cocok dengan anomali **`Retur Penjualan (Umum)` Feb 2023 (`Rp -424.099.100`)** pada `KKP-TAHAP1-01`. `[INDIKASI/HIPOTESIS]` *(Tetap perlu bukti fisik retur & konfirmasi alasan retur 100%.)*
- **Sisa Gap di luar 2 faktur KIP tersebut = Rp 281.878.668,56 (90 faktur `Lunas`)**:

| No. Faktur | Tanggal | Pelanggan | Sales | Total (Rp) | Pembayaran (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: |
| `INV/06/2023/00201` | 2023-06-17 | **Megah Jaya Global** | `Sales 1` | 48.250.000,00 | 0,00 | **48.250.000,00** |
| `INV/01/2023/00024` | 2023-01-03 | PD Embun Pagi | `Sales 1` | 29.291.625,00 | 1.235.250,00 | **28.056.375,00** |
| `INV/01/2023/00112` | 2023-01-10 | PD Embun Pagi | `Sales 1` | 25.479.562,50 | 13.299.187,50 | **12.180.375,00** |
| `INV/08/2023/00095` | 2023-08-07 | **Megah Jaya Global** | `Sales 1` | 13.255.920,00 | 1.575.936,00 | **11.679.984,00** |
| `INV/09/2023/00257` | 2023-09-19 | **Megah Jaya Global** | `Sales 1` | 10.853.370,00 | 0,00 | **10.853.370,00** |
| `INV/07/2023/00425` | 2023-07-27 | Toko Sejati Stationery | `Sales 2` | 12.203.654,40 | 3.536.006,40 | **8.667.648,00** |
| `INV/10/2023/00455` | 2023-10-31 | Hon Fui | `Sales 3` | 12.624.930,00 | 5.226.187,50 | **7.398.742,50** |
| `INV/05/2023/00133` | 2023-05-12 | Mitra Jaya Stationery | `Sales 1` | 7.361.550,00 | 0,00 | **7.361.550,00** |
| `INV/09/2023/00324` | 2023-09-21 | SEDERHANA DAGANG HUTAMA PT | `Sales 3` | 21.808.741,50 | 14.485.666,50 | **7.323.075,00** |
| `INV/07/2023/00081` | 2023-07-06 | **Megah Jaya Global** | `Sales 1` | 11.636.550,00 | 5.053.050,00 | **6.583.500,00** |
| `INV/01/2023/00130` | 2023-01-11 | Kharisma Jaya | `Sales 1` | 6.572.812,50 | 0,00 | **6.572.812,50** |

> *Sorotan:* **`Megah Jaya Global` (`Sales 1`)** muncul 4 kali di Top 10 (**total Gap Rp 77.366.854,00**), dan `INV/06/2023/00201` juga mendapat pengurang header besar (**Rp 12,50 jt / 20,6%**).

#### B. Pengurang Header Faktur (`SubTotal + Biaya − Total`) = **Rp 429.147.000,10** (455 faktur) `[INDIKASI/HIPOTESIS]`
Top 5 faktur:
- `INV/04/2023/00051` (`AA`, `Heroson Widjaja`): `Sub 111.375.000` → `Tot 92.875.000` (pengurang **Rp 18.500.000 / 16,6%**)
- `INV/05/2023/00384` (`AA`, `Heroson Widjaja`): `Sub 95.073.750` → `Tot 81.608.750` (pengurang **Rp 13.465.000 / 14,2%**)
- `INV/06/2023/00201` (`Megah Jaya Global`, `Sales 1`): `Sub 60.750.000` → `Tot 48.250.000` (pengurang **Rp 12.500.000 / 20,6%**)
- `INV/08/2023/00458` (`AA`, `Heroson Widjaja`): `Sub 59.028.750` → `Tot 49.223.750` (pengurang **Rp 9.805.000 / 16,6%**)
- `INV/07/2023/00232` (`AA`, `Heroson Widjaja`): `Sub 62.100.000` → `Tot 56.100.000` (pengurang **Rp 6.000.000 / 9,7%**)

#### C. Anomali Formula Diskon Item (3 baris) `[INDIKASI/HIPOTESIS]`
- `INV/10/2023/00341` (2023-10-23, **`KOAB00A2`**, `13 × 2.181.150`, `Disc` kosong): Ekspektasi `28.354.950,00` vs Aktual `17.895.517,82` (**selisih `-Rp 10.459.432,18`**)
- `INV/01/2023/00325` (`FFBF502F`, `Disc: 25+5+10+1`): selisih `-Rp 85.703,06`
- `INV/06/2023/00155` (`FFBF511F`, `Disc: 25+5+10+1`): selisih `-Rp 85.703,06`

---

## Tahun 2022 *(Januari–Oktober)*

- **Sumber Data:** 2 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2022_1.csv` & `rincian_faktur_penjualan_ptanugerahprima_2022_2.csv`; total 19.729 baris item unik setelah melewati **9.702 baris *overlap*** antar file)
- **Peringatan Cakupan Data:** `[PERLU KONFIRMASI]` Data hanya mencakup **`2022-01-03` s/d `2022-10-31`** — transaksi **November dan Desember 2022 belum tersedia** di file ekspor.
- **Cut-Off Pengujian Jatuh Tempo:** 23 Desember 2026
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV bersih: `ItemSum vs SubTotal > Rp 1 = 0` faktur)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab gap pelunasan, selisih PPN header, dan korelasi retur penjualan)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **4.554 / 399** | Rentang: `2022-01-03` s/d `2022-10-31` *(Nov–Des belum ada)* |
| Nilai Bruto (`Qty × @Harga`) | 38.861.491.033,83 | — |
| Diskon Item | 7.640.803.210,76 | 19,66% dari nilai bruto |
| `Header SubTotal` | 31.220.687.823,07 | Cocok 100% dengan jumlah baris item (`0` selisih > Rp 1) |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **31.221.054.123,07** | — |
| **Selisih `SubTotal + Biaya − Total`** | **-366.300,00** | Muncul di **1 faktur** *(negatif: `Header Total` 11% lebih tinggi dari `SubTotal`; tidak ada pengurang/diskon header di 2022)* |
| `Total Pembayaran` (di modul Faktur) | 30.569.429.264,82 | — |
| `Total Piutang` | 0,00 | Seluruh **4.554 faktur** berstatus **`Lunas`** |
| `Total Piutang Pajak` | 0,00 | — |
| **Gap `Total − (Pembayaran + Piutang + Piutang Pajak)`** | **651.624.858,26** | **153 faktur (`100% Lunas`)** — *Rp 244,20 jt di antaranya terindikasi retur penuh Mei 2022 (lihat 5.A); sisa **Rp 407,42 jt** masih perlu ditelusuri* |
| `Sum Penjualan` (DPP) | 28.219.570.358,07 | — |
| `Sum PPN Barang` | 3.001.485.777,42 | `DPP + PPN = Rp 31.221.056.135,49` *(selisih pembulatan Rp 2.012,42 vs `Header Total`)* |

### 2. Rekapitulasi per Status Faktur (`[TERVERIFIKASI]`)

| Status | Jumlah Faktur | Total Faktur (Rp) | Pembayaran (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: |
| `Lunas` | 4.554 | 31.221.054.123,07 | 30.569.429.264,82 | 0,00 |

### 3. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | Belum Lunas | SubTotal (Rp) | Selisih Header (Rp) | % Selisih Header | Total (Rp) | Piutang (Rp) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `(Kosong)` | 101 | 0 | 12.252.246.886,57 | -366.300,00 | 0,00% | 12.252.613.186,57 | 0,00 |
| `Sales 1` | 1.385 | 0 | 4.622.244.074,88 | 0,00 | 0,00% | 4.622.244.074,88 | 0,00 |
| `Sales 2` | 1.172 | 0 | 4.517.759.888,94 | 0,00 | 0,00% | 4.517.759.888,94 | 0,00 |
| `Sales 3` | 898 | 0 | 4.011.869.227,96 | 0,00 | 0,00% | 4.011.869.227,96 | 0,00 |
| `Sales 4` | 876 | 0 | 3.067.713.764,14 | 0,00 | 0,00% | 3.067.713.764,14 | 0,00 |
| `Heroson Widjaja` | 119 | 0 | 2.726.939.856,28 | 0,00 | 0,00% | 2.726.939.856,28 | 0,00 |
| `Sales Mksr 2` | 3 | 0 | 21.914.124,31 | 0,00 | 0,00% | 21.914.124,31 | 0,00 |

- **Temuan Pola Lintas Tahun:** Tidak terdapat pengurang/diskon header sama sekali sepanjang Jan–Okt 2022 *(selaras dengan temuan 2023 bahwa praktik pengurang header baru dimulai pada April 2023)*. Label `(Kosong)` tetap mendominasi nilai transaksi (**Rp 12,25 Miliar** atau 39,2% omzet Jan–Okt 2022). `[TERVERIFIKASI]`

### 4. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Selisih Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Desyana Ayu Wulandari` | 4.541 | 30.733.099.584,94 | -366.300,00 |
| `Accounting` | 6 | 383.115.664,38 | 0,00 |
| `Lastri Accounting` | 6 | 102.920.253,75 | 0,00 |
| `Garnadi Tandjo` | 1 | 1.918.620,00 | 0,00 |

| Bulan | Faktur | SubTotal (Rp) | Selisih Header (Rp) | Total (Rp) | Piutang (Rp) |
| :---: | ---: | ---: | ---: | ---: | ---: |
| `2022-01` | 586 | 3.902.736.143,89 | 0,00 | 3.902.736.143,89 | 0,00 |
| `2022-02` | 437 | 3.997.316.077,18 | 0,00 | 3.997.316.077,18 | 0,00 |
| `2022-03` | 443 | 3.393.289.245,50 | 0,00 | 3.393.289.245,50 | 0,00 |
| `2022-04` | 281 | 2.188.291.794,65 | -366.300,00 | 2.188.658.094,65 | 0,00 |
| `2022-05` | 322 | 2.940.611.881,06 | 0,00 | 2.940.611.881,06 | 0,00 |
| `2022-06` | 415 | 1.782.583.532,36 | 0,00 | 1.782.583.532,36 | 0,00 |
| `2022-07` | 520 | 3.169.807.248,22 | 0,00 | 3.169.807.248,22 | 0,00 |
| `2022-08` | 539 | 3.599.604.221,71 | 0,00 | 3.599.604.221,71 | 0,00 |
| `2022-09` | 521 | 3.168.914.212,51 | 0,00 | 3.168.914.212,51 | 0,00 |
| `2022-10` | 490 | 3.077.533.466,00 | 0,00 | 3.077.533.466,00 | 0,00 |

### 5. Temuan Prioritas & Korelasi Laba/Rugi

#### A. Gap `Total − (Pembayaran + Piutang)` = **Rp 651.624.858,26** (153 faktur — 100% `Lunas`) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Korelasi Kuat dengan L/R Mei 2022 (`Retur Penjualan non-KIP Rp -220.000.000`):**
  - Faktur **`INV/05/2022/00240`** tanggal **23 Mei 2022** kepada `PT KHARISMA INTERPLAST PRA` (`(Kosong)`) tercatat `Lunas` dengan `Pembayaran = 0` dan `Total = Rp 244.200.000,00`.
  - Nilai DPP faktur tersebut (`Rp 244.200.000,00 ÷ 1,11`) = **Rp 220.000.000,00** — cocok persis dengan anomali **`Retur Penjualan` (non-KIP) Mei 2022 (`Rp -220.000.000`)** pada `KKP-TAHAP1-01` *(Sumber: [01_Penelaahan_Laba_Rugi_2020-2026.md](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md#L56))*. `[INDIKASI/HIPOTESIS]` *(Tetap perlu bukti fisik retur & konfirmasi alasan retur 100%.)*
- **Sisa Gap di luar `INV/05/2022/00240` = Rp 407.424.858,26 (152 faktur `Lunas`)** *(termasuk `INV-Mksr/01/2022/00005` sebesar Rp 130,21 jt pada `CV.SURYA JAYA ABADI`)*:

| No. Faktur | Tanggal | Pelanggan | Sales | Status | Total (Rp) | Pembayaran (Rp) | Piutang (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `INV/05/2022/00240` | 2022-05-23 | **PT KHARISMA INTERPLAST PRA** | `(Kosong)` | `Lunas` | 244.200.000,00 | 0,00 | 0,00 | **244.200.000,00** |
| `INV-Mksr/01/2022/00005` | 2022-01-21 | **CV.SURYA JAYA ABADI** | `(Kosong)` | `Lunas` | 349.885.174,54 | 219.671.157,04 | 0,00 | **130.214.017,50** |
| `INV/01/2022/00317` | 2022-01-17 | Multi Karya Utama | `Sales 2` | `Lunas` | 21.007.125,00 | 0,00 | 0,00 | **21.007.125,00** |
| `INV/02/2022/00194` | 2022-02-15 | Toko Maju Bersama | `Sales 4` | `Lunas` | 18.124.650,00 | 0,00 | 0,00 | **18.124.650,00** |
| `INV/03/2022/00439` | 2022-03-31 | PT Mulia Makmur Lestari | `Heroson Widjaja` | `Lunas` | 9.593.100,00 | 0,00 | 0,00 | **9.593.100,00** |
| `INV/03/2022/00103` | 2022-03-08 | Joy Jaya Karya | `Sales 1` | `Lunas` | 7.149.318,75 | 0,00 | 0,00 | **7.149.318,75** |
| `INV/08/2022/00448` | 2022-08-26 | Makmur Stationary (Bogor) | `Sales 3` | `Lunas` | 10.995.300,00 | 4.132.800,00 | 0,00 | **6.862.500,00** |
| `INV/02/2022/00385` | 2022-02-25 | Makmur (cibinong) | `Sales 3` | `Lunas` | 5.924.200,00 | 0,00 | 0,00 | **5.924.200,00** |
| `INV/07/2022/00132` | 2022-07-08 | CYRUS CV | `Sales 4` | `Lunas` | 5.350.500,00 | 0,00 | 0,00 | **5.350.500,00** |
| `INV/08/2022/00334` | 2022-08-19 | CV Hidup Baru | `Sales 1` | `Lunas` | 4.812.750,00 | 0,00 | 0,00 | **4.812.750,00** |
| `INV/01/2022/00289` | 2022-01-15 | DAMAI STATIONERY (ITC) | `Sales 1` | `Lunas` | 4.522.500,00 | 0,00 | 0,00 | **4.522.500,00** |
| `INV/09/2022/00359` | 2022-09-22 | Toko Djaya Makmur | `Sales 1` | `Lunas` | 4.278.375,00 | 0,00 | 0,00 | **4.278.375,00** |
| `INV/01/2022/00111` | 2022-01-06 | PT THEA THEO STATIONARY | `Sales 2` | `Lunas` | 4.020.825,00 | 0,00 | 0,00 | **4.020.825,00** |
| `INV/08/2022/00065` | 2022-08-04 | ASOOY STATIONERY | `Sales 2` | `Lunas` | 3.938.016,00 | 0,00 | 0,00 | **3.938.016,00** |
| `INV/10/2022/00296` | 2022-10-19 | KARYA INDAH CV. | `Sales 3` | `Lunas` | 3.568.032,00 | 0,00 | 0,00 | **3.568.032,00** |

#### B. Selisih Header Faktur (`SubTotal + Biaya − Total`) = **-Rp 366.300,00** (1 faktur) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- Tidak ditemukan pengurang/diskon tingkat faktur di tahun 2022. Satu-satunya faktur berselisih justru bernilai **negatif (-11,0%)**:
  - `INV/04/2022/00243` (2022-04-20, `PT KHARISMA INTERPLAST PRA`, `(Kosong)`): `SubTotal Rp 3.330.000,00` → `Total Rp 3.696.300,00` (**selisih `-Rp 366.300,00`**, tepat 11% PPN di atas `SubTotal` — indikasi ketidaksesuaian *setting* harga inklusif/eksklusif PPN). `[PERLU KONFIRMASI]`

#### C. Piutang Lewat Jatuh Tempo per 23 Des 2026 (`[TERVERIFIKASI]`)
- **Rp 0,00 (0 faktur)** — seluruh 4.554 faktur Jan–Okt 2022 berstatus `Lunas`.

#### D. Anomali Formula Diskon Item & Diskon Efektif Tinggi (`[INDIKASI/HIPOTESIS]`)
- **Formula diskon item terpotong (1 baris):** `INV-Mksr/01/2022/00003` (2022-01-06, `FFBF410F`, `40 × 30.200`, `Disc: 17,5+5+15+14,`): Ekspektasi `692.088,87` vs Aktual `689.795,32` (**selisih `-Rp 2.293,55`**).
- **Diskon efektif > 50%:** **0 faktur**.

### 6. Catatan Teknis Pengolahan Data 2022
- Kedua file CSV sangat bersih: **`ItemSum vs SubTotal > Rp 1 = 0`**, **9.702 baris *overlap*** antar file berhasil dilewati otomatis, **`DPP + PPN` cocok dengan `Header Total`** (selisih pembulatan total Rp 2.012,42 dari Rp 31,22 Miliar; `DPP+PPN vs TotHrg > Rp 10` hanya pada 2 baris).
- **Cakupan belum lengkap:** Transaksi **November–Desember 2022 belum tersedia** di kedua CSV. Perlu permintaan ekspor lanjutan jika ingin menguji penuh 12 bulan tahun 2022 *(termasuk korelasi koreksi `Beban Operasional Lainnya` Rp 45.045 pada Des 2022 di `KKP-TAHAP1-01`)*.

---

## Tahun 2021

- **Sumber Data:** 3 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2021_1.csv`, `..._2021_2.csv`, & `..._2021_3.csv`; total 20.735 baris item unik setelah melewati **9.371 baris *overlap*** antar file)
- **Kaitan dengan `KKP-TAHAP1-01`:** Laporan Laba/Rugi 2021 telah tersedia pada `KKP-TAHAP1-01` (`laba_atau_rugi_multi_periode_ptanugerahprima_2021.csv`; Pendapatan Neto **`Rp 29.244.878.224`**, GPM `7,55%`, `Retur - Penjualan KIP` **`Rp -423.835.481`**, `Retur Penjualan (Umum)` **`Rp -115.290.000`**).
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV bersih: `ItemSum vs SubTotal > Rp 1 = 0` faktur)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab Gap pelunasan dan ketidaksesuaian inklusif/eksklusif PPN)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **6.192 / 553** | Rentang penuh 12 bulan: `2021-01-05` s/d `2021-12-31` |
| Nilai Bruto (`Qty × @Harga`) | 39.804.501.190,00 | — |
| Diskon Item | 6.968.912.969,47 | 17,51% dari nilai bruto |
| `Header SubTotal` | 32.835.588.220,53 | Cocok 100% dengan jumlah baris item (`0` selisih > Rp 1) |
| `Header Total Biaya` | 0,00 | — |
| **`Header Total`** *(Tagihan Neto)* | **33.184.337.433,89** | — |
| **Selisih `SubTotal + Biaya − Total`** | **-348.749.213,36** | 68 faktur (`> Rp 1`) — dominan **PPN 10%** ditambahkan di atas `SubTotal` pada faktur KIP Mei–Agt 2021 |
| `Total Pembayaran` (di modul Faktur) | 32.292.127.947,69 | — |
| `Total Piutang` | 0,00 | Seluruh 6.192 faktur berstatus **`Lunas`** |
| **Gap `Total − (Pembayaran + Piutang)`** | **892.209.486,20** | **232 faktur (`100% Lunas`)** — `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| `Sum Penjualan` (DPP) | 30.167.749.805,89 | — |
| `Sum PPN Barang` | 3.016.590.253,99 | Tarif PPN 10% (`DPP + PPN = Rp 33.184.340.059,88`, selisih pembulatan Rp 2.625,99) |

### 2. Rekapitulasi per Tenaga Penjual (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | SubTotal (Rp) | Selisih Header (Rp) | % | Total (Rp) |
| :--- | ---: | ---: | ---: | :---: | ---: |
| `(Kosong)` | 238 | 17.032.620.627,95 | -351.934.252,04 | -2,07% | 17.384.554.879,99 |
| `Sales 2` | 1.705 | 4.347.624.343,21 | 0,00 | 0,00% | 4.347.624.343,21 |
| `Sales 1` | 1.864 | 4.327.467.244,43 | -80.850,00 | 0,00% | 4.327.548.094,43 |
| `Sales 3` | 1.061 | 3.616.796.220,44 | 0,00 | 0,00% | 3.616.796.220,44 |
| `Sales 4` | 1.095 | 3.000.208.965,03 | 0,00 | 0,00% | 3.000.208.965,03 |
| `Sales Mksr 2` | 83 | 201.809.560,90 | 1.050.980,86 | 0,52% | 200.758.580,04 |
| `Sales 5` | 66 | 190.651.292,05 | 0,00 | 0,00% | 190.651.292,05 |
| `Sales Mksr 1` | 80 | 118.409.966,53 | 2.214.907,82 | 1,87% | 116.195.058,71 |

### 3. Rekapitulasi per Pembuat Data & per Bulan (`[TERVERIFIKASI]`)

| Pembuat Data | Faktur | Total (Rp) | Selisih Header (Rp) |
| :--- | ---: | ---: | ---: |
| `Desyana Ayu Wulandari` | 5.959 | 32.762.756.720,98 | -354.875.850,00 |
| `Accounting` | 230 | 417.370.385,41 | 6.126.636,64 |
| `Lastri Accounting` | 2 | 1.198.140,00 | 0,00 |
| `Silvester Endy` | 1 | 3.012.187,50 | 0,00 |

| Bulan | Faktur | SubTotal (Rp) | Selisih Header (Rp) | Total (Rp) |
| :---: | ---: | ---: | ---: | ---: |
| `2021-01` | 469 | 1.589.324.694,45 | 1.968.414,74 | 1.587.356.279,71 |
| `2021-02` | 557 | 1.444.679.755,16 | 729.006,32 | 1.443.950.748,84 |
| `2021-03` | 614 | 1.599.861.125,05 | 0,00 | 1.599.861.125,05 |
| `2021-04` | 430 | 1.280.944.014,73 | 33.884,40 | 1.280.910.130,33 |
| `2021-05` | 257 | 1.027.691.029,68 | -30.254.362,18 | 1.057.945.391,86 |
| `2021-06` | 532 | 3.233.236.082,30 | -154.518.792,70 | 3.387.754.875,00 |
| `2021-07` | 402 | 2.456.468.097,35 | -126.951.091,15 | 2.583.419.188,50 |
| `2021-08` | 534 | 2.641.166.754,63 | -39.780.000,00 | 2.680.946.754,63 |
| `2021-09` | 709 | 4.142.700.425,47 | 0,00 | 4.142.700.425,47 |
| `2021-10` | 605 | 5.704.574.108,81 | 23.727,21 | 5.704.550.381,61 |
| `2021-11` | 580 | 4.194.687.196,32 | 0,00 | 4.194.687.196,32 |
| `2021-12` | 503 | 3.520.254.936,58 | 0,00 | 3.520.254.936,58 |

### 4. Temuan Prioritas & Anomali Tahun 2021

#### A. Gap `Total − Pembayaran` = **Rp 892.209.486,20** (232 faktur — 100% `Lunas`) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
Top 10 faktur terbesar *(seluruh item ini perlu diuji silang ke `Rincian Retur Penjualan`, `Rincian Penerimaan Penjualan`, dan rekening koran 2021; sebagai acuan L/R 2021 pada `KKP-TAHAP1-01` tercatat total `Retur - Penjualan KIP` `Rp -423,84 jt` & `Retur Penjualan (Umum)` `Rp -115,29 jt`)*:

| No. Faktur | Tanggal | Pelanggan | Sales | Total (Rp) | Pembayaran (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: |
| `INV/07/2021/00360` | 2021-07-16 | **PT KHARISMA INTERPLAST PRA** | `(Kosong)` | 298.320.000,00 | 88.491.500,00 | **209.828.500,00** |
| `INV/05/2021/00238` | 2021-05-28 | Median Toko | `(Kosong)` | 124.146.000,00 | 0,00 | **124.146.000,00** |
| `INV/09/2021/00689` | 2021-09-28 | **PT KHARISMA INTERPLAST PRA** | `(Kosong)` | 64.449.000,00 | 0,00 | **64.449.000,00** |
| `INV/09/2021/00183` | 2021-09-03 | **PT KHARISMA INTERPLAST PRA** | `(Kosong)` | 62.370.000,00 | 0,00 | **62.370.000,00** |
| `INV/06/2021/00233` | 2021-06-07 | DAKSA KARYA SAHAJA CV | `(Kosong)` | 29.944.800,00 | 0,00 | **29.944.800,00** |
| `INV/02/2021/00494` | 2021-02-25 | Melati Rico | `Sales 2` | 21.785.997,75 | 0,00 | **21.785.997,75** |
| `INV/12/2021/00224` | 2021-12-11 | Bumi Putera Raya, CV | `(Kosong)` | 14.722.650,00 | 0,00 | **14.722.650,00** |
| `INV/01/2021/00351` | 2021-01-18 | Indo Prima. CV | `(Kosong)` | 10.199.100,00 | 0,00 | **10.199.100,00** |
| `INV/11/2021/00008` | 2021-10-28 | Gallery Stationery | `Sales 5` | 9.495.900,00 | 0,00 | **9.495.900,00** |
| `INV-Mksr/12/2021/00007` | 2021-12-14 | TOKO AGUNG | `Sales Mksr 2` | 8.723.212,88 | 0,00 | **8.723.212,88** |

#### B. Selisih Header Negatif (PPN 10% Eksklusif) = **-Rp 348.749.213,36** (68 faktur) `[TERVERIFIKASI]`
- Faktur terbesar berasal dari `PT KHARISMA INTERPLAST PRA` (`(Kosong)`) pada Mei–Agt 2021 dengan PPN 10% ditambahkan di atas `SubTotal` (contoh: `INV/06/2021/00399` `Sub 784,75 jt` → `Tot 863,23 jt`, `-Rp 78.475.000,00`; `INV/06/2021/00400` `-Rp 59.350.000,00`; `INV/07/2021/00362` `-Rp 36.220.000,00`).

#### C. Anomali Diskon Item & Diskon Efektif Tinggi `[INDIKASI/HIPOTESIS]`
- **8 baris anomali formula diskon item:** terbesar `INV/01/2021/00223` (`FIBF4017`, `Disc` kosong, selisih `-Rp 38.925,00`) serta 4 faktur Makassar dengan string diskon terpotong koma/titik (`17,5+5+15+14,` / `17,5+5+15+14.`).
- **8 faktur dengan diskon efektif > 50%** (tertinggi **58,8%** pada `INV/10/2021/00378` `SADULUR`, `INV/10/2021/00381` `Tunas Baru`, `INV/11/2021/00246` & `INV/11/2021/00323` `Alqi Jaya Stationery`).

### 5. Catatan Teknis Pengolahan Data 2021
- Ketiga file CSV sangat bersih: **`ItemSum vs SubTotal > Rp 1 = 0`**, **9.371 baris *overlap*** antar file berhasil dilewati otomatis, dan **`DPP + PPN` cocok dengan `Header Total`** (selisih pembulatan Rp 2.625,99 dari Rp 33,18 Miliar).

---

## Tahun 2020 *(November–Desember)*

- **Sumber Data:** 2 file CSV flat di `data accurate/faktur_penjualan/csv/` (`rincian_faktur_penjualan_ptanugerahprima_2020_1.csv` & `..._2020_2.csv`; total 1.076 baris item, *overlap* 0 baris)
- **Status Dokumen:** `[TERVERIFIKASI]` *(rekonsiliasi internal CSV bersih 100%: `ItemSum vs SubTotal > Rp 1 = 0`, anomali formula diskon = 0, anomali DPP+PPN = 0)* | `[PERLU KONFIRMASI]` *(4 faktur Gap pelunasan)*

### 1. Ringkasan Eksekutif & Rekapitulasi Total (`[TERVERIFIKASI]`)

| Komponen | Nilai (Rp) | Keterangan |
| :--- | ---: | :--- |
| Jumlah Faktur Unik / Pelanggan Unik | **329 / 157** | Rentang: `2020-11-26` s/d `2020-12-23` *(awal implementasi Accurate)* |
| Nilai Bruto (`Qty × @Harga`) | 1.374.135.100,00 | — |
| Diskon Item | 434.053.013,26 | 31,59% dari nilai bruto |
| `Header SubTotal` / `Header Total` | **940.082.086,74** | `Total Biaya = 0`, **`Pengurang Header = Rp 0,00`** |
| `Total Pembayaran` (di modul Faktur) | 933.493.494,24 | — |
| `Total Piutang` | 0,00 | Seluruh 329 faktur berstatus **`Lunas`** |
| **Gap `Total − (Pembayaran + Piutang)`** | **6.588.592,50** | **4 faktur (`100% Lunas`)** |
| `Sum Penjualan` (DPP) / `Sum PPN Barang` | 854.620.221,74 / 85.462.007,89 | PPN 10%; cocok dengan `Header Total` *(selisih pembulatan Rp 142,89)* |

> *Korelasi dengan `KKP-TAHAP1-01`:* Pendapatan neto L/R 2020 tercatat **Rp 832.224.012**, dibanding DPP faktur **Rp 854.620.221,74** (selisih **Rp 22,40 jt** — perlu dicek ke retur/diskon pembayaran 2020). `[PERLU KONFIRMASI]`

### 2. Rekapitulasi per Tenaga Penjual, Pembuat Data & Bulan (`[TERVERIFIKASI]`)

| Nama Tenaga Penjual | Faktur | Total (Rp) |
| :--- | ---: | ---: |
| `Sales 1` | 101 | 252.703.837,43 |
| `Sales 2` | 103 | 228.948.899,38 |
| `Sales 3` | 60 | 222.698.505,94 |
| `Sales 4` | 55 | 136.029.012,75 |
| `(Kosong)` | 10 | 99.701.831,25 |

- **Pembuat Data:** `Desyana Ayu Wulandari` (326 faktur, Rp 882.499.786,74), `Lastri Accounting` (3 faktur, Rp 57.582.300,00).
- **Bulan:** `2020-11` (18 faktur, Rp 13.296.960,00), `2020-12` (311 faktur, Rp 926.785.126,74).

### 3. Daftar Seluruh Faktur Gap `Total − Pembayaran` (4 Faktur — Rp 6.588.592,50) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

| No. Faktur | Tanggal | Pelanggan | Sales | Status | Total (Rp) | Pembayaran (Rp) | Selisih (Rp) |
| :--- | :---: | :--- | :--- | :--- | ---: | ---: | ---: |
| `INV/11/2020/00013` | 2020-11-28 | KARYA INDAH CV. | `Sales 3` | `Lunas` | 2.270.880,00 | 0,00 | **2.270.880,00** |
| `INV/12/2020/00180` | 2020-12-16 | HM Stationary | `Sales 1` | `Lunas` | 1.835.400,00 | 0,00 | **1.835.400,00** |
| `INV/12/2020/00238` | 2020-12-19 | Surya Mas (Bekasi) | `Sales 4` | `Lunas` | 12.224.812,50 | 10.858.500,00 | **1.366.312,50** |
| `INV/12/2020/00078` | 2020-12-10 | YENI FARM | `Sales 3` | `Lunas` | 1.116.000,00 | 0,00 | **1.116.000,00** |

---

## Ringkasan Pola Kunci Lintas Tahun (2020–2026)

1. **Pengurang Tingkat Faktur (`SubTotal − Total`) baru dimulai April 2023:** 2020 (Rp 0), 2021 (tidak ada diskon header reguler; selisih negatif adalah PPN eksklusif KIP), Jan–Okt 2022 (Rp 0), Jan–Mar 2023 (Rp 0), lalu melonjak menjadi **Rp 429,15 jt (Apr–Okt 2023)**, **Rp 1,26 M (2024)**, **Rp 1,32 M (2025)**, dan **Rp 1,15 M (2026)**. `[TERVERIFIKASI]`
2. **Gap `Total − (Pembayaran + Piutang)` kumulatif 2020–2026 = Rp 2.818.307.542,90 (725 faktur):** Sebesar Rp 714,95 jt telah teridentifikasi cocok secara DPP dengan retur besar KIP di Mei 2022 (`Rp 244,20 jt`) & Feb 2023 (`Rp 470,75 jt`). Sisa **± Rp 2,10 Miliar** (termasuk **Rp 515,26 jt** pada 2024–2026 dan anomali berulang pada `SEDERHANA DAGANG HUTAMA PT` / `Sales 3` serta `Megah Jaya Global` / `Sales 1`) wajib diuji silang ke **`Rincian Penerimaan Penjualan`** dan **`Rincian Retur Penjualan`**. `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
3. **Piutang Lewat Jatuh Tempo per 23 Des 2026 = Rp 9.812.504.305,96 (1.179 faktur):** Dominan pada 2026 (**Rp 9,56 M**) dan 2025 (**Rp 246,61 jt**, di mana `KALAWATU PRIMA` / `Sales 1` menunggak 311–397 hari sebesar Rp 175,93 jt — atau total Rp 792,75 jt gabungan 2025–2026). `[PERLU KONFIRMASI]`
4. **Cakupan Data yang Perlu Dilengkapi:** Ekspor faktur penjualan **Nov–Des 2022** dan **Nov–Des 2023**, serta **Laporan Laba/Rugi Desember 2026** belum tersedia. *(Laporan Laba/Rugi 2021 sudah tersedia di `KKP-TAHAP1-01`.)* `[PERLU KONFIRMASI]`
