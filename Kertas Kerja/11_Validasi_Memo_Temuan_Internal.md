# Kertas Kerja Pemeriksaan — Validasi Silang Memo Temuan Awal Internal (4 Des 2026)

- **Kode KKP:** `KKP-TAHAP2-11`
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Dokumen yang Divalidasi:** [Memo Temuan Awal Piutang Usaha dan Potongan Penjualan - Aprindo - 4 Des 2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Dokumen%20Pendukung/Memo%20Temuan%20Awal%20Piutang%20Usaha%20dan%20Potongan%20Penjualan%20-%20Aprindo%20-%204%20Des%202026.md) *(dari Derrick, Komisaris PT Anugerah Prima Indojaya, 4 Desember 2026)*
- **Sumber Pembanding Primer & KKP:**
  - Raw Log Aktivitas Accurate 2020–2026 (`data accurate/log aktifitas/*.txt`, **225.794 *record***, 23 Nov 2020 – 22 Des 2026)
  - `data accurate/daftar_akses_grup_ptanugerahprima_261222144757.txt` & `daftar_karyawan_ptanugerahprima_261222144855.txt` (tercetak 22 Des 2026)
  - [01_Penelaahan_Laba_Rugi_2020-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md) (`KKP-TAHAP1-01`)
  - [03_Analisis_Log_Aktifitas_2020-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/03_Analisis_Log_Aktifitas_2020-2026.md) (`KKP-TAHAP2-03`)
  - [04_Pemeriksaan_Faktur_Penjualan_Tahunan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md) (`KKP-TAHAP2-FP`)
  - [05_Daftar_Faktur_Gap_2021-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/05_Daftar_Faktur_Gap_2021-2026.md) (`KKP-TAHAP2-FP-GAP`)
  - [07_Rincian_Anomali_Faktur_Penjualan_2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/07_Rincian_Anomali_Faktur_Penjualan_2026.md) (`KKP-TAHAP2-07`)
  - [10_Catatan_Kertas_Kerja.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/10_Catatan_Kertas_Kerja.md) (`KKP-CATATAN-01` — RAHASIA)
  - Lampiran CSV `Log_Hapus_Prioritas_2020-2026.csv`, `Log_Late_Edit_Backdate_90Hari_2020-2026.csv`, `Log_Edit_Berulang_2020-2026.csv`
- **Batasan Pengujian:** Validasi ini dilakukan hanya atas file berbasis teks/terstruktur (`.md`, `.txt`, `.csv`) tanpa membaca langsung file `.xlsx`/`.pdf`. Pengujian **nominal Rupiah** atas estimasi Memo (**Rp 422,8 juta** "Tidak wajar" dan **± Rp 215,5 juta** "Perlu dicek") **belum dapat dilaksanakan** karena Histori Buku Besar, Rincian Penerimaan Penjualan, Histori Piutang, Rekening Koran bank (BCA/BRI), dan dokumen klaim pemasaran belum tersedia di workspace.

---

## 1. Tujuan, Prosedur & Simpulan Sementara

- **Tujuan:** Menguji tingkat validitas dan kelengkapan klaim dalam *Memo Temuan Awal* (4 Des 2026) secara independen terhadap data mentah Log Aktivitas Accurate serta kertas kerja audit yang telah disusun.
- **Prosedur:**
  1. Mem-parsing ulang seluruh 7 file `.txt` raw Log Aktivitas Accurate (2020–2026) termasuk penggabungan baris *wrap* nomor referensi `102001.YYYY.MM.NNNNN`.
  2. Membandingkan statistik agregat perubahan 29 Sep – 21 Okt 2026, penghapusan sejak Jun 2025, perubahan 12–13 Mar 2025, dan input penerimaan 2026.
  3. Menelusuri riwayat lengkap seluruh nomor bukti spesifik yang disebut dalam Memo (`102001.*` dan `INV/*`).
  4. Mencocokkan 7 pelanggan prioritas Lampiran C #5 Memo terhadap daftar faktur gap `KKP 05`.
  5. Mengidentifikasi ketidaksesuaian, celah cakupan data, bias identitas akun, serta temuan tambahan dari sisi audit independen.
