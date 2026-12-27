# Kertas Kerja Pemeriksaan (KKP) 07 — Rincian Anomali Faktur Penjualan Tahun 2026

- **Sumber Data Utama:** `data accurate/faktur_penjualan/csv/rincian_faktur_penjualan_ptanugerahprima_2026.csv` *(20.010 baris detail, 4.400 faktur unik, 343 pelanggan unik, periode `2026-01-05` s.d. `2026-12-22`)*
- **Sumber Pembanding (Cross-Check):** `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2026.txt` & [04_Pemeriksaan_Faktur_Penjualan_Tahunan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md)
- **Cut-Off Pengujian Piutang Lewat Jatuh Tempo:** 23 Desember 2026
- **Tujuan Pengujian:** Mengidentifikasi secara menyeluruh indikasi anomali pada data faktur penjualan tahun 2026 (duplikasi faktur, duplikasi baris barang, ketidaksesuaian tanggal/nomor seri, gap pelunasan, diskon header, inkonsistensi data pelanggan, dan verifikasi khusus tanggal `02 Nov 2026`).
- **Status Dokumen:** `[TERVERIFIKASI]` *(angka, hitungan, dan pencocokan isi file CSV & log)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab operasional/dugaan penyimpangan — wajib diverifikasi ke dokumen primer PO/SJ/mutasi bank dan wawancara klarifikasi)*

---

## 1. Ringkasan Eksekutif & Statistik Umum CSV 2026

| Indikator | Nilai | Status / Keterangan |
| :--- | ---: | :--- |
| Jumlah baris detail item | **20.010** | `[TERVERIFIKASI]` |
| Jumlah faktur unik (`Nomor #`) | **4.400** | Rentang `2026-01-05` s.d. `2026-12-22` |
| Jumlah pelanggan unik | **343** | Termasuk variasi penulisan nama |
| Total `Sub Total` | **Rp 34.629.147.339,64** | `[TERVERIFIKASI]` |
| Total `Total Biaya` | **Rp 0,00** | Tidak ada komponen biaya tambahan |
| Total `Total Faktur` | **Rp 33.481.566.039,64** | `[TERVERIFIKASI]` |
| Diskon/Pengurang Header (`Sub Total − Total Faktur > Rp 1`) | **Rp 1.147.581.300,00** | Pada **2.004 faktur** (`45,5%` dari total faktur) |
| Gap `Total Faktur − (Bayar + Piutang + Piutang Pajak) > Rp 1` | **Rp 92.936.360,18** | Pada **50 faktur** *(selisih Rp 0,01 vs KKP 04 akibat pembulatan desimal)* |
| Piutang lewat jatuh tempo (cut-off `23 Des 2026`) | **Rp 9.563.407.466,41** | Pada **1.140 faktur** |
| Faktur dibuat pada hari akhir pekan (Sabtu saja, Minggu = 0) | **341 faktur** | `[TERVERIFIKASI]` |
| Pembuat Data: `Miranda` | **4.234 faktur** | `Rp 32.025.781.528,66` (Diskon header: `Rp 1.112.984.100,00`) |
| Pembuat Data: `Lastri Accounting` | **166 faktur** | `Rp 1.455.784.510,97` (Diskon header: `Rp 34.597.200,00`) |

### Distribusi Hari Transaksi Faktur (2026)

| Hari | Jumlah Faktur |
| :--- | ---: |
| Rabu (*Wednesday*) | 854 |
| Kamis (*Thursday*) | 851 |
| Jumat (*Friday*) | 827 |
| Selasa (*Tuesday*) | 797 |
| Senin (*Monday*) | 730 |
| Sabtu (*Saturday*) | 341 |
| Minggu (*Sunday*) | 0 |

### Rekapitulasi Cepat Temuan Anomali

| Kode | Jenis Anomali | Jumlah | Nilai Terdampak / Catatan | Status |
| :--- | :--- | ---: | :--- | :--- |
| **A** | Faktur sama pelanggan + tanggal + total (`A1`: item identik) | **12 pasang** (*5 pasang item identik*) | Nilai 1 faktur duplikat untuk 5 pasang item identik: **Rp 31.416.240,00** | `[INDIKASI/HIPOTESIS]` |
| **B** | Faktur sama pelanggan + total, selisih **1–7 hari** | **64 pasang** (*25 pasang item identik*) | Berpotensi *repeat order* cepat atau duplikasi lintas hari | `[PERLU KONFIRMASI]` |
| **C** | Baris barang identik (`Kode`+`Qty`+`Total Harga`) ganda dalam 1 faktur | **84 kelompok** (*68 faktur unik*) | Nilai kelebihan baris: **Rp 164.115.618,69** (`Lunas`: `Rp 59.850.396,09`; `Belum Lunas`: `Rp 104.265.222,60`) | `[INDIKASI/HIPOTESIS]` |
| **D** | Kode barang berulang dalam 1 faktur (*qty/harga/diskon berbeda*) | **243 kelompok** | Umumnya *split* diskon/satuan (karton vs lusin), bukan duplikat identik | `[TERVERIFIKASI]` |
| **E** | Ketidaksesuaian bulan nomor seri vs `Tanggal` transaksi | **1 faktur** | `INV/11/2026/00057` (`Tanggal = 2026-10-28`, `Rp 2.550,00`) | `[TERVERIFIKASI]` |
| **F** | Inkonsistensi penulisan nama pelanggan di dalam 1 faktur | **20 faktur** | 3 entitas pelanggan (`SEDERHANA DAGANG HUTAMA`, `PT FAJAR AGUNG`, `CV WINATARA HARMONI`) | `[TERVERIFIKASI]` |
| **G** | Gap `Total Faktur − (Bayar + Piutang + Piutang Pajak) > Rp 1` | **50 faktur** | **Rp 92.936.360,18** *(rincian lengkap di KKP 04)* | `[INDIKASI/HIPOTESIS]` |
| **H** | Diskon/Pengurang Header (`Sub Total − Total Faktur > Rp 1`) | **2.004 faktur** | **Rp 1.147.581.300,00** *(tidak ada yang >25%)* | `[PERLU KONFIRMASI]` |

### Pengujian yang Bersih / Tidak Ditemukan Anomali (`[TERVERIFIKASI]`)

| Pengujian | Hasil |
| :--- | :--- |
| Selisih penjumlahan baris `Sum(Total Harga) ≠ Sub Total` (> Rp 1) | **0 faktur** |
| Baris item dengan `Kuantitas <= 0`, `@Harga <= 0`, atau `Total Harga <= 0` | **0 baris** |
| Faktur dengan `Total Faktur <= 0` | **0 faktur** |
| Diskon header negatif (`Total Faktur > Sub Total + Biaya`) | **0 faktur** |
| Diskon header ekstrem (`> 25%` dari `Sub Total`) | **0 faktur** |
| Nomor seri faktur loncat/hilang (`INV/MM/2026/NNNNN`, Jan–Des) | **0 nomor hilang** |
| Format nomor faktur non-standar | **0 faktur** |

> **Catatan Verifikasi Khusus Tanggal `02 Nov 2026`:** Tidak ditemukan anomali faktur ganda, duplikasi baris barang identik, maupun gap pelunasan pada 9 faktur tanggal `02 Nov 2026` (`INV/11/2026/00001` s.d. `00009`). Dua baris `FFBF502F` pada `INV/11/2026/00007` (`SINAR KENCANA CV.`) merupakan kombinasi satuan `1` karton (`@Rp 1.740.000`, diskon 25%) + `2` lusin (`@Rp 34.800` = `1.740.000 / 50`, tanpa diskon).

