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
| **Total 2024–2026** | — | **14.667** | — | **Rp 96.848.738.708,96** | **Rp 3.728.527.500,00 *(5.821 faktur)*** | **Rp 515.255.937,38 *(244 faktur)*** | **Rp 9.812.504.305,96 *(1.179 faktur)*** | — |

*(Baris tahun 2023 dan 2022 akan ditambahkan seiring pemeriksaan file berikutnya.)*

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