- **Simpulan Sementara:**
  - **Validitas Metadata & Pola Sistem: TINGGI (`[TERVERIFIKASI]` metadata).** Seluruh 8 kasus spesifik dan tren konsentrasi akun dalam Memo cocok dengan raw Log Aktivitas Accurate hingga nomor bukti dan tanggal kejadian.
  - **Validitas Nominal (Rp 422,8 juta + ± Rp 215,5 juta): `[PERLU KONFIRMASI]`.** Belum dapat diuji ulang (*re-performed*) sebelum data Buku Besar, Rincian Penerimaan Penjualan, Rekening Koran, dan klaim pemasaran diterima.
  - **Celah Kritis Ditemukan:** (1) Kejanggalan faktur `Rp 124.146.000` (`INV/06/2021/00491` vs `INV/05/2021/00238`), (2) klaster *backdate* tambahan `102001.2024.01.00346` s.d. `00351` pada 29 Sep – 10 Okt 2026, (3) lonjakan perubahan non-`Penerimaan Penjualan` (terutama `Jurnal Umum` & `Pembayaran`), (4) input baru 496 bukti oleh `Accounting` pasca *cut-off* Memo (10 Nov 2026), serta (5) risiko identitas akun (*shared account* `lastri@`/`yenyen@`).

---

## 2. Uji Silang Kuantitatif: Klaim Memo vs. Raw Log Accurate (2020–2026)

| No | Klaim dalam Memo (4 Des 2026) | Hasil Pengujian Independen pada Raw Log Accurate | Status & Penilaian |
| :-: | :--- | :--- | :--- |
| 1 | Sumber Daftar Log Aktivitas: **Jan 2022 – 10 Nov 2026** *(Bag. 4)* | Log di workspace mencakup **23 Nov 2020 – 22 Des 2026** (225.794 *record*), termasuk **44.951 *record*** periode 2020–2021 & **4.003 *record*** pasca 10 Nov 2026. | `[TERVERIFIKASI]` — **Cakupan audit kita lebih luas** |
| 2 | **29 Sep – 21 Okt 2026:** **362** penerimaan (Tgl Trx 2021–2025): **333** Ubah, **22** Hapus, **18** Buat baru *(Bag. 6.3.3)* | `Penerimaan Penjualan` (Tgl Trx 2021–2025): **355 ref unik** (558 baris; 365 pasangan `ref`–`tindakan`): **327** ref unik `Ubah` (520 baris), **22** ref unik `Hapus` (22 baris), **16** ref unik `Buat` (16 baris). | `[TERVERIFIKASI]` — **Valid** *(selisih minor 7 ref / beda filter modul)* |
| 3 | Konsentrasi 1 akun pengguna pada perubahan **29 Sep – 21 Okt 2026**: **280 dari 286** bukti *(Bag. 6.5.1)* | Pada **355 ref unik** `Penerimaan Penjualan` (2021–2025): **349 ref unik (98,3%)** dilakukan oleh **`Lastri Accounting` (`yenyen@aprindo.co.id`)**; `finance` = 4 ref; `Accounting` = 4 ref. *(Memo tidak menyebut nama akun.)* | `[TERVERIFIKASI]` — **Valid & lebih spesifik** |
| 4 | **128 penghapusan** penerimaan sejak Jun 2025; **110** oleh 1 akun yang sama *(Bag. 6.3.3 & 6.5.1)* | s/d **10 Nov 2026:** **126** `Hapus` (`Lastri Accounting`: **108**, `Accounting`: 15, `finance`: 3). s/d **22 Des 2026:** **128** `Hapus` (`Lastri Accounting`: **108**, `Accounting`: 17, `finance`: 3). | `[TERVERIFIKASI]` — **Valid** *(selisih 2)* |
| 5 | **44 penerimaan** bertanggal `≤ 2023` diubah **12–13 Mar 2025** oleh akun yang sama *(Bag. 6.5.1)* | `Penerimaan Penjualan` Tgl Trx `≤ 2023` pada 12–13 Mar 2025: **43 ref unik** (64 baris: 63 `Ubah`, 1 `Hapus`) — **100% (43/43) oleh `Lastri Accounting`**. | `[TERVERIFIKASI]` — **Valid** *(selisih 1 ref)* |
| 6 | Input **2026:** **2.125 dari 2.131** penerimaan oleh akun yang sama *(Bag. 6.5.2)* | s/d **10 Nov 2026** (Tgl Trx 2026): **2.099 dari 2.178 (96,4%)** oleh `Lastri Accounting` (`Accounting`: 79). **Pasca 10 Nov – 22 Des 2026:** `Accounting` (`makasar@aprindo.co.id`) menginput **496 bukti baru** (`Lastri Accounting`: 88). | `[TERVERIFIKASI]` — **Valid s/d cut-off Memo** |