---

## 2. Anomali A — Faktur Ganda di Hari Sama (Pelanggan + Tanggal + Total Sama)

Ditemukan **12 pasang** faktur (seluruhnya Jan–Agt 2026, **tidak ada di Nov 2026**, seluruhnya dibuat `Miranda`). Wajib dibedakan antara **5 pasang dengan kode barang & kuantitas identik** (prioritas tinggi) dan **7 pasang dengan kode barang/warna berbeda** (kemungkinan besar pemesanan varian terpisah).

### A1. Prioritas Tinggi — Kode Barang & Kuantitas Identik (5 Pasang = Rp 31.416.240,00) `[INDIKASI/HIPOTESIS]`

| Tanggal | Pelanggan | Nomor Faktur | Item & Qty | Sub Total (Rp) | Total Faktur (Rp) | Bayar (Rp) | Piutang (Rp) | Status | Sales |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `2026-03-05` | **CV KAKA** | `INV/03/2026/00052` | `FILPA407:25.0` | 12.562.500,00 | **12.187.500,00** | 12.187.500,00 | 0,00 | Lunas | Heroson Widjaja |
| `2026-03-05` | **CV KAKA** | `INV/03/2026/00053` | `FILPA407:25.0` | 12.562.500,00 | **12.187.500,00** | 12.187.500,00 | 0,00 | Lunas | Heroson Widjaja |
| `2026-03-05` | **CV KAKA** | `INV/03/2026/00054` | `FILPFC07:25.0` | 13.687.500,00 | **13.312.500,00** | 13.312.500,00 | 0,00 | Lunas | Heroson Widjaja |
| `2026-03-05` | **CV KAKA** | `INV/03/2026/00055` | `FILPFC07:25.0` | 13.687.500,00 | **13.312.500,00** | 9.806.700,00 | **3.505.800,00** | **Belum Lunas** | Heroson Widjaja |
| `2026-05-05` | Toko Salam | `INV/05/2026/00021` | `FILF5007:3.0` | 3.324.240,00 | **3.076.740,00** | 3.076.740,00 | 0,00 | Lunas | Sales 3 |
| `2026-05-05` | Toko Salam | `INV/05/2026/00032` | `FILF5007:3.0` | 3.324.240,00 | **3.076.740,00** | 3.076.740,00 | 0,00 | Lunas | Sales 3 |
| `2026-05-06` | Inti Jaya | `INV/05/2026/00057` | `FICY0334:2.0` | 720.000,00 | **720.000,00** | 720.000,00 | 0,00 | Lunas | Sales 1 |
| `2026-05-06` | Inti Jaya | `INV/05/2026/00058` | `FICY0334:2.0` | 720.000,00 | **720.000,00** | 720.000,00 | 0,00 | Lunas | Sales 1 |
| `2026-06-05` | PT.BAZIC BANGKIT INDONESIA | `INV/06/2026/00059` | `FIDBW307:1.0; FILF50A7:1.0` | 2.173.500,00 | **2.119.500,00** | 2.119.500,00 | 0,00 | Lunas | Sales 2 |
| `2026-06-05` | PT.BAZIC BANGKIT INDONESIA | `INV/06/2026/00065` | `FIDBW307:1.0; FILF50A7:1.0` | 2.173.500,00 | **2.119.500,00** | 2.119.500,00 | 0,00 | Lunas | Sales 2 |

> **Temuan Silang Log Aktivitas:** `[TERVERIFIKASI]`
> - Keempat faktur **`CV KAKA`** (`INV/03/2026/00052` s.d. `00055`) semuanya **dibuat oleh `Miranda` pada `04 Mar 2026`** (*post-dated* +1 hari ke `05 Mar 2026`) dan **keempatnya diubah oleh `Lastri Accounting` pada `04 Mar 2026`** *(Sumber: `daftar_log_aktifitas_ptanugerahprima_2026.txt`, baris 172882–172959)*. Perlu konfirmasi apakah pengiriman memang dibagi 2 surat jalan (`2 x 25` unit) atau terjadi penagihan ganda.
> - `INV/05/2026/00032` (`Toko Salam`) diubah oleh `Lastri Accounting` pada `05 Mei 2026` *(baris 125906)*.
> - `INV/06/2026/00059` (`PT.BAZIC BANGKIT INDONESIA`) diubah oleh `Lastri Accounting` pada `05 Jun 2026` *(baris 112539)*.

### A2. Risiko Rendah — Kode Barang/Varian Berbeda (7 Pasang) `[PERLU KONFIRMASI]`

| Tanggal | Pelanggan | Nomor Faktur 1 | Item 1 | Nomor Faktur 2 | Item 2 | Total Faktur (Rp) | Status | Sales |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `2026-01-08` | Nusantara Grosir ATK | `INV/01/2026/00068` | `FIDB3025:1.0` | `INV/01/2026/00071` | `FIDB3024:1.0` | 808.616,25 | Lunas / Lunas | Sales 2 |
| `2026-01-22` | TIMUR SEJAHTERA | `INV/01/2026/00246` | `FIBF5003:1.0; FIBF5004:1.0` | `INV/01/2026/00251` | `FIBF5003:1.0; FIBF5009:25.0; FIBF5012:25.0` | 2.405.000,00 | Lunas / Lunas | Sales 1 |
| `2026-02-19` | Toko Maju Jaya Lestari | `INV/02/2026/00261` | `FIDA1102:1.0` | `INV/02/2026/00264` | `FIDA1101:6.0; FIDA1103:6.0` | 565.704,00 | Lunas / Lunas | Sales 3 |
| `2026-04-25` | TIMUR SEJAHTERA | `INV/04/2026/00350` | `FYEBM502:1.0` | `INV/04/2026/00352` | `FYEBM503:1.0` | 1.057.500,00 | Lunas / Lunas | Sales 1 |
| `2026-07-01` | Nusantara Grosir ATK | `INV/07/2026/00008` | `FFSF105F:1.0` | `INV/07/2026/00014` | `FFSF102F:1.0` | 1.197.000,00 | Lunas / Lunas | Sales 2 |
| `2026-07-15` | ALESH STATIONERY | `INV/07/2026/00213` | `FIOD7003:1.0` | `INV/07/2026/00226` | `FIOD7002:1.0` | 215.611,20 | Lunas / Lunas | Sales 1 |
| `2026-08-10` | Toko Kartika | `INV/08/2026/00110` | `FFEB3002:10; FFEB3003:10; FFEB3005:10` | `INV/08/2026/00124` | `FFEB3007:1.0` | 819.900,00 | Lunas / Lunas | Sales 1 |

---

## 3. Anomali B — Pelanggan Sama + Total Sama Berjarak 1–7 Hari

Terdapat **64 pasang** faktur dengan pelanggan dan total faktur yang sama (pembulatan rupiah) dalam rentang 1–7 hari. Di antaranya, **25 pasang** memiliki daftar **kode barang & kuantitas identik** (`sameItems = True`) `[PERLU KONFIRMASI]`:

