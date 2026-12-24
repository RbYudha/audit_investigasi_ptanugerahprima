# Kertas Kerja Analisis — Daftar Log Aktifitas Accurate (2022–2026)

- **Kode KKP:** KKP-TAHAP2-03
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Sumber Data Utama:**
  - `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2022.txt` (37.768 *record*)
  - `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2023.txt` (31.992 *record*)
  - `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2024.txt` (34.307 *record*)
  - `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2025.txt` (37.149 *record*)
  - `data accurate/log aktifitas/daftar_log_aktifitas_ptanugerahprima_2026.txt` (39.627 *record*)
  - **Total populasi terolah:** **180.843 *record*** (01 Jan 2022 s/d 22 Des 2026)
- **Sumber Pembanding:**
  - `data accurate/daftar_akses_grup_ptanugerahprima_261222144757.txt` (tercetak 22 Des 2026)
  - `data accurate/daftar_karyawan_ptanugerahprima_261222144855.txt` (tercetak 22 Des 2026)
  - `kronologi.md` & `Kertas Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md` (`KKP-TAHAP1-01`)
- **Lampiran Ekspor CSV (untuk pengolahan lanjutan di Excel):**
  1. [Log_Hapus_Prioritas_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Hapus_Prioritas_2022-2026.csv) — 608 baris
  2. [Log_Late_Edit_Backdate_90Hari_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Late_Edit_Backdate_90Hari_2022-2026.csv) — 4.046 baris
  3. [Log_Edit_Berulang_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Edit_Berulang_2022-2026.csv) — 1.432 baris
- **Catatan Batasan:** Laporan *Daftar Log Aktifitas* Accurate hanya mencatat metadata (nomor referensi, tanggal transaksi, tipe tindakan, tipe transaksi, tanggal log, pengguna, email, dan alamat IP). Laporan ini **tidak** memuat nilai nominal ataupun rincian perubahan *before vs after*. Oleh karena itu, temuan dari log ini bersifat **indikator risiko / petunjuk penelusuran** yang wajib diverifikasi ke riwayat perubahan (*audit trail* detail) di Accurate Web dan dokumen primer.

---

## Ringkasan Eksekutif

Berdasarkan pengolahan terhadap **180.843 *record*** log aktivitas Accurate periode 2022–2026 `[TERVERIFIKASI]`, teridentifikasi lima pola risiko utama yang memerlukan pengujian lanjutan `[INDIKASI/HIPOTESIS]`:

1. **Lonjakan signifikan tindakan `Ubah` dan `Hapus` pada 2025–2026:** Aktivitas `Ubah` meningkat dari 8.393 (2024) menjadi 11.523 (2025) dan **16.056 (2026)** (+91,3% vs 2024). Tindakan `Hapus` melonjak tajam menjadi **922 pada 2025** (didominasi `Pembayaran Pembelian`: 582) dan **340 pada 2026** (didominasi `Penerimaan Penjualan`: 117–119 dan `Jurnal Umum`: 72).
2. **Gelombang *late edit*, *backdate*, dan penghapusan transaksi lama (2020–2023) pada September–Oktober 2026:** Dari total 4.046 *record* dengan jeda > 90 hari (atau lintas tahun > 30 hari), konsentrasi tertinggi terjadi pada **Okt 2026 (643 *record*)** dan **Sep 2026 (526 *record*)** — mencakup penyesuaian dan penghapusan `Jurnal Umum` serta `Penerimaan Penjualan` bertanggal 2020–2021 (jeda hingga **2.159 hari / ±5,9 tahun**). `[TERVERIFIKASI]` *(metadata)* | `[PERLU KONFIRMASI]` *(latar belakang & otorisasi)*
3. **Indikasi ketidaksesuaian nama pengguna vs email (*shared account* / rotasi akun):** Akun `Desyana Ayu Wulandari` terdaftar menggunakan email `lastri@aprindo.co.id`, sementara akun `Lastri Accounting` menggunakan `yenyen@aprindo.co.id`, dan `Accounting` menggunakan `makasar@aprindo.co.id`. `[TERVERIFIKASI]` *(metadata)* | `[PERLU KONFIRMASI]` *(kepemilikan riil akun)*
4. **Aktivitas akhir pekan di luar pembatasan akses grup:** Seluruh grup akses pada cetak *Daftar Akses Grup* (22 Des 2026) dibatasi **Senin–Jumat**, namun ditemukan **18.720 aktivitas pada Sabtu/Minggu** sepanjang 2022–2026 (termasuk 5.828 `Ubah` dan 89 `Hapus`). `[TERVERIFIKASI]` *(metadata)* | `[PERLU KONFIRMASI]` *(apakah aturan akses berubah sepanjang 2022–2026)*
5. **Kelemahan pemisahan tugas (*segregation of duties*) pada matriks akses:** Grup `Sales Dept`, `Sales Operator`, dan `Warehouse and Delivery` memiliki hak `Buat/Ubah/Hapus` atas `Penyesuaian Harga/Diskon` serta hak `Mengubah Diskon Jual/Faktur = YA`. Grup `Accounting` dan `Super user` (`finance`) memiliki hak mengubah/menghapus transaksi yang sudah memiliki e-Faktur. `[TERVERIFIKASI]` *(berdasarkan export 22 Des 2026)*

---

## 1. Ringkasan Statistik Log Aktifitas (2022–2026)