---

## 3. Uji Silang 8 Nomor Bukti Spesifik dalam Memo (`[TERVERIFIKASI]` metadata)

*(Catatan: seluruh aktivitas 2025–2026 di bawah ini tercatat pada akun **`Lastri Accounting` / `yenyen@aprindo.co.id`**. Kepemilikan riil akun tetap berstatus `[PERLU KONFIRMASI]` sesuai Bagian 5.2.)*

| No. Bukti & Pelanggan (Memo) | Klaim Memo | Fakta Raw Log Accurate (2020–2026) | Temuan Tambahan Audit |
| :--- | :--- | :--- | :--- |
| **`102001.2025.02.00217`** *(KALAWATU PRIMA)* | Seri Feb 2025, Tgl Trx `2 Des 2023` *(Bag. 6.2.1 & 6.4.1)* | `Buat` **`13 Mar 2025`** (Tgl Trx awal **`01 Feb 2025`**, IP `180.243.12.59`); lalu `Ubah` **`28 Jul 2026` (2×)** (IP `182.253.135.76`) & **`26 Sep 2026`** (IP `182.253.135.73`) dengan Tgl Trx **`02 Des 2023`**. | Memo belum menyoroti bahwa tanggal awal adalah `01 Feb 2025` dan baru dimundurkan ke `02 Des 2023` antara Mar 2025 – Jul 2026. |
| **`102001.2023.06.00133`** *(Makmur Stationary Bogor)* | Tambahan kredit `430001` Rp 135 jt pada Okt 2026 *(Bag. 6.3.2)* | `Buat` `17 Jun 2023` (`Accounting`, IP kosong); `Ubah` **`08 Okt 2026`** (IP `140.213.2.243`) & **`10 Okt 2026`** (IP `182.253.135.65`). | Jeda edit mencapai **1.213 hari**. Nominal +Rp 135 jt menunggu Buku Besar `[PERLU KONFIRMASI]`. |
| **`102001.2023.09.00282`** *(Aneka Baru)* | Diubah `14 Agt 2026`: `25 Sep` → `10 Agt 2023` *(Bag. 6.4.2)* | 3× `Ubah` Okt 2023 (`25 Sep 2023`); **`14 Agt 2026`** berubah ke **`10 Agt 2023`** (IP `182.253.135.76`); lalu 4× `Ubah` lanjutan: `30 Sep`, `02 Okt`, `05 Okt`, `09 Okt 2026`. | Masuk daftar edit berulang (**8 baris log pasca buat**) dan multi-IP (`182.253.x.x`, `140.213.11.246`, `112.215.65.94`). |
| **`102001.2023.10.00276`** *(Aneka Baru)* | Diubah `14 Agt 2026`: `13 Okt` → `15 Sep 2023` *(Bag. 6.4.2)* | `Buat` `28 Okt 2023` (`13 Okt 2023`); 11× `Ubah` Nov 2023 – Mar 2025 (termasuk **4× pada `13 Mar 2025`**!); **`14 Agt 2026`** berubah ke **`15 Sep 2023`**; lalu `30 Sep` (2×) & `05 Okt` (2×). | Total **16× `Ubah`** (Top 8 di `Log_Edit_Berulang_2020-2026.csv`, jeda **1.116 hari**). |
| **`102001.2023.10.00403`** *(Toko Maju Jaya Lestari)* | Dibuat `30 Sep 2026` (pindah uang `13 Okt 2023`) *(Bag. 6.4.2)* | `Buat` **`30 Sep 2026`**, Tgl Trx **`13 Okt 2023`** (jeda **1.083 hari**), IP `182.253.135.69`. | Cocok 100% dengan tanggal & IP yang sama dengan edit `00282` dan `00276` pada `30 Sep 2026`. |
| **`102001.2024.01.00169`** *(Makmur Stationary Bogor)* | Dihapus `29 Sep 2026` *(Bag. 6.7.2)* | `Buat` `24 Jan 2024` (`18 Jan 2024`, IP `182.253.245.2`); `Ubah` & `Hapus` **`29 Sep 2026`** (jeda **985 hari**), IP **`140.213.2.67`**. | Cocok 100% *(baris 608 `Log_Hapus_Prioritas_2020-2026.csv`)*. |
| **`102001.2024.01.00345`** *(Timur Sejahtera)* | Dibuat ulang `29 Sep 2026` (`18 Jan 2024`) *(Bag. 6.7.2)* | `Buat` **`29 Sep 2026`** di modul **`Penerimaan`** (bukan `Penerimaan Penjualan`), Tgl Trx **`18 Jan 2024`**, IP **`140.213.2.67`**. | **IP dan tanggal identik** dengan penghapusan `00169` — sekaligus terungkap **klaster `00346`–`00351`** (lihat Bagian 4). |
| **`102001.2025.11.00004`** *(Nusantara Grosir ATK)* | Diskon pelunasan cepat umur 49 hari *(Bag. 6.6.1)* | `Buat` `26 Nov 2025` (`04 Nov 2025`, IP `182.253.245.18`); **`Ubah` `09 Okt 2026`** (jeda **339 hari**, IP `112.215.65.94`). | Memo belum menyebut bukti ini ikut diubah pada `09 Okt 2026` (IP sama dengan edit `00282` pada `09 Okt 2026`). |