| Faktur 1 (Tgl, Status, Pembuat) | Faktur 2 (Tgl, Status, Pembuat) | Jarak | Pelanggan | Total Faktur (Rp) |
| :--- | :--- | :---: | :--- | ---: |
| `INV/04/2026/00232` (`2026-04-16`, Lunas, Miranda) | `INV/04/2026/00242` (`2026-04-17`, Lunas, Miranda) | +1 h | Nusantara Grosir ATK | 2.244.375,00 |
| `INV/06/2026/00223` (`2026-06-18`, Belum Lunas, Miranda) | `INV/06/2026/00242` (`2026-06-19`, Belum Lunas, Miranda) | +1 h | MITRA KARYA RAWAPANJANG PT. | 956.250,00 |
| `INV/12/2026/00118` (`2026-12-10`, Belum Lunas, Miranda) | `INV/12/2026/00132` (`2026-12-11`, Belum Lunas, Miranda) | +1 h | Atlanta Stationery | 1.651.500,00 |
| `INV/01/2026/00239` (`2026-01-21`, Lunas, Miranda) | `INV/01/2026/00274` (`2026-01-23`, Lunas, Miranda) | +2 h | Toko Buku AnenStationery | 6.012.500,00 |
| `INV/10/2026/00124` (`2026-10-10`, Belum Lunas, Miranda) | `INV/10/2026/00130` (`2026-10-12`, Belum Lunas, Miranda) | +2 h | Tunsiang | 1.175.000,00 |
| `INV/11/2026/00254` (`2026-11-23`, Belum Lunas, Miranda) | `INV/11/2026/00293` (`2026-11-25`, Belum Lunas, Lastri Accounting) | +2 h | Prapatan Stationery | 1.785.150,00 |
| `INV/07/2026/00156` (`2026-07-10`, Lunas, Miranda) | `INV/07/2026/00180` (`2026-07-13`, Lunas, Miranda) | +3 h | METRO STATIONERY | 5.601.022,50 |
| `INV/07/2026/00356` (`2026-07-22`, Lunas, Miranda) | `INV/07/2026/00422` (`2026-07-25`, Lunas, Miranda) | +3 h | ALESH STATIONERY | 969.570,00 |
| `INV/08/2026/00379` (`2026-08-28`, Lunas, Miranda) | `INV/08/2026/00390` (`2026-08-31`, Lunas, Miranda) | +3 h | HM Stationary | 3.264.656,25 |
| `INV/04/2026/00103` (`2026-04-09`, Lunas, Miranda) | `INV/04/2026/00162` (`2026-04-13`, Lunas, Miranda) | +4 h | Sahabat, Tk | 3.992.460,00 |
| `INV/07/2026/00297` (`2026-07-20`, Belum Lunas, Miranda) | `INV/07/2026/00399` (`2026-07-24`, Lunas, Miranda) | +4 h | Tunas Baru | 1.813.512,00 |
| `INV/08/2026/00091` (`2026-08-07`, Belum Lunas, Miranda) | `INV/08/2026/00134` (`2026-08-11`, Belum Lunas, Miranda) | +4 h | You Stationery Shop | 1.735.960,50 |
| `INV/10/2026/00230` (`2026-10-16`, Belum Lunas, Miranda) | `INV/10/2026/00265` (`2026-10-20`, Belum Lunas, Miranda) | +4 h | CV BELANJA INDO GLOBAL | 11.392.650,00 |
| `INV/11/2026/00011` (`2026-11-03`, Belum Lunas, Miranda) | `INV/11/2026/00080` (`2026-11-07`, Belum Lunas, Miranda) | +4 h | Mitra Jaya Stationery | 505.890,00 |
| `INV/12/2026/00052` (`2026-12-04`, Lunas, Miranda) | `INV/12/2026/00100` (`2026-12-09`, Belum Lunas, Miranda) | +5 h | PT Berkat Karya Nusantara | **33.392.250,00** |
| `INV/02/2026/00334` (`2026-02-26`, Lunas, Miranda) | `INV/03/2026/00042` (`2026-03-04`, Lunas, Miranda) | +6 h | Nusantara Kertas ( Psr Minggu) | 1.977.750,00 |
| `INV/03/2026/00176` (`2026-03-31`, Lunas, Miranda) | `INV/04/2026/00045` (`2026-04-06`, Lunas, Miranda) | +6 h | MAJU JAYA STATIONERY | 3.954.720,00 |
| `INV/04/2026/00396` (`2026-04-29`, Lunas, Miranda) | `INV/05/2026/00026` (`2026-05-05`, Lunas, Miranda) | +6 h | Tunsiang | 2.611.000,00 |
| `INV/01/2026/00011` (`2026-01-05`, Lunas, Miranda) | `INV/01/2026/00096` (`2026-01-12`, Lunas, Miranda) | +7 h | ALESH STATIONERY | 1.903.125,00 |
| `INV/01/2026/00357` (`2026-01-29`, Lunas, Miranda) | `INV/02/2026/00073` (`2026-02-05`, Lunas, Miranda) | +7 h | ISTANA ATK | 1.202.500,00 |
| `INV/04/2026/00229` (`2026-04-16`, Lunas, Miranda) | `INV/04/2026/00314` (`2026-04-23`, Lunas, Miranda) | +7 h | JAYA MAKMUR TOKO | 1.337.600,00 |
| `INV/05/2026/00117` (`2026-05-12`, Belum Lunas, Miranda) | `INV/05/2026/00186` (`2026-05-19`, Belum Lunas, Miranda) | +7 h | CV MULTI PAPER STATIONERY | **14.571.750,00** |
| `INV/07/2026/00246` (`2026-07-16`, Lunas, Miranda) | `INV/07/2026/00372` (`2026-07-23`, Belum Lunas, Miranda) | +7 h | TIMUR SEJAHTERA | 826.875,00 |
| `INV/07/2026/00422` (`2026-07-25`, Lunas, Miranda) | `INV/08/2026/00004` (`2026-08-01`, Belum Lunas, Miranda) | +7 h | ALESH STATIONERY | 969.570,00 |
| `INV/09/2026/00192` (`2026-09-14`, Belum Lunas, Miranda) | `INV/09/2026/00318` (`2026-09-21`, Belum Lunas, Miranda) | +7 h | Mitra Jaya Stationery | 1.590.300,00 |

*(Sisa 39 pasangan lain memiliki daftar kode barang berbeda dan perlu diperlakukan sebagai prioritas lebih rendah.)*

---

## 4. Anomali C — Duplikasi Baris Barang Identik di Dalam Satu Faktur (84 Kelompok)

Kriteria: `Nomor #` + `Kode #` + `Kuantitas` + `Total Harga` (pembulatan 2 desimal) **muncul ≥ 2 kali** di dalam faktur yang sama. Total **84 kelompok** pada **68 faktur unik**, dengan total nilai baris berlebih (*excess*) sebesar **Rp 164.115.618,69** `[INDIKASI/HIPOTESIS]`:

- **Berdasarkan Status:** `Lunas` = **Rp 59.850.396,09** | `Belum Lunas` = **Rp 104.265.222,60**
- **Berdasarkan Pembuat Data:** `Miranda` = **Rp 162.480.125,19** | `Lastri Accounting` = **Rp 1.635.493,50**

> **Catatan Pemeriksaan:** Di lapangan, baris identik berulang dapat terjadi karena (1) *input ganda* tidak sengaja, **atau** (2) penarikan dari beberapa **DO/SO terpisah** ke dalam satu faktur gabungan (mis. pengiriman bertahap/parsial). **Wajib direkonsiliasi ke Surat Jalan/DO fisik sebelum disimpulkan sebagai selisih tagihan.**