### 1.1 Total Tindakan `Buat`, `Ubah`, dan `Hapus` per Tahun `[TERVERIFIKASI]`

*(Sumber: `daftar_log_aktifitas_ptanugerahprima_2022.txt` s/d `2026.txt`)*

| Tahun | Total Record | `Buat` | `Ubah` | `Hapus` | Rasio `Ubah`/`Buat` |
| :---: | ---: | ---: | ---: | ---: | :---: |
| **2022** | 37.768 | 28.351 | 9.258 | 159 | 32,7% |
| **2023** | 31.992 | 22.840 | 9.042 | 110 | 39,6% |
| **2024** | 34.307 | 25.796 | 8.393 | 118 | 32,5% |
| **2025** | 37.149 | 24.704 | 11.523 | **922** | 46,6% |
| **2026** *(s/d 22 Des)* | 39.627 | 23.231 | **16.056** | **340** | **69,1%** |
| **Total** | **180.843** | **124.922** | **54.272** | **1.649** | **43,4%** |

**Catatan Analitis:**
- Rasio `Ubah`/`Buat` melonjak lebih dari dua kali lipat dari 32,5% (2024) menjadi **69,1% (2026)**. `[INDIKASI/HIPOTESIS]`
- Lonjakan `Hapus` 2025 (922) sebagian besar berasal dari modul pembelian: `Pembayaran Pembelian` (582), `Pembayaran` (79), `Uang Muka Pembelian` (59), dan `Laporan Tersimpan` (56). `[TERVERIFIKASI]` *(Sumber: Log 2025)*
- Lonjakan `Hapus` 2026 (340) bergeser ke siklus penerimaan kas dan jurnal manual: `Penerimaan Penjualan` (117/119)*, `Jurnal Umum` (72), dan `Pembayaran` (35). `[TERVERIFIKASI]` *(Sumber: Log 2026)*  
  *(Catatan teknis: perbedaan kecil 117 vs 119 pada `Penerimaan Penjualan` dan 21 vs 22 pada `Penerimaan` disebabkan 2 baris yang ter-wrap/terdeteksi lintas kategori pada ekstraksi cepat satu baris; angka terparse penuh dari parser multi-baris adalah 119 `Penerimaan Penjualan`.)*

### 1.2 Rekap `Ubah` dan `Hapus` per Tipe Transaksi Prioritas (per Tahun & Total) `[TERVERIFIKASI]`

*(Sumber: `daftar_log_aktifitas_ptanugerahprima_2022.txt` s/d `2026.txt`)*

| Tipe Transaksi | Total (2022–2026) | `Buat` | 2022 (U/H) | 2023 (U/H) | 2024 (U/H) | 2025 (U/H) | 2026 (U/H) | Total `Ubah` | Total `Hapus` |
| :--- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: |
| **Faktur Penjualan** | 37.244 | 24.664 | 590 / 2 | 1.795 / 0 | 3.160 / 0 | 4.064 / 0 | 2.969 / 0 | **12.578** | **2** |
| **Penerimaan Penjualan** | 23.481 | 17.399 | 525 / 12 | 1.142 / 9 | 629 / 11 | 923 / 36 | **2.676 / 119** | **5.895** | **187** |
| **Pembayaran** | 9.282 | 7.278 | 400 / 19 | 273 / 5 | 243 / 48 | 347 / 61 | 573 / 35 | **1.836** | **168** |
| **Pengiriman Pesanan** | 25.398 | 23.633 | 287 / 4 | 263 / 0 | 327 / 3 | 360 / 6 | 504 / 11 | **1.741** | **24** |
| **Jurnal Umum** | 1.935 | 1.004 | 166 / 3 | 80 / 17 | 24 / 8 | 129 / 30 | **402 / 72** | **801** | **130** |
| **Retur Penjualan** | 1.102 | 639 | 101 / 1 | 108 / 9 | 104 / 1 | 68 / 0 | 71 / 0 | **452** | **11** |
| **Penerimaan** | 979 | 626 | 64 / 12 | 28 / 11 | 27 / 12 | 72 / 21 | 98 / 8 | **289** | **64** |
| **Penyesuaian Harga/Diskon** | 293 | 75 | 80 / 2 | 36 / 0 | 11 / 0 | 22 / 0 | 66 / 1 | **215** | **3** |
| **Transfer Bank** | 569 | 428 | 23 / 1 | 8 / 0 | 22 / 11 | 41 / 4 | 28 / 3 | **122** | **19** |
| **Penyesuaian Persediaan** | 62 | 25 | 16 / 0 | 5 / 0 | 3 / 0 | 4 / 0 | 9 / 0 | **37** | **0** |

*(Tipe transaksi non-prioritas namun bervolume `Ubah`/`Hapus` besar sebagai konteks: `Penerimaan Barang` 5.980 U / 4 H; `Kontak` 5.519 U / 4 H; `Pelanggan` 5.499 U / 0 H; `Pesanan Penjualan` 3.762 U / 9 H; `Faktur Pembelian` 3.165 U / 21 H; `Pembayaran Pembelian` 445 U / **700 H**; `Uang Muka Pembelian` 10 U / 73 H; `SPT PPN/PPNBM` 233 U / 47 H; `Akses Grup` 39 U / 0 H; `Preferensi` 15 U / 0 H.)*

### 1.3 Rekap `Ubah` dan `Hapus` per Pengguna (2022–2026) `[TERVERIFIKASI]`

