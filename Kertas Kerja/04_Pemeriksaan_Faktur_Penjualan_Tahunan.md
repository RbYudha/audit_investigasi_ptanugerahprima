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

*(Baris tahun 2025, 2024, 2023, dan 2022 akan ditambahkan seiring pemeriksaan file berikutnya.)*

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
4. Lanjutkan pemeriksaan tahun berikutnya (`2025` — terlihat file `rincian_faktur_penjualan_ptanugerahprima_2025_1.xlsx` sudah tersedia di folder `data accurate/faktur_penjualan/`).