### Sorotan 3 Kasus Nilai Terbesar
1. **`INV/10/2026/00163` (`2026-10-14`, `KALAWATU PRIMA`, `Belum Lunas`, `Miranda`):** Hanya terdiri dari **2 baris** identik (`FILPA407`, Qty `100`, `@Rp 807.500`, diskon `25+5+3`, `Rp 55.808.343,75` × 2 = **`Rp 111.616.687,50`**; piutang penuh). Tercatat dibuat `14 Okt 2026` *(log baris 34765)*.
2. **`INV/03/2026/00136` (`2026-03-13`, `TOKO RAHMI`, `Lunas`, `Miranda`):** Hanya terdiri dari **2 baris** identik (`FIDA2017`, Qty `25`, `@Rp 881.664`, diskon `25+7`, `Rp 15.374.016,00` × 2 = **`Rp 30.748.032,00`**). Tercatat dibuat `13 Mar 2026` *(log baris 168318)*.
3. **`INV/11/2026/00326` (`2026-11-27`, `Nusantara Grosir ATK`, `Belum Lunas`, `Miranda`):** **4 kode barang** (`FYBF5001`, `FYBF5003`, `FYBF5006`, `FYBF5012`) masing-masing muncul **2×**, nilai kelebihan gabungan **`Rp 7.284.600,00`**.

### Daftar Lengkap 84 Kelompok Duplikasi Baris Identik