---

## 4. Temuan Baru dari Penelusuran Silang: Klaster `102001.2024.01.00345` s.d. `00351` (`[TERVERIFIKASI]` metadata)

Di sekitar `102001.2024.01.00345`, raw log 2026 mengungkap **6 bukti berurutan lain (`00346` s.d. `00351`)** yang seluruhnya dibuat *backdate* ke Januari 2024 pada rentang **29 Sep – 10 Okt 2026** oleh **`Lastri Accounting` (`yenyen@aprindo.co.id`)**:

| No. Bukti | Tgl Log | Tgl Transaksi | Tindakan | Tipe Transaksi | Alamat IP | Catatan Anomali |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `102001.2024.01.00345` | `29 Sep 2026` | `18 Jan 2024` | `Buat` | `Penerimaan` | `140.213.2.67` | Disebut Memo (Timur Sejahtera) |
| **`102001.2024.01.00346`** | `29 Sep 2026` | `18 Jan 2024` | `Buat` | `Penerimaan` | `140.213.2.67` | **Tidak disebut Memo** |
| **`102001.2024.01.00346`** | `01 Okt 2026` | **`09 Jan 2026`** → **`12 Feb 2024`** | `Ubah` (2×) | `Penerimaan` | `140.213.0.221` | **Tgl Trx loncat ke 2026 lalu balik ke Feb 2024!** `[INDIKASI/HIPOTESIS]` |
| **`102001.2024.01.00347`** | `30 Sep 2026` | `03 Jan 2024` | `Buat` | `Penerimaan Penjualan` | `140.213.2.67` | **Tidak disebut Memo** |
| **`102001.2024.01.00348`** | `01 Okt 2026` | `16 Jan 2024` | `Buat` | `Penerimaan` | `140.213.0.221` | **Tidak disebut Memo** |
| **`102001.2024.01.00349`** | `01 Okt 2026` | `02 Jan 2024` | `Buat` | `Penerimaan` | `140.213.0.221` | **Tidak disebut Memo** |
| **`102001.2024.01.00350`** | `01 Okt 2026` | `18 Jan 2024` | `Buat` | `Penerimaan Penjualan` | `140.213.0.221` | **Tidak disebut Memo** |
| **`102001.2024.01.00351`** | `10 Okt 2026` | `16 Jan 2024` | `Buat` | `Penerimaan Penjualan` | `110.138.188.161` | **Tidak disebut Memo** |