*(Sumber: `daftar_log_aktifitas_ptanugerahprima_2022.txt` s/d `2026.txt`)*

| Pengguna | Total Record | `Buat` | 2022 (U/H) | 2023 (U/H) | 2024 (U/H) | 2025 (U/H) | 2026 (U/H) | Total `Ubah` | Total `Hapus` |
| :--- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: |
| **Lastri Accounting** | 31.588 | 10.852 | 2.541 / 10 | 3.685 / 5 | 3.602 / 6 | 5.109 / 42 | **5.627 / 109** | **20.564** | **172** |
| **Desyana Ayu Wulandari** | 31.756 | 21.479 | 3.557 / 19 | 3.137 / 1 | 3.182 / 1 | 375 / 5 | 0 / 0 | **10.251** | **26** |
| **Miranda** | 18.578 | 10.533 | 0 / 0 | 0 / 0 | 0 / 0 | 3.563 / 20 | **4.450 / 12** | **8.013** | **32** |
| **Wati** | 63.256 | 56.902 | 1.242 / 11 | 938 / 3 | 1.015 / 3 | 1.218 / 9 | 1.904 / 11 | **6.317** | **37** |
| **Accounting** | 26.411 | 20.379 | 1.311 / 92 | 922 / 84 | 513 / 107 | **788 / 619** | **1.440 / 156** | **4.974** | **1.058** |
| **Admin** | 1.746 | 75 | 16 / 1 | 72 / 12 | 46 / 1 | 54 / 41 | **1.423 / 5** | **1.611** | **60** |
| **finance** | 2.048 | 311 | 322 / 18 | 250 / 5 | 3 / 0 | **286 / 177** | **651 / 25** | **1.512** | **225** |
| **Garnadi Tandjo** | 449 | 80 | 265 / 8 | 38 / 0 | 32 / 0 | 10 / 0 | 16 / 0 | **361** | **8** |
| **BOMBOM** | 1.934 | 1.709 | 0 / 0 | 0 / 0 | 0 / 0 | 54 / 2 | 169 / 0 | **223** | **2** |
| **Sales 2** | 1.461 | 1.229 | 0 / 0 | 0 / 0 | 0 / 0 | 41 / 4 | 170 / 17 | **211** | **21** |
| **M RONI SUBEKTI** | 760 | 626 | 0 / 0 | 0 / 0 | 0 / 0 | 15 / 1 | 115 / 3 | **130** | **4** |
| **Sales 3** | 837 | 734 | 0 / 0 | 0 / 0 | 0 / 0 | 10 / 2 | 89 / 2 | **99** | **4** |
| **Silvester Endy** | 10 | 6 | 4 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | **4** | **0** |
| **Accurate System** | 8 | 6 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 2 / 0 | **2** | **0** |
| **Hardi Wigianto** | 1 | 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | **0** | **0** |

---

## 2. Daftar Prioritas Tindakan `Hapus` (2022–2026)

Seluruh **608 tindakan `Hapus`** pada modul siklus penjualan, kas/bank, dan jurnal umum telah diekspor ke [Log_Hapus_Prioritas_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Hapus_Prioritas_2022-2026.csv). `[TERVERIFIKASI]`