| No | Tanggal | Nomor Faktur | Pelanggan | Kode # | Qty | @Harga (Rp) | Total Harga/Baris (Rp) | Jml | Kelebihan Baris (Rp) | Diskon % | Status | Pembuat |
| ---: | :--- | :--- | :--- | :--- | ---: | ---: | ---: | :---: | ---: | :--- | :--- | :--- |
| 1 | `2026-01-08` | `INV/01/2026/00061` | KALAWATU PRIMA | `FIDA2012` | 2 | 787.200,00 | 1.043.236,80 | 2x | 1.043.236,80 | `25+5+7` | Belum Lunas | Miranda |
| 2 | `2026-01-13` | `INV/01/2026/00117` | Nusantara Grosir ATK | `FICY0427` | 3 | 330.000,00 | 705.375,00 | 2x | 705.375,00 | `25+5` | Lunas | Miranda |
| 3 | `2026-01-14` | `INV/01/2026/00142` | ISTANA ATK | `FIBF5002` | 1 | 1.830.000,00 | 1.372.500,00 | 2x | 1.372.500,00 | `25` | Lunas | Miranda |
| 4 | `2026-01-20` | `INV/01/2026/00213` | Nusantara Grosir ATK | `FIDA1102` | 1 | 777.600,00 | 537.418,80 | 2x | 537.418,80 | `25+5+3` | Lunas | Miranda |
| 5 | `2026-01-26` | `INV/01/2026/00298` | Toko Maju Jaya Lestari | `FIBF5005` | 2 | 1.830.000,00 | 2.745.000,00 | 2x | 2.745.000,00 | `25` | Lunas | Miranda |
| 6 | `2026-01-27` | `INV/01/2026/00333` | Toko Hen Hen | `FIBF5004` | 1 | 1.830.000,00 | 1.372.500,00 | 2x | 1.372.500,00 | `25` | Lunas | Miranda |
| 7 | `2026-02-16` | `INV/02/2026/00234` | IDEP Toko | `FISP10A7` | 1 | 650.000,00 | 418.275,00 | 2x | 418.275,00 | `25+2.5+12` | Lunas | Miranda |
| 8 | `2026-02-16` | `INV/02/2026/00234` | IDEP Toko | `FISP10F7` | 1 | 700.000,00 | 450.450,00 | 2x | 450.450,00 | `25+2.5+12` | Lunas | Miranda |
| 9 | `2026-02-16` | `INV/02/2026/00236` | IDEP Toko | `FFDA2009` | 1 | 798.000,00 | 583.537,50 | 2x | 583.537,50 | `25+2.5` | Lunas | Miranda |
| 10 | `2026-02-16` | `INV/02/2026/00236` | IDEP Toko | `FFDA2012` | 1 | 798.000,00 | 583.537,50 | 2x | 583.537,50 | `25+2.5` | Lunas | Miranda |
| 11 | `2026-03-05` | `INV/03/2026/00057` | PT THEA THEO STATIONARY | `FIDA1101` | 1 | 777.600,00 | 565.704,00 | 2x | 565.704,00 | `25+3` | Lunas | Lastri Accounting |
| 12 | `2026-03-13` | `INV/03/2026/00136` | **TOKO RAHMI** | `FIDA2017` | 25 | 881.664,00 | 15.374.016,00 | 2x | **15.374.016,00** | `25+7` | Lunas | Miranda |
| 13 | `2026-04-01` | `INV/04/2026/00022` | Atlanta Stationery | `FFCS8007` | 3 | 907.200,00 | 2.041.200,00 | 2x | 2.041.200,00 | `25` | Lunas | Miranda |
| 14 | `2026-04-14` | `INV/04/2026/00189` | BLESS | `KOAB00A2` | 24 | 17.300,00 | 266.913,40 | 2x | 266.913,40 | `25+14.286` | Lunas | Miranda |
| 15 | `2026-04-14` | `INV/04/2026/00189` | BLESS | `KOAB00A2` | 4 | 17.300,00 | 44.485,57 | 2x | 44.485,57 | `25+14.286` | Lunas | Miranda |
| 16 | `2026-04-20` | `INV/04/2026/00266` | Nusantara Grosir ATK | `FIDB3027` | 1 | 1.310.400,00 | 905.650,20 | 2x | 905.650,20 | `25+5+3` | Lunas | Miranda |
| 17 | `2026-04-22` | `INV/04/2026/00302` | Nusantara Grosir ATK | `FILF50A7` | 1 | 1.200.000,00 | 795.150,00 | 2x | 795.150,00 | `25+5+7` | Lunas | Miranda |
| 18 | `2026-05-11` | `INV/05/2026/00110` | CV KAKA | `FILPA307` | 1 | 750.000,00 | 562.500,00 | **4x** | 1.687.500,00 | `25` | Belum Lunas | Miranda |
| 19 | `2026-05-15` | `INV/05/2026/00149` | JAYA ABADI STATIONERY | `FICH5202` | 3 | 777.000,00 | 1.704.543,75 | 2x | 1.704.543,75 | `25+2,5` | Lunas | Miranda |
| 20 | `2026-06-05` | `INV/06/2026/00045` | Mitra Jaya Stationery | `FILF50A7` | 1 | 1.200.000,00 | 837.000,00 | 2x | 837.000,00 | `25+7` | Lunas | Miranda |
| 21 | `2026-06-06` | `INV/06/2026/00089` | PT RUKUN KARYA BERSAMA | `FICH4054` | 1 | 1.876.800,00 | 1.372.410,00 | 2x | 1.372.410,00 | `25+2.5` | Lunas | Miranda |
| 22 | `2026-06-17` | `INV/06/2026/00211` | SORRENTO STATIONERY | `FIBFA502` | 1 | 44.400,00 | 39.960,00 | 2x | 39.960,00 | `10` | Lunas | Miranda |
| 23 | `2026-06-24` | `INV/06/2026/00313` | ANDALAN ATK | `FIBF5004` | 1 | 2.394.000,00 | 1.795.500,00 | 2x | 1.795.500,00 | `25` | Lunas | Miranda |
| 24 | `2026-06-25` | `INV/06/2026/00335` | JAYA ABADI STATIONERY | `FICHM5203` | 1 | 804.000,00 | 603.000,00 | 2x | 603.000,00 | `25` | Lunas | Miranda |
| 25 | `2026-07-04` | `INV/07/2026/00046` | JAYA ABADI STATIONERY | `FICHM5414` | 1 | 912.000,00 | 684.000,00 | 2x | 684.000,00 | `25` | Lunas | Miranda |
| 26 | `2026-07-06` | `INV/07/2026/00073` | Ani Jaya ( cibitung ) | `FFBF503F` | 2 | 1.914.000,00 | 2.641.320,00 | 2x | 2.641.320,00 | `25+8` | Belum Lunas | Miranda |
| 27 | `2026-07-11` | `INV/07/2026/00166` | MU STATIONERY | `FFDA2009` | 1 | 198.000,00 | 148.500,00 | 2x | 148.500,00 | `25` | Belum Lunas | Miranda |
| 28 | `2026-07-17` | `INV/07/2026/00276` | JAYA ABADI STATIONERY | `FICH5209` | 2 | 738.000,00 | 1.107.000,00 | 2x | 1.107.000,00 | `25` | Lunas | Miranda |
| 29 | `2026-07-20` | `INV/07/2026/00305` | JAYA ABADI STATIONERY | `FICH5202` | 4 | 738.000,00 | 2.214.000,00 | 2x | 2.214.000,00 | `25` | Lunas | Miranda |
| 30 | `2026-07-20` | `INV/07/2026/00305` | JAYA ABADI STATIONERY | `FICH5204` | 3 | 738.000,00 | 1.660.500,00 | **3x** | 3.321.000,00 | `25` | Lunas | Miranda |
| 31 | `2026-07-20` | `INV/07/2026/00306` | PT.BAZIC BANGKIT INDONESIA | `FICHM402` | 1 | 330.000,00 | 247.500,00 | 2x | 247.500,00 | `25` | Belum Lunas | Miranda |
| 32 | `2026-07-20` | `INV/07/2026/00306` | PT.BAZIC BANGKIT INDONESIA | `FICHM403` | 1 | 330.000,00 | 247.500,00 | 2x | 247.500,00 | `25` | Belum Lunas | Miranda |
| 33 | `2026-07-20` | `INV/07/2026/00306` | PT.BAZIC BANGKIT INDONESIA | `FICHM404` | 1 | 330.000,00 | 247.500,00 | 2x | 247.500,00 | `25` | Belum Lunas | Miranda |
| 34 | `2026-07-20` | `INV/07/2026/00306` | PT.BAZIC BANGKIT INDONESIA | `FICHM405` | 1 | 330.000,00 | 247.500,00 | 2x | 247.500,00 | `25` | Belum Lunas | Miranda |
| 35 | `2026-07-20` | `INV/07/2026/00306` | PT.BAZIC BANGKIT INDONESIA | `FICHM414` | 1 | 330.000,00 | 247.500,00 | 2x | 247.500,00 | `25` | Belum Lunas | Miranda |
| 36 | `2026-07-23` | `INV/07/2026/00379` | RINI STATIONARY | `FFZB2004` | 1 | 2.460.000,00 | 1.789.650,00 | 2x | 1.789.650,00 | `25+3` | Lunas | Miranda |
| 37 | `2026-07-24` | `INV/07/2026/00388` | Nusantara Grosir ATK | `FFZB2001` | 120 | 10.250,00 | 833.082,08 | 2x | 833.082,08 | `25+5+3+2` | Lunas | Miranda |
| 38 | `2026-07-28` | `INV/07/2026/00444` | Ani Jaya ( cibitung ) | `FILPA307` | 2 | 897.500,00 | 1.312.593,75 | 2x | 1.312.593,75 | `25+2.5` | Belum Lunas | Miranda |
| 39 | `2026-07-29` | `INV/07/2026/00469` | JAYA ABADI STATIONERY | `FFBNC7202` | 2 | 1.180.800,00 | 1.632.160,80 | 2x | 1.632.160,80 | `25+5+3` | Belum Lunas | Miranda |
| 40 | `2026-07-30` | `INV/07/2026/00490` | Toko Maju Jaya Lestari | `FFDA2002` | 1 | 990.000,00 | 742.500,00 | 2x | 742.500,00 | `25` | Lunas | Miranda |
| 41 | `2026-08-03` | `INV/08/2026/00009` | Lili Jaya | `FIBF5004` | 1 | 2.202.000,00 | 1.673.520,00 | 2x | 1.673.520,00 | `20+5` | Lunas | Miranda |
| 42 | `2026-08-03` | `INV/08/2026/00019` | Nusantara Grosir ATK | `FFBNC7201` | 36 | 16.400,00 | 399.627,00 | 2x | 399.627,00 | `25+5+5` | Lunas | Lastri Accounting |
| 43 | `2026-08-13` | `INV/08/2026/00169` | PT KIDDO MUSTIKA PRATAMA | `FIDA6017` | 1 | 948.000,00 | 720.480,00 | 2x | 720.480,00 | `20+5` | Lunas | Miranda |
| 44 | `2026-08-13` | `INV/08/2026/00175` | Nusantara Grosir ATK | `FIBFA502` | 1 | 2.040.000,00 | 1.308.150,00 | 2x | 1.308.150,00 | `25+5+10` | Lunas | Miranda |
| 45 | `2026-08-15` | `INV/08/2026/00210` | PT Berkat Karya Nusantara | `FFDBF302` | 6 | 1.213.200,00 | 4.501.275,30 | 2x | **4.501.275,30** | `25+15+3` | Lunas | Miranda |
| 46 | `2026-08-15` | `INV/08/2026/00213` | Toko Ade Jaya | `FFDBF307` | 1 | 1.213.200,00 | 909.900,00 | 2x | 909.900,00 | `25` | Belum Lunas | Miranda |
| 47 | `2026-08-18` | `INV/08/2026/00228` | PT.BAZIC BANGKIT INDONESIA | `FICY0422` | 4 | 19.600,00 | 58.800,00 | 2x | 58.800,00 | `25` | Belum Lunas | Miranda |
| 48 | `2026-08-18` | `INV/08/2026/00228` | PT.BAZIC BANGKIT INDONESIA | `FICY0427` | 4 | 19.600,00 | 58.800,00 | 2x | 58.800,00 | `25` | Belum Lunas | Miranda |
| 49 | `2026-08-20` | `INV/08/2026/00262` | PT Cinter Belosa Jaya | `FFCS8004` | 1 | 1.050.000,00 | 670.162,50 | 2x | 670.162,50 | `25+7.5+8` | Lunas | Lastri Accounting |
| 50 | `2026-08-20` | `INV/08/2026/00267` | Nusantara Grosir ATK | `FYEB5007` | 1 | 1.380.000,00 | 983.250,00 | 2x | 983.250,00 | `25+5` | Lunas | Miranda |
| 51 | `2026-08-22` | `INV/08/2026/00313` | SENTOSA ( Jatinegara) | `FFZB2003` | 1 | 2.460.000,00 | 1.700.167,50 | 2x | 1.700.167,50 | `25+3+5` | Belum Lunas | Miranda |
| 52 | `2026-08-27` | `INV/08/2026/00360` | JAYA ABADI STATIONERY | `FFSF105F` | 1 | 1.596.000,00 | 1.197.000,00 | 2x | 1.197.000,00 | `25` | Belum Lunas | Miranda |
| 53 | `2026-08-27` | `INV/08/2026/00360` | JAYA ABADI STATIONERY | `FICHM5402` | 1 | 825.600,00 | 619.200,00 | 2x | 619.200,00 | `25` | Belum Lunas | Miranda |
| 54 | `2026-08-27` | `INV/08/2026/00360` | JAYA ABADI STATIONERY | `FICHM5412` | 1 | 825.600,00 | 619.200,00 | 2x | 619.200,00 | `25` | Belum Lunas | Miranda |
| 55 | `2026-09-01` | `INV/09/2026/00007` | TIMUR SEJAHTERA | `FIEF2403` | 6 | 51.250,00 | 223.706,25 | 2x | 223.706,25 | `25+3` | Lunas | Miranda |
| 56 | `2026-09-01` | `INV/09/2026/00007` | TIMUR SEJAHTERA | `FIEF2404` | 6 | 51.250,00 | 223.706,25 | 2x | 223.706,25 | `25+3` | Lunas | Miranda |
| 57 | `2026-09-02` | `INV/09/2026/00025` | JAYA ABADI STATIONERY | `FICH5206` | 3 | 738.000,00 | 1.660.500,00 | 2x | 1.660.500,00 | `25` | Belum Lunas | Miranda |
| 58 | `2026-09-02` | `INV/09/2026/00032` | PT.BAZIC BANGKIT INDONESIA | `FIDBL000` | 1 | 1.128.000,00 | 846.000,00 | **3x** | 1.692.000,00 | `25` | Belum Lunas | Miranda |
| 59 | `2026-09-07` | `INV/09/2026/00101` | Toko Media Ilmu | `FFDBF302` | 1 | 1.213.200,00 | 970.560,00 | 2x | 970.560,00 | `20` | Lunas | Miranda |
| 60 | `2026-09-08` | `INV/09/2026/00122` | You Stationery Shop | `FFSF101F` | 2 | 79.800,00 | 119.700,00 | 2x | 119.700,00 | `25` | Belum Lunas | Miranda |
| 61 | `2026-09-16` | `INV/09/2026/00236` | LESMIGO 3 | `FFCS802A` | 1 | 870.000,00 | 569.632,50 | 2x | 569.632,50 | `25+10+3` | Belum Lunas | Miranda |
| 62 | `2026-09-17` | `INV/09/2026/00253` | Nusantara Grosir ATK | `FFCF206F` | 1 | 1.596.000,00 | 1.137.150,00 | 2x | 1.137.150,00 | `25+5` | Belum Lunas | Miranda |
| 63 | `2026-09-19` | `INV/09/2026/00292` | Nusantara Grosir ATK | `FYBF5007` | 3 | 1.278.000,00 | 2.731.725,00 | 2x | 2.731.725,00 | `25+5` | Belum Lunas | Miranda |
| 64 | `2026-09-24` | `INV/09/2026/00349` | AA | `FISF1202` | 1 | 1.324.800,00 | 993.600,00 | 2x | 993.600,00 | `25` | Lunas | Miranda |
| 65 | `2026-10-08` | `INV/10/2026/00092` | You Stationery Shop | `FYCS9007` | 5 | 630.000,00 | 2.362.500,00 | 2x | 2.362.500,00 | `25` | Belum Lunas | Miranda |
| 66 | `2026-10-14` | `INV/10/2026/00162` | KALAWATU PRIMA | `FYCS907A` | 10 | 630.000,00 | 4.488.750,00 | 2x | **4.488.750,00** | `25+5` | Belum Lunas | Miranda |
| 67 | `2026-10-14` | `INV/10/2026/00163` | **KALAWATU PRIMA** | `FILPA407` | 100 | 807.500,00 | 55.808.343,75 | 2x | **55.808.343,75** | `25+5+3` | Belum Lunas | Miranda |
| 68 | `2026-10-17` | `INV/10/2026/00239` | IDEP Toko | `FFSF101F` | 1 | 1.596.000,00 | 1.167.075,00 | 2x | 1.167.075,00 | `25+2.5` | Belum Lunas | Miranda |
| 69 | `2026-10-22` | `INV/10/2026/00301` | PT RUKUN KARYA BERSAMA | `FICY0425` | 1 | 392.000,00 | 294.000,00 | 2x | 294.000,00 | `25` | Belum Lunas | Miranda |
| 70 | `2026-10-30` | `INV/10/2026/00392` | Nusantara Grosir ATK | `FFBF502F` | 12 | 34.800,00 | 417.600,00 | 2x | 417.600,00 | *(kosong)* | Belum Lunas | Miranda |
| 71 | `2026-11-07` | `INV/11/2026/00083` | KALAWATU PRIMA | `FIDK6000` | 1 | 4.464.000,00 | 2.703.510,00 | 2x | 2.703.510,00 | `25+5+15` | Belum Lunas | Miranda |
| 72 | `2026-11-11` | `INV/11/2026/00141` | Toko Hen Hen | `FIBFA502` | 1 | 2.040.000,00 | 1.377.000,00 | 2x | 1.377.000,00 | `25+10` | Lunas | Miranda |
| 73 | `2026-11-26` | `INV/11/2026/00312` | PT Mulia Makmur Lestari | `FFCS8004` | 1 | 1.050.000,00 | 728.437,50 | 2x | 728.437,50 | `25+7.5` | Belum Lunas | Miranda |
| 74 | `2026-11-27` | `INV/11/2026/00326` | Nusantara Grosir ATK | `FYBF5001` | 1 | 1.278.000,00 | 910.575,00 | 2x | 910.575,00 | `25+5` | Belum Lunas | Miranda |
| 75 | `2026-11-27` | `INV/11/2026/00326` | Nusantara Grosir ATK | `FYBF5003` | 4 | 1.278.000,00 | 3.642.300,00 | 2x | 3.642.300,00 | `25+5` | Belum Lunas | Miranda |
| 76 | `2026-11-27` | `INV/11/2026/00326` | Nusantara Grosir ATK | `FYBF5006` | 1 | 1.278.000,00 | 910.575,00 | 2x | 910.575,00 | `25+5` | Belum Lunas | Miranda |
| 77 | `2026-11-27` | `INV/11/2026/00326` | Nusantara Grosir ATK | `FYBF5012` | 2 | 1.278.000,00 | 1.821.150,00 | 2x | 1.821.150,00 | `25+5` | Belum Lunas | Miranda |
| 78 | `2026-11-28` | `INV/11/2026/00331` | PT RUKUN KARYA BERSAMA | `FICY0424` | 1 | 392.000,00 | 294.000,00 | 2x | 294.000,00 | `25` | Belum Lunas | Miranda |
| 79 | `2026-11-28` | `INV/11/2026/00331` | PT RUKUN KARYA BERSAMA | `FIDB0017` | 1 | 918.000,00 | 667.845,00 | 2x | 667.845,00 | `25+3` | Belum Lunas | Miranda |
| 80 | `2026-11-28` | `INV/11/2026/00336` | ZAHRA 3 | `FFBNC7203` | 1 | 1.180.800,00 | 885.600,00 | 2x | 885.600,00 | `25` | Belum Lunas | Miranda |
| 81 | `2026-12-09` | `INV/12/2026/00110` | Nusantara Grosir ATK | `FFDA4015` | 1 | 1.455.000,00 | 1.036.687,50 | 2x | 1.036.687,50 | `25+5` | Belum Lunas | Miranda |
| 82 | `2026-12-10` | `INV/12/2026/00114` | Toko Sinar Prima | `FFCS807A` | 1 | 870.000,00 | 652.500,00 | 2x | 652.500,00 | `25` | Belum Lunas | Miranda |
| 83 | `2026-12-14` | `INV/12/2026/00154` | JAYA ABADI STATIONERY | `FICH5209` | 3 | 738.000,00 | 1.660.500,00 | 2x | 1.660.500,00 | `25` | Belum Lunas | Miranda |
| 84 | `2026-12-15` | `INV/12/2026/00160` | KALAWATU PRIMA | `FFDA4013` | 1 | 1.455.000,00 | 1.036.687,50 | 2x | 1.036.687,50 | `25+5` | Belum Lunas | Miranda |
| | | | | | | | **TOTAL KELEBIHAN** | | **164.115.618,69** | | | |