*(Wajib dibuka satu per satu di tab **Riwayat / Audit Trail** Accurate Web — lihat `ACC-21` pada `09_Pertanyaan_Sistem_Accurate.md`.)*

---

## 5. Kejanggalan, Celah Cakupan & Korelasi Pelanggan Prioritas

### 5.1 Kejanggalan Faktur `Rp 124.146.000` (`INV/06/2021/00491` vs `INV/05/2021/00238`) `[PERLU KONFIRMASI]`
- **Memo (Bag. 9.1.a)** menyebut faktur terbesar yang tidak muncul di laporan penjualan pemasaran adalah **`INV/06/2021/00491`** atas nama **PT Mediagram Mitra Solusi** senilai **Rp 124.146.000**.
- **`KKP 04` (Tahun 2021)** & **`KKP 05` (baris 542)** mencatat nominal **persis sama `Rp 124.146.000,00`** (`Status: Lunas`, `Pembayaran: Rp 0,00`, Gap penuh) pada **`INV/05/2021/00238`** atas nama **`Median Toko`** tanggal **`2021-05-28`**.
- **Verifikasi Raw Log 2021:** Kedua nomor faktur benar-benar ada dan dibuat oleh `Desyana Ayu Wulandari` (`lastri@aprindo.co.id`):
  - `INV/05/2021/00238` — Tgl Trx `28 Mei 2021`, `Buat` `14 Jun 2021`
  - `INV/06/2021/00491` — Tgl Trx `28 Jun 2021`, `Buat` `07 Jul 2021`
- **Tindak Lanjut:** Wajib dikonfirmasi apakah ini salah tulis nomor/nama pada Memo atau **dua faktur berbeda bernilai identik (indikasi penggantian/duplikasi faktur)** — ditambahkan pada `KEU-25` dan `ACC-22`.

### 5.2 Risiko Bias Identitas Akun (*Shared Account* & Perubahan Hak Akses) `[TERVERIFIKASI]` metadata / `[PERLU KONFIRMASI]`
- Memo menyebut *"satu akun pengguna yang sama"* tanpa mencantumkan nama/email maupun risiko pemakaian bersama.
- Berdasarkan `KKP 03` Bagian 5.1 & 5.3 dan `KKP-CATATAN-01`:
  - `Lastri Accounting` terdaftar menggunakan email **`yenyen@aprindo.co.id`** (`Yenyen` = `E-0001` di `Daftar Karyawan`).
  - `Desyana Ayu Wulandari` terdaftar menggunakan email **`lastri@aprindo.co.id`**.
  - Pada cetak `daftar_akses_grup` (`22 Des 2026`), grup `Finance` (`Lastri Accounting`) tercatat `Ubah = TIDAK` untuk `Penerimaan Penjualan` & `Jurnal Umum`, padahal sepanjang 2020–2026 akun tersebut melakukan **22.964 tindakan `Ubah`**.
- **Implikasi:** Sebelum menisbatkan transaksi pada Bagian 2–4 ke individu tertentu, tim audit **wajib** mengonfirmasi kepemilikan riil kredensial serta riwayat perubahan hak akses grup (`ACC-02` & `ACC-04`).

### 5.3 Cakupan Transaksi Non-`Penerimaan Penjualan` pada 29 Sep – 21 Okt 2026 `[TERVERIFIKASI]`
Memo fokus pada `Penerimaan Penjualan`, padahal pada rentang tanggal log yang sama (29 Sep – 21 Okt 2026, Tgl Trx 2020–2025) log kita juga menangkap perubahan signifikan pada modul lain:
- **`Jurnal Umum`:** **283 baris** (**210** ref unik)
- **`Pembayaran`:** **117 baris** (**111** ref unik)
- **`Penerimaan`:** **50 baris** (**28** ref unik — termasuk `00345`, `00346`, `00348`, `00349`)
- **`Pembayaran Pembelian`:** 15 baris (14 ref), **`Aset Tetap`:** 14 baris (7 ref), **`Penyesuaian Persediaan`:** 8 baris (2 ref), **`Retur Pembelian`:** 8 baris (7 ref), **`Faktur Penjualan`:** 5 baris (2 ref).