### 2.1 Pola `Hapus` Diikuti `Buat` Ulang pada Nomor Referensi yang Sama
- Dari 608 tindakan `Hapus` prioritas, sebanyak **178 *record* (29,3%)** memiliki nomor referensi yang **muncul kembali sebagai tindakan `Buat`** pada tanggal yang sama (+0 hari) atau dalam ≤ 60 hari. `[TERVERIFIKASI]` *(Sumber: CSV `Log_Hapus_Prioritas_2022-2026.csv`)*
- Pola ini umumnya mengindikasikan **penggantian/input ulang transaksi** (untuk koreksi atau perubahan atribut tanpa meninggalkan jejak *edit* tunggal) dan sangat relevan dengan hipotesis awal di `kronologi.md` mengenai penggantian *invoice* atau penyesuaian pencatatan penerimaan pembayaran. `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

**Contoh Representatif `Hapus` → `Buat` Ulang pada Hari yang Sama (+0 hari):**

| Tipe Transaksi | No. Referensi | Tgl Transaksi | Tgl Hapus | Pengguna Hapus | Keterangan Buat Ulang |
| :--- | :--- | :---: | :---: | :--- | :--- |
| Faktur Penjualan | `INV-Mksr/01/2022/00004` | 21 Jan 2022 | 21 Jan 2022 | Accounting | `21 Jan 2022 [Accounting] (+0 h)` |
| Faktur Penjualan | `INV-Mksr/01/2022/00006` | 27 Jan 2022 | 27 Jan 2022 | Accounting | `27 Jan 2022 [Accounting] (+0 h)` |
| Penerimaan Penjualan | `102001.2022.12.00171` | 12 Des 2022 | 14 Des 2022 | Accounting | `14 Des 2022 [Accounting] (+0 h)` |
| Penerimaan Penjualan | `102001.2023.12.00197` | 22 Des 2023 | 28 Des 2023 | Accounting | `28 Des 2023 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/04/2021/01495` | 31 Mar 2021 | 29 Jun 2022 | Accounting | `29 Jun 2022 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/03/2022/01705` | 18 Mar 2022 | 25 Okt 2022 | Accounting | `25 Okt 2022 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/10/2022/01686` | 30 Okt 2022 | 18 Jul 2023 | Accounting | `18 Jul 2023 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/06/2022/01480` | 30 Jun 2022 | 18 Jul 2023 | Accounting | `18 Jul 2023 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/12/2023/00324`–`00326` | 30 Nov–01 Des 2023 | 12 Des 2023 | Accounting | `12 Des 2023 [Accounting] (+0 h)` |
| Jurnal Umum | `JV/10/2023/01456` | 30 Okt 2023 | 03 Nov 2023 | Lastri Accounting | `03 Nov 2023 [Lastri Accounting] (+0 h)` |

### 2.2 Seluruh 11 Penghapusan pada `Retur Penjualan` (2022–2026) `[TERVERIFIKASI]`
*(Tidak ada penghapusan `Retur Penjualan` yang diikuti `Buat` ulang pada nomor referensi yang sama.)*

| No. Referensi | Tgl Transaksi | Tgl Hapus | Jeda (Hari) | Pengguna | Email | Alamat IP |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `DFT.00339` | 18 Mar 2022 | 06 Apr 2022 | 19 | Garnadi Tandjo | `gtandjo@aprindo.co.id` | *(kosong)* |
| `SRT/11/2022/00014` s/d `00021` *(8 ref)* | 01 Des 2022 | 01 Feb 2023 | 62 | Admin | `admin@aprindo.co.id` | *(kosong)* |
| `SRT/02/2023/00006` | 10 Feb 2023 | 07 Mar 2023 | 25 | Admin | `admin@aprindo.co.id` | *(kosong)* |
| `SRT/09/2024/00012` | 20 Sep 2024 | 03 Okt 2024 | 13 | Admin | `admin@aprindo.co.id` | `180.243.8.180` |

### 2.3 Penghapusan Transaksi Sangat Lama (2020–2021) pada Sep–Okt 2026 `[TERVERIFIKASI]`
Pada rentang **30 Sep – 10 Okt 2026**, terjadi rangkaian penghapusan `Jurnal Umum` dan `Penerimaan Penjualan` bertanggal **2020–2021** (jeda 1.856–2.132 hari), di antaranya:
- `JV/11/2020/00065` (Tgl Trx: 30 Nov 2020 → Hapus: 02 Okt 2026, jeda **2.132 hari**) oleh `Accounting`.
- `JV/12/2020/00900` (31 Des 2020 → 10 Okt 2026, **2.109 hari**) oleh `Accounting`.
- `JV/01/2026/00677` (**nomor seri 2026**, namun Tgl Trx **28 Feb 2021** → Hapus: 02 Okt 2026, **2.042 hari**) oleh `Accounting`.
- `102001.2021.07.00343` (14 Jul 2021 → 02 Okt 2026, **1.906 hari**) oleh `finance`.
- `100001.2021.08.00097` (23 Agt 2021 → 09 Okt 2026, **1.873 hari**) oleh `Lastri Accounting`.

*(Indikasi: perlu dikonfirmasi apakah aktivitas ini bagian dari pembersihan/rekonsiliasi saldo lama atau penyesuaian pasca-tutup buku tanpa otorisasi tertulis.)* `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

---

## 3. Deteksi *Backdated Input* & *Late Edit* (2022–2026)

Seluruh **4.046 *record*** dengan jeda **> 90 hari** (atau lintas tahun > 30 hari) pada modul penjualan, penerimaan penjualan, pengiriman, retur, penyesuaian harga/diskon, dan jurnal umum telah diekspor ke [Log_Late_Edit_Backdate_90Hari_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Late_Edit_Backdate_90Hari_2022-2026.csv). `[TERVERIFIKASI]`

### 3.1 Rekapitulasi Jeda Tanggal (`Tgl Log − Tgl Transaksi`) `[TERVERIFIKASI]`

| Tipe Transaksi | Tindakan | Total | > 30 Hari | > 90 Hari | > 180 Hari | Lintas Tahun (>0) | Tanggal Maju (<0)* | Jeda Maks (Hari) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Faktur Penjualan** | `Buat` | 24.664 | 1 | 1 | 1 | 5 | 5.469 | 572 |
| **Faktur Penjualan** | `Ubah` | 12.578 | **2.317** | **706** | 454 | 725 | 1.249 | **1.614** |
| **Penerimaan Penjualan** | `Buat` | 17.399 | **1.793** | 200 | 31 | 409 | 21 | **1.866** |
| **Penerimaan Penjualan** | `Ubah` | 5.895 | **3.017** | **1.644** | **1.133** | **1.227** | 3 | **2.001** |
| **Jurnal Umum** | `Buat` | 1.004 | **696** | **606** | **524** | **601** | 14 | **2.140** |
| **Jurnal Umum** | `Ubah` | 801 | **636** | **574** | **515** | **569** | 50 | **2.159** |
| **Pengiriman Pesanan** | `Buat` | 23.633 | 1 | 1 | 1 | 6 | 7.343 | 572 |
| **Pengiriman Pesanan** | `Ubah` | 1.741 | 13 | 1 | 0 | 15 | 658 | 150 |
| **Penyesuaian Harga/Diskon** | `Buat` | 75 | 2 | 1 | 0 | 0 | 6 | 128 |
| **Penyesuaian Harga/Diskon** | `Ubah` | 215 | 54 | 25 | 17 | 16 | 3 | **679** |
| **Retur Penjualan** | `Buat` | 639 | 1 | 0 | 0 | 3 | 2 | 47 |
| **Retur Penjualan** | `Ubah` | 452 | 5 | 1 | 0 | 3 | 1 | 95 |