---

## 5. Anomali E — Ketidaksesuaian Bulan Nomor Seri vs Tanggal Transaksi `[TERVERIFIKASI]`

Ditemukan **1 faktur** yang nomor serinya berbulan **November 2026** tetapi bertanggal transaksi **Oktober 2026**:

| Nomor Faktur | Tanggal Transaksi | Pelanggan | Kode # | Total Faktur (Rp) | Piutang (Rp) | Pembuat | Riwayat Log Aktivitas |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| **`INV/11/2026/00057`** | **`2026-10-28`** | Subur, Tk | `FIDB0015` | 2.550,00 | 2.550,00 | Miranda | **Buat** `05 Nov 2026` *(TglTrx `05 Nov 2026`)* lalu **Ubah** `05 Nov 2026` *(TglTrx `28 Okt 2026`)* *(log baris 22901 & 22898)* |

*(Temuan ini juga menjelaskan selisih 1 faktur antara rekap bulanan berdasarkan tanggal transaksi pada KKP 04 [`2026-10: 410`, `2026-11: 347`] vs berdasarkan nomor seri [`INV/10: 409`, `INV/11: 348`].)*

---

## 6. Anomali F — Inkonsistensi Nama Pelanggan dalam Satu Faktur `[TERVERIFIKASI]`