### 5.4 Korelasi 7 Pelanggan Prioritas Memo terhadap `KKP 05` (Daftar Faktur Gap) `[TERVERIFIKASI]`
Seluruh 7 pelanggan yang disebut Memo (Lampiran C #5) juga muncul pada `05_Daftar_Faktur_Gap_2021-2026.md` dengan total **19 faktur gap `Lunas` (`Total > Pembayaran`)**:

| Pelanggan (Lampiran C #5 Memo) | Jumlah Faktur Gap di `KKP 05` | Contoh Faktur Gap Terbesar |
| :--- | :---: | :--- |
| `Makmur Stationary (Bogor)` | 5 | `INV/08/2024/00513` (Gap `Rp 5.784.075,00`) & `INV/01/2024/00408` (`Rp 525.825,00`) |
| `KALAWATU PRIMA` | 5 | `INV/05/2025/00360` (Gap `Rp 9.340.875,00`) & `INV/02/2022/00342` (`Rp 2.019.937,50`) |
| `Toko Maju Jaya Lestari` | 5 | `INV/08/2022/00272` (Gap `Rp 1.759.500,00`) & `INV/07/2025/00428` (`Rp 999.000,00`) |
| `Toko Talago` | 1 | `INV/07/2023/00456` (Gap `Rp 2.041.200,00`) |
| `Nusantara Kertas (Depok)` | 1 | `INV/12/2021/00079` (Gap `Rp 1.366.875,00`) |
| `TIMUR SEJAHTERA` | 1 | `INV/10/2021/00244` (Gap `Rp 1.207.500,00`) |
| `Aneka Baru` | 1 | `INV/05/2024/00087` (Gap `Rp 617.625,00`) |

### 5.5 Temuan Kertas Kerja Audit yang Tidak Tercakup dalam Memo
1. **Pengurang Header Faktur (`SubTotal − Total`) Rp 4,16 Miliar** sejak April 2023 (`Sales 3` tertinggi: `6,60%` di 2025 & `5,49%` di 2026) *(KKP 04)*.
2. **Gap `Total − (Pembayaran + Piutang)` Rp 2,82 Miliar** (725 faktur; sisa `± Rp 2,10 M` di luar 2 retur besar KIP) *(KKP 04 & 05)*.
3. **Anomali Faktur 2026 (`KKP 07`):** 5 pasang faktur ganda identik (**Rp 31,42 jt**), 84 kelompok baris barang identik (**Rp 164,12 jt**, terbesar `INV/10/2026/00163` `KALAWATU PRIMA` Rp 111,62 jt), serta **Piutang *overdue* Rp 9,56 M** (2026) + **Rp 246,61 jt** (2025, termasuk `KALAWATU PRIMA` Rp 175,93 jt menunggak 311–397 hari).
4. **Aktivitas Akhir Pekan:** **22.261 *record*** (6.230 `Ubah`, 106 `Hapus`) padahal seluruh grup akses dibatasi Senin–Jumat *(KKP 03)*.

---

## 6. Tindak Lanjut
1. Pertanyaan verifikasi atas klaster **`102001.2024.01.00345`–`00351`** dan kejanggalan **`INV/05/2021/00238` vs `INV/06/2021/00491`** telah ditambahkan ke `09_Pertanyaan_Sistem_Accurate.md` (`ACC-21`, `ACC-22`) dan `08_Pertanyaan_Audit_Keuangan.md` (`KEU-25`).
2. Permintaan data lanjutan (Histori Buku Besar, Rincian Penerimaan Penjualan, Histori Piutang, Rekening Koran, dan dokumen klaim pemasaran) ditunda sementara sesuai arahan user, namun wajib diperoleh sebelum mengunci angka selisih/kerugian (**Tahap 4**).