*(Catatan `*`: `Tanggal Maju (<0)` pada `Pengiriman Pesanan` dan `Faktur Penjualan` umumnya terjadi pada pembuatan dokumen di akhir hari/akhir bulan untuk pengiriman hari kerja berikutnya, misalnya `DO/01/2023/00018` bertanggal 02 Jan 2023 dibuat pada 30 Des 2022. Namun, `Jurnal Umum` dengan tanggal maju dapat berupa *recurring journal* akhir bulan.)*

### 3.2 Konsentrasi Bulanan *Late Edit* / *Backdate* (> 90 Hari) `[TERVERIFIKASI]`

Dari 4.046 *record* pada CSV, **dua bulan tertinggi sepanjang 5 tahun terakhir** adalah:
- **Oktober 2026:** **643 *record*** (`Jurnal Umum`: 196, `Penerimaan Penjualan`: 443, `Faktur Penjualan`: 4)
- **September 2026:** **526 *record*** (`Jurnal Umum`: 181, `Penerimaan Penjualan`: 341, `Faktur Penjualan`: 4)
- *(Diikuti Mar 2026: 326; Apr 2026: 220; Agt 2026: 204; Des 2026: 170; Jul 2026: 166; Nov 2026: 162; Jan 2026: 139; Feb 2026: 133.)*