Terdapat **20 faktur** yang memuat dua variasi penulisan nama pelanggan berbeda di dalam satu nomor faktur yang sama (mengindikasikan ketidakkonsistenan master/nama baris saat ekspor atau input):

- **`SEDERHANA DAGANG HUTAMA` vs `SEDERHANA DAGANG HUTAMA PT` (13 faktur):** `INV/01/2026/00005`, `INV/03/2026/00191`, `INV/04/2026/00180`, `INV/05/2026/00159`, `INV/06/2026/00107`, `INV/06/2026/00150`, `INV/07/2026/00250`, `INV/08/2026/00336`, `INV/09/2026/00355`, `INV/09/2026/00385`, `INV/09/2026/00418`, `INV/10/2026/00051`, `INV/11/2026/00003`.
- **`PT FAJAR AGUNG` vs `PT FAJAR AGUNG INDOCEMERLANG` (4 faktur):** `INV/02/2026/00076`, `INV/04/2026/00349`, `INV/07/2026/00036`, `INV/09/2026/00088`.
- **`CV WINATARA  HARMONI` vs `CV WINATARA  HARMONI SEMESTA` (3 faktur):** `INV/01/2026/00358`, `INV/05/2026/00067`, `INV/08/2026/00382`.

---

## 7. Anomali G — Top 15 Gap `Total Faktur − (Bayar + Piutang + Piutang Pajak)`

Total keseluruhan: **50 faktur = Rp 92.936.360,18** `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` *(sebagian berstatus `Lunas` namun kolom `Pembayaran = 0`, mengindikasikan kemungkinan pelunasan via retur, nota kredit, potongan/klaim, atau penghapusbukuan yang perlu diverifikasi ke buku besar/bukti transaksi)*.

| Nomor Faktur | Tanggal | Pelanggan | Total Faktur (Rp) | Bayar (Rp) | Piutang (Rp) | Gap (Rp) | Status | Pembuat | Sales |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| `INV/08/2026/00017` | `2026-08-03` | Toko Paramita | 6.525.000,00 | 0,00 | 0,00 | **6.525.000,00** | Lunas | Miranda | Sales 2 |
| `INV/12/2026/00071` | `2026-12-05` | PT THEA THEO STATIONARY | 5.998.125,00 | 0,00 | 0,00 | **5.998.125,00** | Lunas | Miranda | Sales 2 |
| `INV/03/2026/00166` | `2026-03-30` | ASIA FOTO | 131.692.920,00 | 126.652.920,00 | 0,00 | **5.040.000,00** | Lunas | Miranda | Heroson Widjaja |
| `INV/09/2026/00019` | `2026-09-01` | Sinar Timur | 5.012.766,00 | 0,00 | 0,00 | **5.012.766,00** | Lunas | Lastri Accounting | Sales 4 |
| `INV/02/2026/00132` | `2026-02-09` | Wijaya TK. | 4.651.200,00 | 0,00 | 0,00 | **4.651.200,00** | Lunas | Miranda | Sales 4 |
| `INV/04/2026/00256` | `2026-04-18` | Ridwan Irfandi | 4.584.000,00 | 0,00 | 0,00 | **4.584.000,00** | Lunas | Miranda | Sales 1 |
| `INV/12/2026/00101` | `2026-12-09` | SEDERHANA DAGANG HUTAMA PT | 46.908.378,00 | 0,00 | 43.531.128,00 | **3.377.250,00** | Belum Lunas | Miranda | Sales 3 |
| `INV/09/2026/00282` | `2026-09-18` | CYRUS CV | 3.280.500,00 | 0,00 | 0,00 | **3.280.500,00** | Lunas | Miranda | Sales 4 |
| `INV/07/2026/00155` | `2026-07-10` | Tunsiang | 3.028.125,00 | 0,00 | 0,00 | **3.028.125,00** | Lunas | Miranda | Sales 4 |
| `INV/02/2026/00031` | `2026-02-03` | Toko Alisa Stationery | 3.000.000,00 | 0,00 | 0,00 | **3.000.000,00** | Lunas | Miranda | Sales 1 |
| `INV/02/2026/00186` | `2026-02-12` | Wijaya TK. | 2.970.000,00 | 0,00 | 0,00 | **2.970.000,00** | Lunas | Miranda | Sales 4 |
| `INV/01/2026/00019` | `2026-01-06` | Ridwan Irfandi | 6.689.709,82 | 3.782.619,82 | 0,00 | **2.907.090,00** | Lunas | Miranda | Sales 2 |
| `INV/10/2026/00343` | `2026-10-27` | PT Cinter Belosa Jaya | 21.626.195,25 | 0,00 | 18.817.895,25 | **2.808.300,00** | Belum Lunas | Miranda | Heroson Widjaja |
| `INV/04/2026/00317` | `2026-04-23` | Triple B | 2.721.600,00 | 0,00 | 0,00 | **2.721.600,00** | Lunas | Miranda | Sales 1 |
| `INV/05/2026/00034` | `2026-05-05` | Tunsiang | 2.418.900,00 | 0,00 | 0,00 | **2.418.900,00** | Lunas | Miranda | Sales 4 |