Secara kumulatif, **10 besar bulan dengan *late edit/backdate* terbanyak sepanjang 2022–2026 seluruhnya berada di tahun 2026**. `[TERVERIFIKASI]` Hal ini menandakan adanya aktivitas penyesuaian/rekonstruksi historis berskala besar di sepanjang tahun 2026, khususnya puncaknya pada Sep–Okt 2026. `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

---

## 4. Transaksi Diedit Berulang Kali (`Ubah` ≥ 3 Kali)

Sebanyak **1.432 nomor referensi** pada 4 modul inti mengalami tindakan `Ubah` ≥ 3 kali dan telah diekspor ke [Log_Edit_Berulang_2022-2026.csv](file:///c:/Users/RB%20Yudha%20Rangga/OneDrive/Documents/Audit/Investigasi/ptanugerahprima-main/Kertas%20Kerja/Log_Edit_Berulang_2022-2026.csv). `[TERVERIFIKASI]`

| Tipe Transaksi | Jumlah Referensi (≥ 3x `Ubah`) | Maksimal Frekuensi `Ubah` |
| :--- | ---: | :---: |
| **Faktur Penjualan** | **838** | 18x |
| **Penerimaan Penjualan** | **481** | **25x** |
| **Jurnal Umum** | **96** | 17x |
| **Retur Penjualan** | **17** | 6x |

**Top 15 Transaksi Paling Sering Diubah (lintas 4 modul):** `[TERVERIFIKASI]`

| Tipe Transaksi | No. Referensi | Tgl Transaksi | Jumlah `Ubah` | Max Jeda (Hari) | Rentang Tgl Edit | Pengguna |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Penerimaan Penjualan | `102001.2023.08.00004` | 04 Agt 2023 | **25x** | 20 | 04 Agt 2023 s/d 24 Agt 2023 | Lastri Accounting; Accounting |
| Penerimaan Penjualan | `102001.2023.10.00009` | 03 Okt 2023 | **20x** | 67 | 06 Okt 2023 s/d 09 Des 2023 | Lastri Accounting |
| Penerimaan Penjualan | `102001.2025.07.00020` | 01 Nov 2025 | **18x** | 434 | 15 Jul 2025 s/d 29 Sep 2026 | Lastri Accounting |
| Faktur Penjualan | `INV/06/2023/00334` | 27 Jun 2023 | **18x** | 86 | 27 Jun 2023 s/d 21 Sep 2023 | Lastri Accounting; Desyana Ayu Wulandari |
| Jurnal Umum | `JV/10/2021/01953` | 30 Apr 2022 | **17x** | 162 | 07 Apr 2022 s/d 13 Apr 2022 | Accounting |
| Faktur Penjualan | `INV/06/2023/00062` | 07 Jun 2023 | **17x** | 106 | 13 Jun 2023 s/d 21 Sep 2023 | Lastri Accounting |
| Penerimaan Penjualan | `102001.2024.01.00338` | 27 Jan 2024 | **17x** | **987** | 13 Mar 2025 s/d 10 Okt 2026 | Lastri Accounting |
| Faktur Penjualan | `INV/10/2023/00139` | 10 Okt 2023 | **16x** | **1.087** | 09 Okt 2023 s/d 30 Sep 2026 | Lastri Accounting; Desyana Ayu Wulandari |
| Penerimaan Penjualan | `102001.2023.10.00276` | 13 Okt 2023 | **16x** | **1.116** | 08 Nov 2023 s/d 05 Okt 2026 | Lastri Accounting |
| Penerimaan Penjualan | `102001.2023.01.00002` | 04 Jan 2023 | **15x** | **1.306** | 27 Jan 2023 s/d 31 Jul 2026 | Accounting; Lastri Accounting |
| Faktur Penjualan | `INV/09/2023/00016` | 01 Sep 2023 | **14x** | 564 | 18 Sep 2023 s/d 18 Mar 2025 | Lastri Accounting |
| Penerimaan Penjualan | `102001.2025.07.00063` | 01 Nov 2025 | **14x** | 232 | 15 Jul 2025 s/d 30 Sep 2026 | Lastri Accounting |
| Penerimaan Penjualan | `102001.2023.10.00131` | 12 Okt 2023 | **13x** | **1.089** | 02 Nov 2023 s/d 05 Okt 2026 | Lastri Accounting; Accounting |
| Faktur Penjualan | `INV/06/2023/00362` | 30 Jun 2023 | **13x** | 210 | 28 Jun 2023 s/d 26 Jan 2024 | Lastri Accounting; Desyana Ayu Wulandari |
| Jurnal Umum | `JV/10/2023/01530` | 01 Okt 2023 | **12x** | **1.123** | 07 Okt 2026 s/d 28 Okt 2026 | finance; Lastri Accounting |

*(Catatan: `102001.2025.07.00020`, `00063`, `00016`, `00065`, `00030`, dan `00135` menunjukkan pola seragam: nomor seri bulan **07/2025**, pertama kali diedit **Jul–Agt 2025**, namun tanggal transaksi tergeser menjadi **01 Nov 2025**, lalu kembali diedit massal pada **Sep–Nov 2026**! Pola ini wajib dibuka di Accurate Web.)* `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`

---

## 5. Anomali Akun, Hak Akses & Alamat IP

### 5.1 Pemetaan `Pengguna` vs `Email` (Indikasi Ketidaksesuaian Nama / *Shared Account*) `[TERVERIFIKASI]`

| Nama Pengguna | Email Terdaftar | Total Record | `Ubah` | `Hapus` | Rentang Tahun | Catatan Risiko / Anomali |
| :--- | :--- | ---: | ---: | ---: | :---: | :--- |
| **Desyana Ayu Wulandari** | **`lastri@aprindo.co.id`** | 31.756 | 10.251 | 26 | 2022–2025 | Nama pengguna tidak cocok dengan alamat email (`lastri@`). |
| **Lastri Accounting** | **`yenyen@aprindo.co.id`** | 31.588 | 20.564 | 172 | 2022–2026 | Nama pengguna tidak cocok dengan alamat email (`yenyen@`). *(Yenyen tercantum di `daftar_karyawan` sebagai E-0001.)* |
| **Accounting** | **`makasar@aprindo.co.id`** | 26.411 | 4.974 | 1.058 | 2022–2026 | Akun generik/cabang (`makasar@`) digunakan untuk transaksi kantor pusat & penghapusan massal. |
| **BOMBOM** | `sales1@aprindo.co.id` | 1.934 | 223 | 2 | 2025–2026 | Akun fungsi/sales yang dipakai dengan nama panggilan. |
| **M RONI SUBEKTI** | `sales4@aprindo.co.id` | 760 | 130 | 4 | 2025–2026 | Email generik bernomor (`sales4@`). |
| **finance** | `finance@aprindo.co.id` | 2.048 | 1.512 | 225 | 2022–2026 | Akun generik berkekuatan **Super user**. |
| **Admin** | `admin@aprindo.co.id` | 1.746 | 1.611 | 60 | 2022–2026 | Akun generik; **tidak tercantum** pada daftar grup akses cetak 22 Des 2026. |

*(Catatan: akun `Wati`, `Miranda`, `Garnadi Tandjo`, `Silvester Endy`, `Hardi Wigianto` memiliki email yang sesuai dengan namanya. Seluruh ketidaksesuaian nama vs email di atas perlu dikonfirmasi kepada manajemen/IT mengenai siapa pemegang riil masing-masing kredensial guna memastikan akuntabilitas.)* `[PERLU KONFIRMASI]`

### 5.2 Aktivitas Akhir Pekan (Sabtu/Minggu) vs `Pembatasan Akses` `[TERVERIFIKASI]`
Berdasarkan `daftar_akses_grup_ptanugerahprima_261222144757.txt` (tercetak 22 Des 2026), **seluruh 8 grup akses** dibatasi hanya pada hari **Senin–Jumat** (sebagian bahkan hanya pukul 00.00–12.00). Namun, log aktivitas mencatat:
- **Total aktivitas Sabtu/Minggu (2022–2026): 18.720 *record*** (`Buat`: 12.803, `Ubah`: **5.828**, `Hapus`: **89**).
- Distribusi per tahun: 2022 = 3.631 | 2023 = 3.167 | 2024 = 3.117 | 2025 = 3.883 | **2026 = 4.922**.
- Pengguna dengan `Ubah`/`Hapus` akhir pekan terbanyak: `Lastri Accounting` (1.779), `Miranda` (1.762), `Desyana Ayu Wulandari` (845), `Wati` (758), `Accounting` (426), `finance` (190).

*(Perlu dikonfirmasi apakah pembatasan hari Senin–Jumat baru diberlakukan mendekati 22 Des 2026 atau terdapat celah pengaturan sistem/jam kerja lembur resmi.)* `[PERLU KONFIRMASI]`

### 5.3 Temuan Pemisahan Tugas (*Segregation of Duties*) pada Matriks Akses `[TERVERIFIKASI]`
*(Sumber: `daftar_akses_grup_ptanugerahprima_261222144757.txt`)*
- **`Sales Dept` & `Sales Operator`:** Memiliki hak `Buat/Ubah/Hapus` pada `Penyesuaian Harga/Diskon`, serta `Mengubah Diskon Jual = YA` dan `Mengubah Diskon Faktur = YA`.
- **`Warehouse and Delivery` (`Wati`):** Memiliki hak `Buat/Ubah/Hapus` pada `Penyesuaian Harga/Diskon`, `Mengubah Diskon Jual/Faktur = YA`, dan `Dapat Mengubah Tanggal Faktur/Penerimaan/Retur Penjualan = YA` — melampaui fungsi logistik/pengiriman.
- **`Accounting` & `Super user` (`finance`):** Memiliki hak `Mengubah/Menghapus transaksi yang sudah memiliki e-Faktur = YA`.
- **`Finance` (`Garnadi Tandjo`, `Lastri Accounting`):** Pada cetak 22 Des 2026 tercatat `Ubah = TIDAK` untuk `Penerimaan Penjualan` dan `Jurnal Umum`, namun di log 2022–2026 `Lastri Accounting` melakukan **20.564 tindakan `Ubah`** — menandakan hak akses grup diubah setelah periode transaksi atau pengguna berada pada grup lain. `[PERLU KONFIRMASI]`

### 5.4 Pola Alamat IP (2023–2026) `[TERVERIFIKASI]`
*(Catatan: kolom `Alamat IP` pada log tahun **2022 seluruhnya kosong**; pencatatan IP dimulai pada akhir 2023.)*
- Beberapa akun kantor pusat berbagi IP dominan yang sama (wajar jika menggunakan 1 jaringan/Wi-Fi kantor dengan IP dinamis): **`182.253.135.76`** dan **`182.253.245.18`** digunakan bersama oleh `Wati`, `Lastri Accounting`, `Miranda`, dan `Accounting`.
- Akun **`Admin`** (1.394) dan **`finance`** (249) serta **`Garnadi Tandjo`** (69) berbagi IP dominan **`103.234.255.27`** (kemungkinan jaringan/lokasi kantor berbeda atau ISP statis khusus manajemen/admin). `[INDIKASI/HIPOTESIS]`
- Akun sales lapangan memiliki ratusan IP unik dinamis seluler (`BOMBOM`: 648 IP, `Sales 2`: 448 IP, `M RONI SUBEKTI`: 352 IP, `Sales 3`: 309 IP).

---

## 6. Korelasi dengan Anomali Laba/Rugi (`KKP-TAHAP1-01`)

| Periode / Anomali L/R (`KKP-TAHAP1-01`) | Temuan Terkait di Log Aktifitas Accurate | Status Bukti |
| :--- | :--- | :--- |
| **Apr–Mei 2022** (`Beban Operasional Lainnya` debit Rp 274,95 jt & pembalik Rp -275 jt; `Retur Penjualan` non-KIP Rp -220 jt) | Ditemukan **72 *record*** pada modul `Retur Penjualan` (semua tindakan) dan `Jurnal Umum` (`Ubah`/`Hapus`). Termasuk rangkaian `Ubah` massal oleh `Accounting` pada 11–13 Apr 2022 terhadap **≥ 15 `Jurnal Umum` ber-seri 2020–2021** yang bertanggal transaksi `30 Apr 2022` (antara lain `JV/10/2021/01953` yang diedit **17x**, `JV/11/2021/01983`, `JV/10/2021/01948`). Di sisi retur, terdapat 20 aktivitas `Retur Penjualan` Apr–Mei 2022 (`SRT/04/2022/00001`–`00004`, `SRT/05/2022/00001`–`00012`, `DFT.00346`, `DFT.00357`). | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| **Agt 2022** (`Inventory Adjustment` Rp -84,88 jt) | Ditemukan **11 *record* `Penyesuaian Persediaan`** pada Agt 2022: `DFT.00379` (dibuat & diubah 3x), `IA/08/2022/00001` s/d `00004`, dan `IA-Mksr/08/2022/00001`, hampir seluruhnya dilakukan oleh **`Garnadi Tandjo`** (1–4 Agt 2022) dan 1 kali diubah oleh `Lastri Accounting` (5 Agt 2022). | `[TERVERIFIKASI]` *(metadata)* |
| **Feb 2023** (`Retur Penjualan` non-KIP Rp -424,10 jt) | Ditemukan **19 *record* `Retur Penjualan`** bertanggal Feb 2023 (`SRT/02/2023/00001` s/d `00012`, `DFT.00519`, `00520`, `00526`, `00530`). Perlu diperhatikan: `SRT/02/2023/00006` (10 Feb 2023) **dihapus** oleh `Admin` pada 07 Mar 2023, dan pada hari yang sama `SRT/02/2023/00012` (10 Feb 2023) **dibuat lalu diubah 2x** oleh `Desyana Ayu Wulandari`. | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| **2025 & Jan–Nov 2026** (Penjualan non-KIP turun ke Rp 0; lonjakan `Pendapatan Lain-Lain` 2025; GPM 2026 turun ke 4,90%) | Volume aktivitas `Jurnal Umum` melonjak dari **109 (2024)** → **310 (2025)** → **941 (2026)** (+763% vs 2024!). Aktivitas `Penyesuaian Harga/Diskon` melonjak dari **26 (2024)** → **35 (2025)** → **90 (2026)**. `Penerimaan Penjualan` juga melonjak dari **4.124 (2024)** → **4.130 (2025)** → **5.774 (2026)**. Selain itu, terjadi **gelombang `Ubah`/`Hapus` historis pada Sep–Okt 2026** (lihat Bagian 2.3 & 3.2). | `[TERVERIFIKASI]` *(tren log)* / `[PERLU KONFIRMASI]` *(dampak nominal)* |

---

## 7. Daftar Prioritas Pengecekan Manual di Accurate Web

Karena laporan *Daftar Log Aktifitas* tidak menampilkan nilai nominal dan perubahan *before vs after*, berikut **nomor referensi paling berisiko** yang disarankan untuk dibuka terlebih dahulu di Accurate Web (urut berdasarkan tingkat risiko):

### A. Prioritas 1 — Siklus Penerimaan Penjualan (Pola Edit Ekstrem & Pergeseran Tanggal)
1. **`102001.2023.08.00004`** — `Ubah` **25x** dalam 20 hari (`Lastri Accounting`, `Accounting`).
2. **`102001.2023.10.00009`** — `Ubah` **20x** dalam 67 hari (`Lastri Accounting`).
3. **`102001.2025.07.00020`**, **`00063`**, **`00016`**, **`00065`**, **`00030`**, **`00135`** — Nomor seri **Jul 2025**, namun bertanggal transaksi **01 Nov 2025**, diedit **12–18x** hingga **Sep–Nov 2026**.
4. **`102001.2024.01.00338`** — `Ubah` **17x**, jeda **987 hari** (sampai 10 Okt 2026).
5. **`102001.2023.01.00002`**, **`102001.2023.10.00276`**, **`102001.2023.10.00131`** — `Ubah` **13–16x**, jeda **1.089–1.306 hari** (sampai Jul–Okt 2026).
6. **`102001.2021.07.00343`** & **`100001.2021.08.00097`** — Dihapus pada **Okt 2026** (jeda ~5 tahun).

### B. Prioritas 2 — Faktur Penjualan (`Ubah` Berulang & Hapus–Buat Ulang)
1. **`INV/06/2023/00334`** (`Ubah` **18x**), **`INV/06/2023/00062`** (`Ubah` **17x**), **`INV/10/2023/00139`** (`Ubah` **16x**, jeda **1.087 hari** s/d 30 Sep 2026).
2. **`INV/09/2023/00016`** (`Ubah` **14x**, jeda 564 hari) & **`INV/11/2025/00222`** (`Ubah` **13x**).
3. **`INV-Mksr/01/2022/00004`** & **`INV-Mksr/01/2022/00006`** — Satu-satunya `Faktur Penjualan` yang dihapus (`Hapus` → `Buat` ulang pada hari yang sama oleh `Accounting`).

### C. Prioritas 3 — Jurnal Umum, Retur Penjualan & Penyesuaian Persediaan (Korelasi L/R)
1. **`JV/10/2021/01953`** (Tgl Trx: 30 Apr 2022, `Ubah` **17x**) & **`JV/04/2022/01177`** (19 Apr 2022, `Ubah` 25 Okt 2022) — cek kaitan dengan `Beban Operasional Lainnya` Rp 274,95 jt / Rp -275 jt.
2. **`JV/10/2023/01530`** (`Ubah` **12x** di Okt 2026, jeda **1.123 hari**) & **`JV/01/2026/00677`** (seri 2026 bertanggal **28 Feb 2021**, dihapus 02 Okt 2026).
3. **`JV/11/2020/00064`**, **`JV/11/2020/00065`**, **`JV/11/2020/00067`** — Transaksi 2020 yang diubah/dihapus pada **Sep–Okt 2026** (jeda > 2.100 hari).
4. **`IA/08/2022/00001` s/d `00004`**, **`IA-Mksr/08/2022/00001`**, dan **`DFT.00379`** — verifikasi nilai dan alasan `Inventory Adjustment` Agt 2022 (Rp -84,88 jt).
5. **`SRT/02/2023/00006`** (dihapus 07 Mar 2023) & **`SRT/02/2023/00012`** (dibuat & diubah 2x pada 07 Mar 2023), serta **`SRT/05/2022/00001` s/d `00012`** — verifikasi mana yang membentuk saldo `Retur Penjualan` non-KIP Rp -220 jt (Mei 2022) dan Rp -424,10 jt (Feb 2023).
6. **`SRT/11/2022/00014` s/d `00021`** — 8 retur bertanggal 01 Des 2022 yang seluruhnya dihapus massal oleh `Admin` pada 01 Feb 2023.

---

> **Langkah Lanjutan yang Direkomendasikan:**
> 1. Buka nomor referensi Prioritas 1–3 di Accurate Web (tab *Riwayat / Log*) atau tarik **Buku Besar / Rincian Jurnal** untuk periode Apr–Mei 2022, Agt 2022, Feb 2023, serta Sep–Okt 2026 guna mengetahui nilai nominal *before vs after*.
> 2. Lakukan konfirmasi tertulis kepada manajemen/IT terkait pemegang riil akun email (`lastri@`, `yenyen@`, `makasar@`, `admin@`, `finance@`) serta alasan pembersihan/perubahan transaksi lama pada Sep–Okt 2026.
> 3. Rekonsiliasikan transaksi `Penerimaan Penjualan` dan `Faktur Penjualan` berfrekuensi edit tinggi dengan mutasi rekening koran perusahaan untuk menguji indikasi selisih ± Rp400 juta (`kronologi.md`).