*(Daftar lengkap seluruh 50 faktur gap tersedia pada [04_Pemeriksaan_Faktur_Penjualan_Tahunan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md) dan [05_Daftar_Faktur_Gap_2021-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/05_Daftar_Faktur_Gap_2021-2026.md).)*

---

## 8. Anomali H — Top 20 Diskon/Pengurang Header Terbesar

Total: **2.004 faktur = Rp 1.147.581.300,00** (`0` faktur dengan diskon header >25% dari `Sub Total`) `[PERLU KONFIRMASI]`:

| Nomor Faktur | Tanggal | Pelanggan | Sub Total (Rp) | Diskon Header (Rp) | % | Total Faktur (Rp) | Status | Pembuat | Sales |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| `INV/08/2026/00210` | `2026-08-15` | PT Berkat Karya Nusantara | 123.387.331,95 | **13.530.000,00** | 10,97% | 109.857.331,95 | Lunas | Miranda | Sales 1 |
| `INV/04/2026/00167` | `2026-04-13` | CV BELANJA INDO GLOBAL | 52.740.112,50 | **9.270.000,00** | 17,58% | 43.470.112,50 | Lunas | Miranda | Sales 1 |
| `INV/08/2026/00252` | `2026-08-19` | CV BELANJA INDO GLOBAL | 65.634.933,60 | **7.248.000,00** | 11,04% | 58.386.933,60 | Belum Lunas | Lastri Accounting | Sales 1 |
| `INV/09/2026/00321` | `2026-09-21` | AA | 77.133.060,00 | **6.720.000,00** | 8,71% | 70.413.060,00 | Lunas | Miranda | Heroson Widjaja |
| `INV/05/2026/00166` | `2026-05-18` | AA | 56.656.314,00 | **5.720.000,00** | 10,10% | 50.936.314,00 | Lunas | Miranda | Heroson Widjaja |
| `INV/09/2026/00343` | `2026-09-24` | KALAWATU PRIMA | 103.455.180,12 | **5.661.200,00** | 5,47% | 97.793.980,12 | Belum Lunas | Miranda | Sales 1 |
| `INV/07/2026/00031` | `2026-07-03` | Toko Buku AnenStationery | 51.207.660,00 | **5.270.000,00** | 10,29% | 45.937.660,00 | Lunas | Miranda | Sales 3 |
| `INV/09/2026/00031` | `2026-09-02` | AA | 73.406.947,50 | **5.142.000,00** | 7,00% | 68.264.947,50 | Lunas | Miranda | Heroson Widjaja |
| `INV/05/2026/00168` | `2026-05-19` | SENTOSA ( Jatinegara) | 49.555.800,00 | **5.100.000,00** | 10,29% | 44.455.800,00 | Lunas | Miranda | Sales 4 |
| `INV/06/2026/00268` | `2026-06-22` | Toko Buku AnenStationery | 47.903.940,00 | **4.930.000,00** | 10,29% | 42.973.940,00 | Lunas | Miranda | Sales 3 |
| `INV/02/2026/00285` | `2026-02-23` | IDEP Toko | 64.123.312,50 | **4.740.000,00** | 7,39% | 59.383.312,50 | Lunas | Miranda | Heroson Widjaja |
| `INV/07/2026/00430` | `2026-07-27` | SENTOSA ( Jatinegara) | 41.023.260,00 | **4.590.000,00** | 11,19% | 36.433.260,00 | Belum Lunas | Miranda | Sales 4 |
| `INV/06/2026/00237` | `2026-06-19` | Nusantara Grosir ATK | 73.056.992,62 | **4.534.800,00** | 6,21% | 68.522.192,62 | Lunas | Miranda | Sales 2 |
| `INV/07/2026/00301` | `2026-07-20` | SEDERHANA DAGANG HUTAMA PT | 43.599.186,00 | **4.382.000,00** | 10,05% | 39.217.186,00 | Lunas | Miranda | Sales 3 |
| `INV/07/2026/00115` | `2026-07-09` | CV BELANJA INDO GLOBAL | 31.407.048,00 | **4.368.000,00** | 13,91% | 27.039.048,00 | Belum Lunas | Miranda | Sales 1 |
| `INV/04/2026/00086` | `2026-04-08` | Makmur Stationary (Bogor) | 62.515.320,00 | **4.251.000,00** | 6,80% | 58.264.320,00 | Lunas | Miranda | Sales 3 |
| `INV/07/2026/00528` | `2026-07-31` | Toko Buku AnenStationery | 37.984.500,00 | **4.250.000,00** | 11,19% | 33.734.500,00 | Lunas | Miranda | Sales 3 |
| `INV/10/2026/00335` | `2026-10-26` | SEDERHANA DAGANG HUTAMA PT | 34.968.750,00 | **4.192.400,00** | 11,99% | 30.776.350,00 | Belum Lunas | Miranda | Sales 3 |
| `INV/10/2026/00086` | `2026-10-07` | IDEP Toko | 63.548.550,00 | **4.080.000,00** | 6,42% | 59.468.550,00 | Belum Lunas | Miranda | Heroson Widjaja |
| `INV/08/2026/00388` | `2026-08-31` | SEDERHANA DAGANG HUTAMA PT | 45.422.730,00 | **4.066.000,00** | 8,95% | 41.356.730,00 | Lunas | Miranda | Sales 3 |

---

## 9. Rekomendasi Tindak Lanjut Pengujian `[PERLU KONFIRMASI]`

1. **Prioritas 1 — Verifikasi Faktur & Baris Ganda ke Dokumen Fisik (PO/SJ/DO) dan Mutasi Bank:**
   - Cek **5 pasang Anomali A1** (`CV KAKA` `INV/03/2026/00052–00055`, `Toko Salam` `00021 & 00032`, `Inti Jaya` `00057 & 00058`, `PT.BAZIC BANGKIT INDONESIA` `00059 & 00065`) untuk memastikan apakah masing-masing didukung 2 surat jalan terpisah atau terjadi *double billing*.
   - Cek sampel **Anomali C** bernilai besar (`INV/10/2026/00163` `KALAWATU PRIMA`, `INV/03/2026/00136` `TOKO RAHMI`, `INV/11/2026/00326` `Nusantara Grosir ATK`, `INV/07/2026/00305` `JAYA ABADI STATIONERY`, `INV/08/2026/00210` `PT Berkat Karya Nusantara`).
2. **Prioritas 2 — Konfirmasi Pelanggan / Rekonsiliasi Piutang:**
   - Konfirmasi saldo piutang atas `INV/10/2026/00163` (`Rp 111,62 jt`, `Belum Lunas`) dan `INV/03/2026/00055` (`Rp 3,51 jt`, `Belum Lunas`).
   - Rekonsiliasi **50 faktur gap (`Rp 92,94 jt`)** terhadap bukti retur/nota kredit/mutasi bank.
3. **Prioritas 3 — Klarifikasi Prosedur Sistem & SOP:**
   - Konfirmasi alasan perubahan tanggal lintas bulan pada `INV/11/2026/00057` (`05 Nov` → `28 Okt 2026`).
   - Konfirmasi otorisasi diskon header (`Rp 1,15 miliar`) dan pertimbangkan pengaktifan peringatan (*warning*) di Accurate jika ada kode barang/pelanggan/nominal duplikat pada hari yang sama.
   - Rapikan penulisan master data nama pelanggan (`SEDERHANA DAGANG HUTAMA`, `PT FAJAR AGUNG`, `CV WINATARA HARMONI`).
