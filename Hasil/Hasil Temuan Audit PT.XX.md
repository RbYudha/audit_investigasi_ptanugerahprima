# [DRAFT] HASIL TEMUAN AUDIT INVESTIGASI — PT. XX (PT Anugerah Prima Indojaya)

> [!WARNING]
> **STATUS DOKUMEN: DRAF KERJA (*WORKING DRAFT*) — BELUM FINAL**  
> Dokumen ini merupakan draf awal **Hasil Temuan Audit Investigasi** yang disusun berdasarkan kertas kerja pemeriksaan yang telah selesai sampai dengan **Tahap 2–3 (Penelaahan Laba/Rugi, Log Aktivitas Accurate, Rincian Faktur Penjualan, Anomali Faktur 2026, dan Validasi Silang Memo Temuan Internal)**.  
> **Angka selisih dan potensi kerugian perusahaan BELUM DIKUNCI** karena dokumen primer lintas siklus (Histori Buku Besar, Rincian Penerimaan Penjualan, Histori Piutang, Rekening Koran bank asli, dokumen klaim pemasaran, bukti fisik retur/pengiriman, dan balasan konfirmasi pelanggan) serta **tahap validasi wawancara klarifikasi (Tahap 5)** belum dilaksanakan.  
> *(Nama file menggunakan penanda `PT.XX` sesuai permintaan penyusunan draf; dapat diganti menjadi `Laporan Audit PT. Anugerah Prima` saat finalisasi di folder `Hasil/`.)*

| Informasi Dokumen | Keterangan |
| :--- | :--- |
| **Nomor Dokumen** | `[DRAFT]` / HTAI-API / XII / 2026 |
| **Sifat Dokumen** | **RAHASIA (*CONFIDENTIAL*)** — Hanya untuk Review Internal Tim Audit & Manajemen Pemberi Tugas |
| **Objek Pemeriksaan** | PT. XX / PT Anugerah Prima Indojaya *(sesuai ruang lingkup penugasan)* |
| **Periode Data Diuji** | 2020–2026 *(cut-off pengujian jatuh tempo faktur: 23 Desember 2026; log aktivitas s.d. 22 Desember 2026)* |
| **Tanggal Penyusunan Draf** | 28 Desember 2026 |
| **Pendekatan Pemeriksaan** | Audit Investigasi internal/korporasi (pengungkapan fakta, kepatuhan SOP, rekonsiliasi data, dan perbaikan *internal control*; **bukan** penetapan kesalahan hukum pidana/litigasi) |
| **Status Label Bukti** | Lihat panduan legenda status bukti di bawah ini |

### Legenda Label Status Bukti

- **`[TERVERIFIKASI]`** — Angka, saldo, atau metadata sistem yang didukung langsung oleh file sumber yang tersedia di workspace dan telah diolah/direkonsiliasi secara internal.
- **`[INDIKASI/HIPOTESIS]`** — Anomali, pola, atau ketidaksesuaian awal yang memerlukan pembuktian dokumen primer atau klarifikasi lanjutan sebelum disimpulkan sebagai penyimpangan.
- **`[PERLU KONFIRMASI]`** — Data belum lengkap, penjelasan/otorisasi belum tersedia, atau menunggu hasil rekonsiliasi eksternal (bank/pelanggan) serta wawancara klarifikasi.

---

## BAB I — RINGKASAN EKSEKUTIF

### 1.1 Latar Belakang & Dasar Penugasan
Pemeriksaan investigatif ini dilaksanakan atas dasar penyampaian informasi awal dari manajemen/klien mengenai adanya dugaan selisih antara nilai tagihan/*invoice* penjualan dan dana penerimaan yang masuk ke rekening bank perusahaan dengan estimasi awal **± Rp400.000.000** (berpotensi lebih besar) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` *(Sumber: `kronologi.md`, Bagian 1, 17 Des 2026)*.

Selain itu, Komisaris PT Anugerah Prima Indojaya (Derrick) menyampaikan dokumen *Memo Temuan Awal Piutang Usaha dan Potongan Penjualan* tertanggal **4 Desember 2026** yang mencatat estimasi sementara potongan/diskon/promosi kategori "Tidak wajar" sebesar **Rp422,8 juta** dan kategori "Perlu dicek" sebesar **± Rp215,5 juta** (termasuk **Rp59,5 juta** uang masuk bank periode 2023–2025 yang tidak ditemukan di rekening koran) `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` *(Sumber: `Memo Temuan Awal Piutang Usaha dan Potongan Penjualan - Aprindo - 4 Des 2026.md`, Bagian 1.2 & 7; `KKP-TAHAP2-11`)*.

### 1.2 Ruang Lingkup & Tujuan Pemeriksaan
Ruang lingkup penelaahan pada draf ini mencakup:
1. **Penelaahan Laporan Laba/Rugi Multi-Periode Accurate** (2020 s.d. Nov 2026).
2. **Analisis Log Aktivitas & Matriks Hak Akses Accurate** (23 Nov 2020 s.d. 22 Des 2026; **225.794 *record***).
3. **Pemeriksaan Rincian Faktur Penjualan Tahunan** (2020 s.d. 2026; **29.564 faktur unik**) serta pendalaman **Anomali Faktur Penjualan 2026**.
4. **Validasi Silang Independen** atas klaim metadata dalam *Memo Temuan Awal* (4 Des 2026) terhadap raw Log Aktivitas Accurate dan Kertas Kerja Pemeriksaan.

Tujuan draf ini adalah menyajikan fakta awal dan eksposur risiko secara **objektif dan berbasis bukti**, mengidentifikasi celah pengendalian internal, serta menetapkan prioritas pembuktian sebelum penguncian angka kerugian (Tahap 4) dan pelaksanaan wawancara klarifikasi (Tahap 5).

### 1.3 Ikhtisar Temuan (5W+2H)

| Unsur | Ringkasan Sementara | Status Bukti |
| :--- | :--- | :--- |
| **What** *(Apa)* | Ditemukan tujuh kelompok temuan/indikasi awal: (1) anomali kinerja L/R 2025–2026 & transaksi retur/penyesuaian besar 2022–2023; (2) gap pelunasan faktur kumulatif **Rp2,82 miliar** dan piutang lewat jatuh tempo **Rp9,81 miliar**; (3) pengurang tingkat faktur **Rp4,16 miliar** sejak April 2023; (4) duplikasi faktur/baris barang dan ketidaksesuaian tanggal pada faktur 2026; (5) lonjakan aktivitas `Ubah`/`Hapus`, *late edit*, dan *backdate* transaksi lama (2020–2025) terutama pada Sep–Okt 2026; (6) kelemahan tata kelola akun (*shared account*), *Segregation of Duties* (SoD), dan aktivitas akhir pekan (**22.261 *record***); serta (7) temuan tambahan hasil validasi silang atas Memo 4 Des 2026 (termasuk klaster *backdate* `00345–00351` dan kejanggalan faktur `Rp124,15 juta`). | `[TERVERIFIKASI]` *(data/metadata sistem)* / `[INDIKASI/HIPOTESIS]` *(penyebab & dampak)* |
| **Where** *(Di mana)* | Sistem akuntansi **Accurate Online** (modul Faktur Penjualan, Penerimaan Penjualan, Penerimaan, Jurnal Umum, Retur Penjualan, Penyesuaian Harga/Diskon, dan Penyesuaian Persediaan) pada operasional Kantor Pusat PT Anugerah Prima Indojaya. | `[TERVERIFIKASI]` |
| **When** *(Kapan)* | Populasi transaksi **Nov 2020 – Des 2026**; praktik pengurang tingkat faktur dimulai **April 2023**; lonjakan `Ubah` & `Jurnal Umum` terjadi pada **2025–2026** dengan puncak gelombang perubahan/penghapusan historis pada **September–Oktober 2026** (serta aktivitas lanjutan pasca 10 Nov 2026 s.d. 22 Des 2026). | `[TERVERIFIKASI]` |
| **Who** *(Pihak/Akun)* | Aktivitas sistem tercatat pada beberapa akun pengguna (`Lastri Accounting`, `Desyana Ayu Wulandari`, `Accounting`, `finance`, `Miranda`, `Wati`, `Admin`, `Garnadi Tandjo`, dan akun *sales*). **Peringatan Objektivitas:** karena ditemukan indikasi ketidaksesuaian nama pengguna vs alamat email (*shared account*), **penisbatan tindakan sistem kepada individu tertentu belum dapat dilakukan** sebelum kepemilikan riil kredensial dikonfirmasi. | `[PERLU KONFIRMASI]` |
| **Why** *(Sebab Awal)* | Kelemahan pemisahan tugas (*SoD*), tidak berjalannya penguncian periode (*period locking*) atas transaksi tahun-tahun lalu, ketiadaan otorisasi/log revisi atas koreksi pembukuan, penggunaan akun bersama/generik, dan ketiadaan peringatan duplikasi faktur/baris. | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| **How** *(Pola)* | Pola yang teridentifikasi meliputi: (a) perubahan tanggal mundur (*backdate*) dan pengeditan berulang hingga 25×; (b) `Hapus` lalu `Buat` ulang pada nomor referensi yang sama atau berbeda; (c) penutupan status faktur `Lunas` dengan `Pembayaran < Total` atau `Rp0`; (d) pemberian pengurang tingkat faktur dan `Sales Diskon (Pembayaran)` yang perlu diuji dasar otorisasinya. | `[INDIKASI/HIPOTESIS]` |
| **How Much** *(Nilai)* | **Kerugian final: BELUM DIKUNCI.** Indikator eksposur utama yang belum direkonsiliasi meliputi: sisa Gap Faktur di luar 2 retur besar KIP sebesar **Rp2,10 miliar**, Pengurang Header 2023–2026 sebesar **Rp4,16 miliar**, Piutang *overdue* **Rp9,81 miliar**, serta estimasi Memo internal (**Rp422,8 juta** "Tidak wajar" + **± Rp215,5 juta** "Perlu dicek"). *(Angka-angka ini TIDAK BOLEH dijumlahkan langsung karena berpotensi saling tumpang tindih/double counting.)* | `[PERLU KONFIRMASI]` |

### 1.4 Ringkasan Prioritas Tindak Lanjut Mendesak
1. **Lengkapi data primer Tahap 4** sebelum mengunci angka selisih/kerugian: Histori Buku Besar (seluruh akun), Rincian Penerimaan Penjualan, Rincian Retur Penjualan, Histori Piutang, Rekening Koran resmi (BCA/BRI), dan dokumen klaim pemasaran.
2. **Tarik *Audit Trail* detail (*before vs after*) dari Accurate Web** atas klaster `102001.2024.01.00345` s.d. `00351`, nomor bukti prioritas edit berulang/hapus-buat ulang, serta perubahan `Jurnal Umum` dan `Pembayaran` periode Sep–Okt 2026.
3. **Kirim surat konfirmasi tertulis independen** kepada pelanggan *overdue* terbesar dan 7 pelanggan prioritas lintas sumber (terutama `KALAWATU PRIMA`, `SEDERHANA DAGANG HUTAMA PT`, `CV BELANJA INDO GLOBAL`, `IDEP Toko`, `Makmur Stationary (Bogor)`, `Aneka Baru`, `Toko Maju Jaya Lestari`, dan `TIMUR SEJAHTERA`).
4. **Laksanakan Tahap Validasi (Wawancara Klarifikasi)** terhadap manajemen/IT, keuangan, admin faktur, dan pihak terkait lainnya **hanya setelah bukti dokumen primer terkumpul dan terkunci**.

---

## BAB II — GAMBARAN UMUM, SUMBER DATA & METODOLOGI

### 2.1 Profil Singkat Objek Pemeriksaan
- **Entitas:** PT Anugerah Prima Indojaya (dikenal pula sebagai *Aprindo*), bergerak di bidang distribusi produk alat tulis dan kertas kepada toko dan distributor *(Sumber: `Memo Temuan Awal`, Bagian 2.1)*.
- **Struktur Operasional Sistem:** Berdasarkan konfirmasi awal atas label filter laporan Accurate (`[Semua Cabang]` vs `Kantor Pusat`), perusahaan pada saat pemeriksaan beroperasi dengan **1 cabang (Kantor Pusat)** *(Sumber: `01_Penelaahan_Laba_Rugi_2020-2026.md`, Bagian 2)*.
- **Implementasi Sistem Accurate:** Log aktivitas paling awal terekam sejak **23 November 2020** (didominasi pembaruan *master data* oleh akun `Admin`), dan faktur penjualan paling awal terekam pada **26 November 2020** *(Sumber: `KKP-TAHAP2-03`, Ringkasan Eksekutif; `KKP-TAHAP2-FP`, Tahun 2020)*.

### 2.2 Inventarisasi Sumber Data & Kertas Kerja Pendukung

| Kode KKP / Sumber | Nama File | Cakupan Data | Status Pengolahan |
| :--- | :--- | :--- | :--- |
| `KKP-TAHAP1-01` | `Kertas Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md` | 7 file Laba/Rugi Accurate (2020 s.d. Nov 2026) | Selesai (`[TERVERIFIKASI]` saldo L/R) |
| `KKP-TAHAP2-03` | `Kertas Kerja/03_Analisis_Log_Aktifitas_2020-2026.md` | 7 file Log Aktivitas Accurate (23 Nov 2020 – 22 Des 2026; **225.794 *record***), `daftar_akses_grup`, `daftar_karyawan`, & 3 lampiran CSV (`Log_Hapus_Prioritas`, `Log_Late_Edit_Backdate_90Hari`, `Log_Edit_Berulang`) | Selesai (`[TERVERIFIKASI]` metadata) |
| `KKP-TAHAP2-FP` | `Kertas Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md` | Rincian Faktur Penjualan 2020–2026 (**29.564 faktur unik**) | Selesai *(Nov–Des 2022 & Nov–Des 2023 belum tersedia)* |
| `KKP-TAHAP2-FP-GAP` | `Kertas Kerja/05_Daftar_Faktur_Gap_2021-2026.md` | Rincian **721 faktur gap** periode 2021–2026 *(+ 4 faktur 2020 di KKP 04)* | Selesai |
| `KKP-TAHAP2-07` | `Kertas Kerja/07_Rincian_Anomali_Faktur_Penjualan_2026.md` | Analisis detail **20.010 baris item / 4.400 faktur** tahun 2026 | Selesai |
| `KKP-TAHAP2-11` | `Kertas Kerja/11_Validasi_Memo_Temuan_Internal.md` | Uji silang *Memo Temuan Awal* (4 Des 2026) vs raw Log Accurate & KKP 01/03/04/05/07 | Selesai *(pengujian nominal belum dapat dilakukan)* |
| Dokumen Klien | `Dokumen Pendukung/Memo Temuan Awal Piutang Usaha dan Potongan Penjualan - Aprindo - 4 Des 2026.md` | Memo internal Komisaris (11 halaman) | Sudah divalidasi metadata; nominal `[PERLU KONFIRMASI]` |

### 2.3 Prosedur yang Telah & Belum Dilaksanakan

**Telah Dilaksanakan:**
- Analisis tren dan anomali akun pada Laporan Laba/Rugi multi-periode (2020–Nov 2026).
- *Parsing* dan pengolahan populasi penuh raw Log Aktivitas Accurate (225.794 *record*), termasuk koreksi pemetaan file 2020–2021 yang tertukar namanya di folder sumber.
- Skrining *Hapus → Buat Ulang*, *late edit/backdate* (> 90 hari atau lintas tahun > 30 hari), edit berulang (`≥ 3×`), aktivitas akhir pekan, dan pola alamat IP.
- Pemeriksaan kelengkapan dan konsistensi matematis Rincian Faktur Penjualan per nomor faktur unik (1 kali per `Nomor #`) untuk periode 2020–2026.
- Uji silang metadata *Memo Temuan Awal* (4 Des 2026) terhadap raw Log Aktivitas dan KKP 04/05.

**Belum Dilaksanakan (*Open Items*):**
- Rekonsiliasi faktur, retur, dan penerimaan terhadap **Histori Buku Besar**, **Rincian Penerimaan Penjualan**, **Rincian Retur Penjualan**, **Histori Piutang**, dan **Rekening Koran bank resmi** (BCA/BRI).
- Penelusuran *Audit Trail* detail (*before vs after*) pada Accurate Web untuk melihat nilai nominal dan kolom yang diubah.
- Verifikasi dokumen fisik primer (PO, SO, DO/Surat Jalan, Nota Retur, Bukti Barang Masuk Gudang/BBMG, slip setoran bank, dan persetujuan diskon/klaim pemasaran).
- *Cash count* dan/atau *stock opname* fisik (bila ditetapkan dalam ruang lingkup lanjutan).
- Konfirmasi tertulis langsung kepada pelanggan prioritas/*overdue*.
- Wawancara klarifikasi Tahap 5 serta penyusunan Berita Acara Wawancara (BAW) dan Berita Acara Audit Investigasi (BAAI).

### 2.4 Keterbatasan Pemeriksaan
1. **Cakupan Ekspor Data Belum Penuh:** Belum tersedia ekspor **Laporan Laba/Rugi Desember 2026**, **Rincian Faktur Penjualan November–Desember 2022**, dan **November–Desember 2023** `[PERLU KONFIRMASI]`.
2. **Keterbatasan Metadata Log Aktivitas:** Laporan *Daftar Log Aktifitas* Accurate hanya mencatat metadata (nomor referensi, tanggal transaksi, tindakan, tipe transaksi, tanggal log, pengguna, email, IP) **tanpa** nilai nominal, jam kejadian, ataupun rincian perubahan *before vs after*.
3. **Ketiadaan Alamat IP Historis:** Kolom `Alamat IP` pada log tahun **2020, 2021, dan 2022** seluruhnya kosong; pencatatan IP baru tersedia mulai 2023 (13.335 baris ber-IP).
4. **Penamaan File Sumber Log Tertukar:** File `..._2021.txt` berisi data tahun **2020** (8.524 *record*) dan `..._2020.txt` berisi data tahun **2021** (36.427 *record*); seluruh analisis telah dikoreksi berdasarkan periode header internal file.
5. **Selisih Pembulatan Minor:** Terdapat selisih pembulatan **Rp0,01** pada rekapitulasi Gap 2023 (`04` vs `05`) dan Gap 2026 (`04` vs `07`) akibat format desimal ekspor CSV vs XLSX.

---

## BAB III — URAIAN TEMUAN HASIL AUDIT INVESTIGASI (SEMENTARA)

### Temuan 1 (T-01): Anomali Laporan Laba/Rugi Multi-Periode, Margin Laba Kotor 2026, dan Transaksi Non-Rutin 2022–2023

- **Status Bukti:** `[TERVERIFIKASI]` *(angka saldo Laporan L/R Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab & dokumen pendukung)*

#### 1. Kondisi
Ringkasan Laba/Rugi multi-periode Accurate menunjukkan perubahan struktur pendapatan dan profitabilitas yang signifikan *(Sumber: `KKP-TAHAP1-01`, Bagian 1–2)*:

| Periode | Pendapatan Neto | Laba Kotor | GPM (%) | Beban Operasional | Laba/(Rugi) Operasional | Laba Bersih |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: |
| **2020** *(Jan–Des)* | Rp832.224.012 | Rp149.977.792 | 18,02% | Rp98.755.238 | Rp51.222.554 | Rp51.272.581 |
| **2021** *(Jan–Des)* | Rp29.244.878.224 | Rp2.207.272.063 | 7,55% | Rp1.894.358.135 | Rp312.913.928 | Rp313.230.824 |
| **2022** *(Jan–Des)* | Rp32.155.186.478 | Rp2.956.279.100 | 9,19% | Rp2.171.059.795 | Rp785.219.305 | Rp812.195.968 |
| **2023** *(Jan–Des)* | Rp30.162.296.482 | Rp2.901.494.430 | 9,62% | Rp2.414.770.845 | Rp486.723.585 | Rp486.889.985 |
| **2024** *(Jan–Des)* | Rp33.274.460.403 | Rp3.005.904.284 | 9,03% | Rp2.445.936.459 | Rp559.967.825 | Rp601.964.207 |
| **2025** *(Jan–Des)* | Rp24.580.917.872 | Rp2.076.059.459 | 8,45% | Rp2.241.781.777 | **Rp-165.722.318** | Rp17.148.031 |
| **2026** *(Jan–Nov)* | Rp28.339.143.064 | Rp1.389.053.681 | **4,90%** | Rp1.218.609.765 | Rp170.443.916 | Rp170.896.782 |

Poin anomali utama pada akun L/R:
1. **Rugi Operasional 2025 (`Rp-165.722.318`):** Akun `Penjualan (Umum / Non-KIP)` turun dari kisaran Rp10,15–13,95 miliar per tahun (2021–2024) menjadi **Rp0** pada 2025 (dan Rp273,09 juta pada Jan–Nov 2026). Laba bersih 2025 tertolong oleh lonjakan `Pendapatan Lain-Lain` menjadi **Rp184.348.246** (dibanding Rp878 ribu pada 2023 dan Rp42,65 juta pada 2024) *(Sumber: `KKP-TAHAP1-01`, Bagian 2–3)*.
2. **Penurunan Tajam GPM 2026 (`4,90%`):** Pada 2022–2024 GPM stabil di 9,03%–9,62%, lalu turun ke 8,45% (2025) dan anjlok ke **4,90%** (Jan–Nov 2026) meskipun pendapatan neto 2026 (11 bulan) naik menjadi Rp28,34 miliar.
3. **Nilai Konsisten Tinggi pada Pengurang Pendapatan (2021–Nov 2026):**
   - `Sales Diskon (Pembayaran)` kumulatif 2021–Nov 2026: **Rp2.378.708.920** (Rp298,09 jt [2021]; Rp426,24 jt [2022]; Rp441,06 jt [2023]; Rp429,43 jt [2024]; Rp455,35 jt [2025]; Rp328,54 jt [Jan–Nov 2026]).
   - `Retur - Penjualan KIP` kumulatif 2021–Nov 2026: **Rp2.010.475.054** (Rp423,84 jt [2021]; Rp558,58 jt [2022]; Rp302,78 jt [2023]; Rp374,55 jt [2024]; Rp238,15 jt [2025]; Rp112,58 jt [Jan–Nov 2026]).
4. **Transaksi Tunggal Besar / Reklasifikasi 2022–2023:**
   - `Retur Penjualan` (non-KIP) mencatat nominal besar pada **Mei 2022 (`Rp-220.000.000`)** dan **Februari 2023 (`Rp-424.099.100`)**.
   - `Inventory Adjustment` 2022 sebesar **`Rp-91.653.258`** (dominan Agustus 2022 `Rp-84.877.079`). *(Catatan log `KKP-TAHAP2-03` Bagian 6 menunjukkan 11 record `Penyesuaian Persediaan` Agt 2022: `DFT.00379`, `IA/08/2022/00001–00004`, `IA-Mksr/08/2022/00001`.)*
   - `Beban Operasional Lainnya` 2022 mencatat debit **`Rp274.954.955`** (April 2022), kredit pembalik **`Rp-275.000.000`** (Mei 2022), dan koreksi `Rp45.045` (Desember 2022) hingga saldo akhir neto `Rp0`.

#### 2. Kriteria
Pencatatan penjualan, potongan, retur, dan penyesuaian persediaan wajib konsisten dengan kebijakan klasifikasi akun (*Chart of Accounts*), didukung bukti dokumen primer sah (nota retur, bukti terima barang gudang, berita acara *stock opname*, memo persetujuan diskon), serta disajikan wajar tanpa reklasifikasi yang mengaburkan kinerja operasional.

#### 3. Sebab Awal *(Indikasi)* & Akibat
- **Sebab Awal `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`:** Kemungkinan perubahan *mapping* akun penjualan pada 2025, pembebanan diskon/potongan yang menurunkan margin jual neto 2026, pencatatan penyesuaian HPP/persediaan, atau belum tersedianya rekonsiliasi formal atas akun non-operasional.
- **Akibat:** Distorsi keterbandingan laporan keuangan antar periode serta meningkatnya risiko ketidaktepatan pengukuran laba kotor dan kebocoran margin penjualan yang belum dapat dijelaskan.

---

### Temuan 2 (T-02): Selisih Pelunasan Faktur (`Gap Total − [Pembayaran + Piutang]`) Rp2,82 Miliar dan Piutang Lewat Jatuh Tempo Rp9,81 Miliar

- **Status Bukti:** `[TERVERIFIKASI]` *(angka dari file Faktur Penjualan Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(penyebab gap & status pembayaran aktual pelanggan)*

#### 1. Kondisi
Dari total **29.564 faktur unik** (nilai tagihan neto `Header Total` **Rp191.335.124.700,28**) periode 2020–2026 *(Sumber: `KKP-TAHAP2-FP`, Ringkasan Lintas Tahun; `KKP-TAHAP2-FP-GAP`)*:

| Tahun | Cakupan | Jumlah Faktur | `Header Total` (Rp) | Gap `Total − (Bayar+Piutang)` | Jml Faktur Gap | Piutang *Overdue* (cut-off 23 Des 2026) |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: |
| **2026** | 05 Jan–22 Des | 4.400 | 33.481.566.039,64 | 92.936.360,19* | 50 | **9.563.407.466,41** *(1.140 faktur)* |
| **2025** | 02 Jan–31 Des | 4.514 | 26.891.251.208,16 | 193.404.129,93 | 87 | **246.607.939,55** *(37 faktur)* |
| **2024** | 02 Jan–31 Des | 5.753 | 36.475.921.461,16 | 228.915.447,26 | 107 | **2.488.900,00** *(2 faktur)* |
| **2023** | 02 Jan–31 Okt | 3.822 | 29.140.912.347,62 | 752.628.668,56* | 92 | 0,00 |
| **2022** | 03 Jan–31 Okt | 4.554 | 31.221.054.123,07 | 651.624.858,26* | 153 | 0,00 |
| **2021** | 05 Jan–31 Des | 6.192 | 33.184.337.433,89 | 892.209.486,20 | 232 | 0,00 |
| **2020** | 26 Nov–23 Des | 329 | 940.082.086,74 | 6.588.592,50 | 4 | 0,00 |
| **Total** | **2020–2026** | **29.564** | **191.335.124.700,28** | **2.818.307.542,90** | **725** | **9.812.504.305,96** *(1.179 faktur)* |

*(\*Selisih pembulatan Rp0,01 dibanding rekap `KKP-TAHAP2-FP-GAP` / `KKP-TAHAP2-07` pada tahun 2023 dan 2026. Data Nov–Des 2022 dan Nov–Des 2023 belum tersedia.)*

**Rincian Pola Penting:**
1. **Korelasi Retur Besar Pihak Berelasi (KIP) — Rp714.950.000,00 `[INDIKASI/HIPOTESIS]`:**
   - **Mei 2022:** `INV/05/2022/00240` (`PT KHARISMA INTERPLAST PRA`, **Rp244.200.000,00**, `Lunas`, `Pembayaran = Rp0`) memiliki DPP (`÷ 1,11`) = **Rp220.000.000,00**, cocok persis dengan `Retur Penjualan` (non-KIP) Mei 2022 pada L/R (`KKP-TAHAP1-01`).
   - **Feb 2023:** `INV/02/2023/00065` (`Rp375.000.000,00`) & `INV/02/2023/00066` (`Rp95.750.000,00`) kepada `PT KHARISMA INTERPLAST PRA` (total **Rp470.750.000,00**, `Lunas`, `Pembayaran = Rp0`) memiliki DPP (`÷ 1,11`) = **Rp424.099.099,10**, cocok dengan `Retur Penjualan (Umum)` Feb 2023 (`Rp-424.099.100`).
   - **Sisa Gap di luar 2 transaksi retur KIP tersebut = Rp2.103.357.542,90** (termasuk **Rp515.255.937,38** pada 244 faktur periode 2024–2026 yang mayoritas berstatus `Lunas` dengan `Pembayaran < Total` atau `Rp0`).
2. **Konsentrasi Gap pada Pelanggan/Sales Tertentu `[INDIKASI/HIPOTESIS]`:**
   - **`SEDERHANA DAGANG HUTAMA PT` (`Sales 3`):** Muncul pada **Top 5 Gap 2025** dengan 3 faktur berstatus `Lunas` & `Pembayaran = Rp0` senilai **Rp41.270.778,75** (`INV/03/2025/00144` Rp21,95 jt; `INV/03/2025/00208` Rp10,43 jt; `INV/04/2025/00157` Rp8,89 jt), menempati **#1 Gap 2024** (`INV/03/2024/00327` Rp20,35 jt), dan juga muncul di **2026** (`INV/12/2026/00101` gap Rp3,38 jt) serta **2023** (`INV/09/2023/00324` gap Rp7,32 jt).
   - **`Megah Jaya Global` (`Sales 1`):** Muncul 4 kali di Top 10 Gap 2023 dengan total gap **Rp77.366.854,00** (termasuk `INV/06/2023/00201` Rp48,25 jt).
   - **`INV-Mksr/01/2022/00005` (`CV.SURYA JAYA ABADI`):** Gap sebesar **Rp130.214.017,50** (`Lunas`).
   - **`INV/05/2021/00238` (`Median Toko`):** Gap penuh **Rp124.146.000,00** (`Lunas`, `Pembayaran = Rp0`) — lihat irisan krusial dengan Memo di Temuan 7.
3. **Piutang Lewat Jatuh Tempo per 23 Desember 2026 — Rp9.812.504.305,96 (1.179 faktur) `[PERLU KONFIRMASI]`:**
   - Tahun **2026:** **Rp9.563.407.466,41** (1.140 faktur), terbesar: `CV BELANJA INDO GLOBAL` (Rp982,57 jt), `IDEP Toko` (Rp941,81 jt), `KALAWATU PRIMA` (Rp616,82 jt), `Nusantara Grosir ATK` (Rp421,72 jt), `JAYA ABADI STATIONERY` (Rp362,09 jt), `SEDERHANA DAGANG HUTAMA PT` (Rp355,54 jt), `CV MULTI PAPER STATIONERY` (Rp322,40 jt), `PT Cinter Belosa Jaya` (Rp289,77 jt), `You Stationery Shop` (Rp286,69 jt), dan `PT SUNLI SAMA SUKSES` (Rp252,00 jt).
   - Tahun **2025:** **Rp246.607.939,55** (37 faktur, menunggak 311–432 hari) — didominasi **`KALAWATU PRIMA` (`Sales 1`)** sebesar **Rp175.932.365,99 (21 faktur / 71,3%)**. Gabungan piutang *overdue* `KALAWATU PRIMA` 2025–2026 mencapai **Rp792.750.201,89 (48 faktur)**.
   - Tahun **2024:** **Rp2.488.900,00** (2 faktur, menunggak 738–1.027 hari: `WIDYA GRAHA PD.` Rp2.229.900 & `YENI ROSWITA` Rp259.000).

#### 2. Kriteria
Setiap perubahan status faktur menjadi `Lunas` wajib didukung penerimaan dana yang cocok dengan rekening koran resmi perusahaan, atau penyelesaian non-kas sah (nota retur fisik yang diterima gudang, nota kredit resmi, atau kompensasi yang diotorisasi). Seluruh piutang *overdue* harus ditindaklanjuti dengan konfirmasi saldo tertulis langsung ke pelanggan.

#### 3. Sebab Awal *(Indikasi)* & Akibat
- **Sebab Awal `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`:** Pelunasan non-kas (retur/nota kredit/potongan klaim) yang belum dipasangkan di modul laporan faktur, potensi ketidaksesuaian alokasi penerimaan (*lapping*), atau kemungkinan adanya pembayaran pelanggan yang belum disetorkan/belum diinput ke rekening perusahaan.
- **Akibat:** Timbul **selisih Rp2,10 miliar (bruto di luar 2 retur besar KIP)** yang belum dapat dijelaskan dalam modul faktur dan **eksposur piutang *overdue* Rp9,81 miliar** yang berisiko macet atau sudah dibayar pelanggan tetapi belum tercatat lunas.

---

### Temuan 3 (T-03): Pengurang Tingkat Faktur (`SubTotal + Biaya − Total`) Rp4,16 Miliar Sejak April 2023

- **Status Bukti:** `[TERVERIFIKASI]` *(angka dari file Faktur Penjualan Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(dasar otorisasi SOP & kebijakan diskon)*

#### 1. Kondisi
Praktik pengurang/diskon tingkat faktur (`Header SubTotal + Biaya − Header Total`) **baru muncul mulai April 2023** *(sebelumnya 2020 = Rp0; 2021 selisih negatif `-Rp348,75 jt` karena PPN 10% eksklusif KIP; Jan–Okt 2022 = Rp0; Jan–Mar 2023 = Rp0)* *(Sumber: `KKP-TAHAP2-FP`, Ringkasan Lintas Tahun & Bagian 2022–2026)*:
- **Apr–Okt 2023:** **Rp429.147.000,10** (455 faktur)
- **2024:** **Rp1.261.607.700,00** (1.697 faktur — 29,5% populasi)
- **2025:** **Rp1.319.338.500,00** (2.120 faktur — 47,0% populasi)
- **2026:** **Rp1.147.581.300,00** (2.004 faktur — 45,5% populasi)
- **Total Kumulatif (Apr 2023 – Des 2026):** **Rp4.157.674.500,10** *(6.276 faktur)*

**Pola Tenaga Penjual & Pengendalian Master:**
- Rasio pengurang header tertinggi pada **2025 & 2026** secara konsisten berada pada **`Sales 3`** (**6,60%** di 2025 dan **5,49%** di 2026), jauh di atas `Heroson Widjaja` (**2,56%** di 2025 dan **1,67%** di 2026). Pada **2024**, rasio tertinggi adalah `Sales 4` (**6,97%**) dan `Sales 3` (**5,94%**).
- Pada 2026, tidak ditemukan faktur dengan diskon header ekstrem `> 25%`, namun terdapat potongan bernilai besar hingga **Rp13.530.000,00** (`INV/08/2026/00210` `PT Berkat Karya Nusantara`, 10,97%) dan **17,58%** (`INV/04/2026/00167` `CV BELANJA INDO GLOBAL`, Rp9.270.000,00).
- Penggunaan label generik `Sales 1` s.d. `Sales 5` (serta faktur dengan tenaga penjual `(Kosong)` — misalnya 105 faktur senilai **Rp12,44 miliar** di 2024 yang berkorelasi dengan hilangnya akun `Penjualan` non-KIP pada L/R 2025) melemahkan akuntabilitas personal.

#### 2. Kriteria
Setiap potongan harga/diskon tingkat faktur di luar diskon barang standar harus mengacu pada kebijakan komersial tertulis (persetujuan promosi/program resmi) dan diotorisasi pejabat berwenang.

#### 3. Sebab Awal *(Indikasi)* & Akibat
- **Sebab Awal `[PERLU KONFIRMASI]`:** Belum diperoleh matriks otorisasi diskon resmi tertulis serta daftar pemetaan nama personel di balik label generik `Sales 1–5`. Selain itu, matriks akses Accurate (`KKP-TAHAP2-03` Bagian 5.3) memberi hak `Mengubah Diskon Faktur = YA` kepada beberapa grup non-manajemen (`Sales Dept`, `Sales Operator`, `Warehouse and Delivery`).
- **Akibat:** Nilai pengurang **Rp4,16 miliar** berisiko mencakup potongan tanpa persetujuan memadai dan berkorelasi langsung dengan penyusutan margin laba kotor (GPM 2026 menjadi **4,90%**).

---

### Temuan 4 (T-04): Anomali Spesifik Data Faktur Penjualan Tahun 2026

- **Status Bukti:** `[TERVERIFIKASI]` *(hasil deteksi dari CSV 2026 & log)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(perlu rekonsiliasi PO/SJ/DO fisik)*

Dari **20.010 baris item / 4.400 faktur unik** tahun 2026 *(Sumber: `KKP-TAHAP2-07`, Bagian 1–8)*:

| Kode | Jenis Anomali | Volume | Nilai Terdampak / Sorotan Utama | Status Bukti |
| :--- | :--- | ---: | :--- | :--- |
| **A1** | Faktur ganda hari sama + pelanggan + item & qty identik | **5 pasang** | Nilai 1 faktur duplikat: **Rp31.416.240,00** (`CV KAKA` `INV/03/2026/00052–00055` dibuat *post-dated* `04 Mar` & diubah `Lastri Accounting` di hari sama; `Toko Salam`; `Inti Jaya`; `PT.BAZIC BANGKIT INDONESIA`) | `[INDIKASI/HIPOTESIS]` |
| **B** | Pelanggan + total sama berjarak 1–7 hari (item identik) | **25 pasang** | Terbesar: `PT Berkat Karya Nusantara` (`INV/12/2026/00052` & `00100`, Rp33,39 jt) dan `CV MULTI PAPER STATIONERY` (Rp14,57 jt) — *berpotensi repeat order atau duplikasi* | `[PERLU KONFIRMASI]` |
| **C** | Duplikasi baris barang identik dalam 1 faktur | **84 kelompok** *(68 faktur)* | Total kelebihan baris: **Rp164.115.618,69** (`Lunas`: Rp59,85 jt; `Belum Lunas`: Rp104,27 jt). **Terbesar:** `INV/10/2026/00163` (`KALAWATU PRIMA`, `Belum Lunas`, `FILPA407` 100×2, kelebihan **Rp55.808.343,75**); `INV/03/2026/00136` (`TOKO RAHMI`, `Lunas`, kelebihan **Rp15.374.016,00**); `INV/11/2026/00326` (`Nusantara Grosir ATK`, kelebihan **Rp7.284.600,00**) | `[INDIKASI/HIPOTESIS]` |
| **E** | Ketidaksesuaian bulan nomor seri vs tanggal transaksi | **1 faktur** | `INV/11/2026/00057` (`Subur, Tk`, Rp2.550,00): dibuat `05 Nov 2026` lalu diubah tanggalnya menjadi `28 Okt 2026` | `[TERVERIFIKASI]` |
| **F** | Inkonsistensi penulisan nama pelanggan dalam 1 faktur | **20 faktur** | `SEDERHANA DAGANG HUTAMA` (13), `PT FAJAR AGUNG` (4), `CV WINATARA HARMONI` (3) | `[TERVERIFIKASI]` |
| **Dsk** | Formula diskon item terpotong tanda titik di akhir | **2 baris** | `INV/01/2026/00062` (`25+2.`, selisih `-Rp260.870,63`) & `INV/08/2026/00262` (`25+7.`, selisih `-Rp214.150,50`) *(pola sama juga ditemukan pada `INV/12/2025/00285`)* | `[INDIKASI/HIPOTESIS]` |

*(Catatan pembersihan pengujian: penjumlahan baris item vs `SubTotal` 2026 = **0 selisih**, nomor seri hilang Jan–Des 2026 = **0**, dan khusus tanggal `02 Nov 2026` tidak ditemukan duplikasi maupun gap pelunasan. Baris identik Anomali C dan faktur kembar A1 dapat saja sah jika merujuk pada DO/Surat Jalan terpisah — wajib diuji fisik.)*

---

### Temuan 5 (T-05): Lonjakan Tindakan `Ubah`/`Hapus`, *Late Edit*, *Backdate*, dan Penghapusan Transaksi Historis (Puncak Sep–Okt 2026)

- **Status Bukti:** `[TERVERIFIKASI]` *(metadata 225.794 record Log Aktivitas Accurate)* | `[INDIKASI/HIPOTESIS]` & `[PERLU KONFIRMASI]` *(nilai nominal before vs after & dasar otorisasi)*

#### 1. Kondisi
1. **Lonjakan Tajam Modifikasi Data 2025–2026** *(Sumber: `KKP-TAHAP2-03`, Bagian 1.1–1.2)*:
   - Setelah rasio `Ubah`/`Buat` stabil di **21,5%–39,6%** (2021–2024), aktivitas `Ubah` melonjak dari **8.393 (2024)** menjadi **11.523 (2025)** dan **16.056 (2026)** (**+91,3%** vs 2024; rasio **69,1%**). *(Rasio 2020 sebesar 123,9% bersifat setup/migrasi master data awal oleh `Admin`.)*
   - Tindakan `Hapus` melonjak menjadi **922 pada 2025** (dominan modul pembelian: `Pembayaran Pembelian` 582) dan **340 pada 2026** (bergeser ke kas & jurnal: **`Penerimaan Penjualan` 119**, **`Jurnal Umum` 72**, `Pembayaran` 35).
   - Aktivitas `Jurnal Umum` melonjak dari **109 (2024)** menjadi **310 (2025)** dan **941 (2026)** (**+763%** vs 2024).
2. **Gelombang *Late Edit* / *Backdate* (> 90 Hari atau Lintas Tahun > 30 Hari)** *(Sumber: `KKP-TAHAP2-03`, Bagian 3)*:
   - Total **4.301 *record*** sepanjang 2020–2026 (`Log_Late_Edit_Backdate_90Hari_2020-2026.csv`).
   - **Seluruh 10 besar bulan tertinggi terjadi di tahun 2026**, dengan puncak ekstrem pada **Oktober 2026 (674 *record*)** dan **September 2026 (554 *record*)**.
   - Terjadi penghapusan dan perubahan atas transaksi berumur hingga **5–5,9 tahun** (2020–2021) pada 30 Sep – 10 Okt 2026, contohnya: `JV/11/2020/00065` (jeda 2.132 hari), `JV/12/2020/00900` (2.109 hari), `JV/01/2026/00677` (seri 2026 namun Tgl Trx **28 Feb 2021**, dihapus 02 Okt 2026), `102001.2021.07.00343` (1.906 hari), dan `100001.2021.08.00097` (1.873 hari).
3. **Temuan Baru — Klaster *Backdate* `102001.2024.01.00345` s.d. `00351`** *(Sumber: `KKP-TAHAP2-11`, Bagian 4)*:
   - Selain `102001.2024.01.00345` yang disebut dalam Memo (29 Sep 2026, Tgl Trx 18 Jan 2024, IP sama dengan penghapusan `102001.2024.01.00169`), ditemukan **6 bukti berurutan lain (`00346` s.d. `00351`)** yang dibuat *backdate* ke Januari 2024 pada rentang **29 Sep – 10 Okt 2026** oleh akun `Lastri Accounting` (`yenyen@aprindo.co.id`).
   - Khusus **`102001.2024.01.00346`**: dibuat `29 Sep 2026` (Tgl Trx `18 Jan 2024`), lalu diubah **2× pada `01 Okt 2026`** dengan tanggal transaksi sempat melompat ke **`09 Jan 2026`** lalu kembali ke **`12 Feb 2024`**.
4. **Pola `Hapus` → `Buat` Ulang & Edit Berulang Ekstrem** *(Sumber: `KKP-TAHAP2-03`, Bagian 2.1 & 4)*:
   - Dari **701 tindakan `Hapus` prioritas** (2020–2026), sebanyak **244 *record* (34,8%)** diikuti `Buat` ulang pada nomor referensi yang sama dalam 0–60 hari (praktik yang berisiko menghilangkan jejak pembuat asli dan riwayat revisi).
   - Sebanyak **1.461 nomor referensi** mengalami `Ubah` ≥ 3 kali (tertinggi: `102001.2023.08.00004` **25×**, `102001.2023.10.00009` **20×**, `102001.2025.07.00020` **18×**, `INV/06/2023/00334` **18×**, `102001.2024.01.00338` **17×**, `JV/10/2021/01953` **17×**, dan `102001.2023.10.00276` **16×**).
   - Ditemukan pula pola anomali seri `102001.2025.07.*` (`00020`, `00063`, `00016`, `00065`, `00030`, `00135`): nomor seri **Jul 2025**, namun tanggal transaksi bergeser ke **2026** dan diedit **12–18×** hingga **Sep 2026**.
   - Ditemukan 2 faktur bertanggal **19 Jan 2016** (`INV/01/2016/00001` & `00002`) yang baru dibuat pada **03 Agt 2021** oleh `finance` (jeda 2.023 hari) `[PERLU KONFIRMASI]`.

#### 2. Kriteria
Periode pembukuan yang telah ditutup (*closed period*) seharusnya dikunci (*period locking*). Setiap koreksi transaksi masa lalu wajib melalui jurnal penyesuaian/pembalik pada periode berjalan yang didukung bukti tertulis, otorisasi manajemen, dan jejak audit (*audit trail*) yang utuh tanpa menghapus transaksi asli.

#### 3. Sebab Awal *(Indikasi)* & Akibat
- **Sebab Awal `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`:** Tidak aktifnya penguncian periode di Accurate dan tidak adanya SOP tertulis mengenai dokumentasi koreksi pembukuan (sebagian perubahan Sep–Okt 2026 bertepatan dengan klaim proses koreksi pembukuan internal 2020–2025).
- **Akibat:** Mengaburkan keandalan jejak audit (*audit trail*), menimbulkan risiko perubahan laporan keuangan periode lalu tanpa otorisasi memadai, dan menyulitkan pembedaan antara koreksi pembukuan yang sah vs penyesuaian untuk menutup selisih kas/piutang.

---

### Temuan 6 (T-06): Kelemahan Tata Kelola Akun, Pemisahan Tugas (*Segregation of Duties*), dan Aktivitas Akhir Pekan

- **Status Bukti:** `[TERVERIFIKASI]` *(berdasarkan export `daftar_akses_grup`, `daftar_karyawan`, & Log 2020–2026)* | `[PERLU KONFIRMASI]` *(kepemilikan riil kredensial & riwayat perubahan hak akses)*

#### 1. Kondisi
1. **Ketidaksesuaian Nama Pengguna vs Alamat Email (*Shared Account* / Rotasi Akun)** *(Sumber: `KKP-TAHAP2-03`, Bagian 5.1)*:
   - Akun **`Lastri Accounting`** (`37.852` *record*, `22.964` `Ubah`, `231` `Hapus`) terdaftar menggunakan email **`yenyen@aprindo.co.id`** *(Yenyen tercatat pada `daftar_karyawan` sebagai `E-0001`)*.
   - Akun **`Desyana Ayu Wulandari`** (`42.977` *record*, `11.475` `Ubah`, `53` `Hapus`) terdaftar menggunakan email **`lastri@aprindo.co.id`**.
   - Akun generik **`Accounting`** (`makasar@aprindo.co.id`, `1.064` `Hapus`), **`finance`** (`finance@aprindo.co.id`, **Super user**, `248` `Hapus`), dan **`Admin`** (`admin@aprindo.co.id`, tidak muncul pada daftar grup akses cetak 22 Des 2026) digunakan lintas transaksi kantor pusat.
   - Akun *sales* memakai label/email generik (`BOMBOM` / `sales1@`, `M RONI SUBEKTI` / `sales4@`).
2. **Kelemahan Pemisahan Tugas (*SoD*) pada Matriks Akses** *(Sumber: `KKP-TAHAP2-03`, Bagian 5.3)*:
   - Grup `Sales Dept`, `Sales Operator`, dan `Warehouse and Delivery` (`Wati`) memiliki hak `Buat/Ubah/Hapus` atas `Penyesuaian Harga/Diskon` serta `Mengubah Diskon Jual/Faktur = YA`. Grup gudang bahkan memiliki hak `Dapat Mengubah Tanggal Faktur/Penerimaan/Retur Penjualan = YA`.
   - Grup `Accounting` dan `Super user` (`finance`) memiliki hak `Mengubah/Menghapus transaksi yang sudah memiliki e-Faktur = YA`.
   - **Anomali perubahan hak akses:** Pada cetak 22 Des 2026, grup `Finance` (`Garnadi Tandjo`, `Lastri Accounting`) tercatat `Ubah = TIDAK` untuk `Penerimaan Penjualan` dan `Jurnal Umum`, padahal sepanjang 2020–2026 akun `Lastri Accounting` melakukan **22.964 tindakan `Ubah`**.
3. **Aktivitas Akhir Pekan di Luar Pembatasan Hari Akses** *(Sumber: `KKP-TAHAP2-03`, Bagian 5.2; `KKP-TAHAP2-07`, Bagian 1)*:
   - Seluruh 8 grup akses pada cetak 22 Des 2026 dibatasi **Senin–Jumat**, namun log 2020–2026 mencatat **22.261 *record* pada Sabtu/Minggu** (`Buat` 15.925, **`Ubah` 6.230**, **`Hapus` 106**), dan pada 2026 terdapat **341 faktur dibuat pada hari Sabtu**. Tertinggi pada `Lastri Accounting` (1.965 `Ubah`/`Hapus` akhir pekan) dan `Miranda` (1.762).

#### 2. Kriteria
Prinsip *least privilege*, *unique user ID* (1 orang = 1 akun unik pribadi, tanpa *shared account*), pemisahan fungsi otorisasi–pencatatan–penyimpanan aset (*SoD*), serta penegakan pembatasan waktu akses sesuai ketentuan perusahaan.

#### 3. Sebab Awal *(Indikasi)* & Akibat
- **Sebab Awal `[PERLU KONFIRMASI]`:** Kemungkinan pemakaian kredensial bersama, ketidaktertiban pembaruan akun saat rotasi karyawan, dan/atau pembatasan akses Senin–Jumat baru diberlakukan mendekati 22 Des 2026.
- **Akibat:** Tidak dapat dipastikannya akuntabilitas individu secara langsung dari log aktivitas saja, serta tingginya risiko penyimpangan transaksi/diskon/penyesuaian tanpa pengecekan berjenjang.

---

### Temuan 7 (T-07): Hasil Validasi Silang atas *Memo Temuan Awal Internal* (4 Des 2026)

- **Status Bukti:** `[TERVERIFIKASI]` *(uji silang metadata raw Log Accurate & KKP 04/05)* | `[PERLU KONFIRMASI]` *(uji ulang nominal Rp422,8 jt + Rp215,5 jt)*

Berdasarkan pengujian independen pada `KKP-TAHAP2-11` terhadap klaim dalam *Memo Temuan Awal* (4 Des 2026):

| Aspek Validasi | Ringkasan Temuan Uji Silang | Status Bukti |
| :--- | :--- | :--- |
| **Klaim Kuantitatif Log (Metadata)** | Pola perubahan 29 Sep – 21 Okt 2026 (`355 ref unik` vs klaim `362`), konsentrasi 1 akun **`Lastri Accounting`** (`349/355 ref` = 98,3% vs klaim `280/286`), penghapusan sejak Jun 2025 (`126` s.d. 10 Nov / `128` s.d. 22 Des vs klaim `128`), perubahan 12–13 Mar 2025 (`43 ref` vs klaim `44`), dan input 2026 (`2.099/2.178` = 96,4% s.d. 10 Nov) **seluruhnya terkonfirmasi valid** (selisih minor karena cakupan/filter modul). | `[TERVERIFIKASI]` *(metadata)* |
| **8 Nomor Bukti Spesifik Memo** | Seluruh 8 bukti (`102001.2025.02.00217`, `2023.06.00133`, `2023.09.00282`, `2023.10.00276`, `2023.10.00403`, `2024.01.00169`, `2024.01.00345`, `2025.11.00004`) cocok dengan raw Log Accurate — sekaligus terungkap **tambahan** bahwa `2025.02.00217` awalnya bertanggal `01 Feb 2025` dan `2025.11.00004` ikut diubah pada `09 Okt 2026`. | `[TERVERIFIKASI]` *(metadata)* |
| **Cakupan Data Audit Lebih Luas** | Log audit di workspace mencakup **23 Nov 2020 – 22 Des 2026** (Memo hanya Jan 2022 – 10 Nov 2026). Pasca 10 Nov – 22 Des 2026, akun `Accounting` (`makasar@`) menginput **496 bukti penerimaan baru**. | `[TERVERIFIKASI]` |
| **Modul Lain Belum Dicakup Memo** | Pada rentang 29 Sep – 21 Okt 2026 (Tgl Trx 2020–2025), selain `Penerimaan Penjualan`, terjadi pula perubahan signifikan pada **`Jurnal Umum` (283 baris / 210 ref)**, **`Pembayaran` (117 baris / 111 ref)**, dan **`Penerimaan` (50 baris / 28 ref)**. | `[TERVERIFIKASI]` |
| **Kejanggalan Faktur `Rp124.146.000`** | Memo (Bag. 9.1.a) menyebut `INV/06/2021/00491` (`PT Mediagram Mitra Solusi`, Rp124.146.000), sedangkan `KKP 04/05` mencatat nominal **identik** pada **`INV/05/2021/00238` (`Median Toko`, `Lunas`, `Bayar = Rp0`)**. Raw log 2021 membuktikan **kedua nomor faktur benar-benar ada** (dibuat `Desyana Ayu Wulandari` pada 14 Jun & 07 Jul 2021) — wajib dicek apakah salah tulis Memo atau indikasi duplikasi/penggantian faktur. | `[PERLU KONFIRMASI]` |
| **Korelasi 7 Pelanggan Prioritas** | Seluruh 7 pelanggan Lampiran C #5 Memo (`Makmur Stationary Bogor`, `KALAWATU PRIMA`, `Toko Maju Jaya Lestari`, `Toko Talago`, `Nusantara Kertas Depok`, `TIMUR SEJAHTERA`, `Aneka Baru`) **juga muncul pada `KKP 05`** dengan total **19 faktur gap `Lunas` (`Total > Pembayaran`)**. | `[TERVERIFIKASI]` |
| **Nominal Klaim Memo (`Rp422,8 jt` + `± Rp215,5 jt`)** | **Belum dapat diuji ulang (*re-performed*)** karena Histori Buku Besar, Rincian Penerimaan Penjualan, Histori Piutang, Rekening Koran, dan dokumen klaim pemasaran belum tersedia di workspace. | `[PERLU KONFIRMASI]` |

---

## BAB IV — REKAPITULASI SELISIH, EKSPOSUR & STATUS PENGHITUNGAN KERUGIAN

> [!IMPORTANT]
> **Prinsip Anti-*Double Counting* & Belum Mengunci Kerugian:**  
> Angka-angka di bawah ini **tidak boleh dijumlahkan menjadi satu angka total kerugian** karena berasal dari sudut pengujian yang berbeda dan berpotensi saling tumpang tindih (contoh: *pengurang header faktur*, *gap pelunasan*, *potongan pada penerimaan*, dan *diskon pembayaran*). **Nilai kerugian final perusahaan hanya akan dikunci pada Tahap 4 setelah seluruh bukti primer direkonsiliasi.**

| Kategori / Kelompok Nilai | Nominal (Rp) | Keterangan & Hubungan Antar Item | Status Bukti |
| :--- | ---: | :--- | :--- |
| **A. Informasi Awal Klien** *(non-rinci)* | `± 400.000.000` | Dugaan selisih awal versi klien (17 Des 2026) | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| **B. Estimasi Memo Temuan Awal (4 Des 2026)** | | *(Belum diuji ulang ke Buku Besar/Bank/Klaim Asli)* | |
| — Kategori A: Potongan KIP/IDR "Tidak wajar" | `250.600.000` | Bagian dari Rp356,5 jt neto yang dibukukan | `[PERLU KONFIRMASI]` |
| — Kategori B: Diskon pembayaran "Tidak wajar" | `110.300.000` | Dari Rp2.314,1 jt dibukukan (termasuk bayar > 30 hari) | `[PERLU KONFIRMASI]` |
| — Kategori C: Promosi/WB/Tier "Tidak wajar" | `61.900.000` | Melebihi persetujuan dokumen klaim asli (versi Memo) | `[PERLU KONFIRMASI]` |
| — *Subtotal "Tidak wajar" versi Memo* | **`422.800.000`** | *Belum final; belum ada konfirmasi pelanggan* | `[PERLU KONFIRMASI]` |
| — *Subtotal "Perlu dicek" versi Memo* | **`215.500.000`** | Kat A (`12,7 jt`) + Kat B (`35,5 jt`) + Kat C (`107,8 jt`) + Kat D bank 2023–2025 (`59,5 jt`) | `[PERLU KONFIRMASI]` |
| **C. Gap Modul Faktur Penjualan (2020–2026)** | | *(Wajib direkonsiliasi ke Retur/Kredit Memo/Penerimaan)* | |
| — Total bruto Gap `Total − (Bayar + Piutang)` (725 faktur) | `2.818.307.542,90` | Dihitung 1× per `Nomor #` faktur (`KKP-TAHAP2-FP`) | `[TERVERIFIKASI]` *(angka sistem)* |
| — *Dikurangi: Indikasi 2 retur besar KIP (Mei 2022 & Feb 2023)* | `(714.950.000,00)` | `INV/05/2022/00240` (`Rp244,20 jt`) + `INV/02/2023/00065–66` (`Rp470,75 jt`) — tetap perlu cek fisik retur | `[INDIKASI/HIPOTESIS]` |
| — **Sisa Gap yang belum dijelaskan** | **`2.103.357.542,90`** | Termasuk `Rp515,26 jt` pada periode 2024–2026 | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` |
| **D. Eksposur Anomali & Pengawasan Lainnya** | | *(Bukan otomatis kerugian; perlu verifikasi dokumen primer)* | |
| — Pengurang tingkat faktur (Apr 2023 – Des 2026) | `4.157.674.500,10` | 6.276 faktur (`KKP-TAHAP2-FP`) — uji otorisasi diskon | `[PERLU KONFIRMASI]` |
| — Piutang lewat jatuh tempo (cut-off 23 Des 2026) | `9.812.504.305,96` | 1.179 faktur (`KKP-TAHAP2-FP`) — uji konfirmasi pelanggan | `[PERLU KONFIRMASI]` |
| — Kelebihan baris identik faktur 2026 (Anomali C) | `164.115.618,69` | 84 kelompok / 68 faktur (`KKP-TAHAP2-07`) — cek DO/SJ | `[INDIKASI/HIPOTESIS]` |
| — Faktur ganda hari sama 2026 (Anomali A1) | `31.416.240,00` | 5 pasang item identik (`KKP-TAHAP2-07`) — cek DO/SJ | `[INDIKASI/HIPOTESIS]` |
| **E. Pengembalian / *Offset* / Penyelesaian Sah** | `[BELUM TERIDENTIFIKASI]` | Menunggu hasil rekonsiliasi bank & konfirmasi | `[PERLU KONFIRMASI]` |
| **F. NILAI KERUGIAN PERUSAHAAN FINAL (NETO)** | **`BELUM DIKUNCI`** | **Akan ditetapkan setelah Tahap 4 & Validasi Tahap 5** | `[PERLU KONFIRMASI]` |

---

## BAB V — SIMPULAN SEMENTARA, RENCANA VALIDASI & REKOMENDASI

### 5.1 Simpulan Sementara
Berdasarkan bukti elektronik yang telah diolah pada Tahap 1–3, **terdapat indikator risiko pengendalian internal dan anomali transaksi yang kuat dan konsisten lintas sumber** *(Laporan Laba/Rugi, Rincian Faktur Penjualan, Log Aktivitas Accurate, Matriks Akses, dan uji silang Memo 4 Des 2026)*. Pola utama mencakup: (1) lonjakan drastis pengeditan, penghapusan, dan *backdate* transaksi lama (terutama Sep–Okt 2026) tanpa penguncian periode; (2) kelemahan pemisahan tugas dan pemakaian *shared account*; (3) selisih pelunasan faktur yang belum dijelaskan (**± Rp2,10 miliar** di luar 2 retur besar KIP) serta eksposur piutang *overdue* (**Rp9,81 miliar**); dan (4) besarnya pengurang tingkat faktur (**Rp4,16 miliar**) dan `Sales Diskon (Pembayaran)` (**Rp2,38 miliar**).

Namun demikian, sesuai prinsip objektivitas dan kecukupan bukti audit investigasi, **belum ada simpulan final mengenai penyebab pasti maupun nilai kerugian bersih perusahaan**, serta **tidak ada penisbatan tanggung jawab kepada individu tertentu** sebelum kelengkapan bukti primer dan tahap validasi (wawancara klarifikasi) diselesaikan.

### 5.2 Rencana Validasi Lanjutan (Menuju Finalisasi Laporan)
1. **Pengumpulan & Penguncian Bukti Primer (Tahap 4):**
   - Ekspor langsung dari Accurate (oleh tim independen): Histori Buku Besar 2020–2026, Rincian Penerimaan Penjualan 2020–2026, Rincian Retur Penjualan 2020–2026, Histori Piutang, Laporan L/R Des 2026, serta Rincian Faktur Nov–Des 2022 & Nov–Des 2023.
   - Rekening koran resmi langsung dari bank (BCA `069-5555755`, `710-0063799`, `710-0056318` termasuk Jan 2022, dan BRI `0426-01-002118-30-2` termasuk mutasi penuh 2026).
   - Dokumen fisik & kebijakan: SOP tertulis, matriks otorisasi diskon, dokumen klaim pemasaran asli, PO/SO/DO/Surat Jalan sampel Anomali A1 & C, Nota Retur & BBMG untuk 2 retur besar KIP dan faktur gap terbesar, serta slip setoran tunai bank.
   - Tangkapan layar *Audit Trail* (*before vs after*) Accurate Web untuk klaster `102001.2024.01.00345–00351`, `INV/05/2021/00238` vs `INV/06/2021/00491`, dan daftar prioritas `KKP-TAHAP2-03` Bagian 7.
2. **Konfirmasi Pihak Ketiga Independen:**
   - Kirim surat konfirmasi saldo dan riwayat pembayaran langsung ke pelanggan (tanpa perantara *sales*/kasir), memprioritaskan 10 pelanggan *overdue* terbesar dan 7 pelanggan prioritas lintas sumber.
3. **Pelaksanaan Wawancara Klarifikasi (Tahap 5 — Validasi):**
   - Dilaksanakan **setelah seluruh bukti dokumen primer di atas terkumpul dan terkunci**, dapat dilakukan **beberapa kali (berulang)** bila diperlukan pendalaman tambahan, mengacu pada instrumen pertanyaan yang telah disiapkan:
     - Sisi Keuangan: `Kertas Kerja/08_Pertanyaan_Audit_Keuangan.md` (`KEU-01` s.d. `KEU-25`)
     - Sisi Sistem Accurate: `Kertas Kerja/09_Pertanyaan_Sistem_Accurate.md` (`ACC-01` s.d. `ACC-22`)
     - Sisi General Manager: `Kertas Kerja/08B_Pertanyaan_Wawancara_GM.md` (`GM-01` s.d. `GM-44`)
   - Tuangkan hasil ke dalam **Berita Acara Wawancara (BAW)** per personal dan **Berita Acara Audit Investigasi (BAAI)**.

### 5.3 Rekomendasi Perbaikan Pengendalian Internal (*Internal Control*)

#### Jangka Pendek (Mendesak)
1. **Aktifkan *Period Locking* (Tutup Buku Sistem):** Kunci seluruh periode yang telah ditutup (2020–2025 serta bulan-bulan 2026 yang sudah selesai direkonsiliasi). Setiap koreksi wajib menggunakan jurnal penyesuaian di periode berjalan dengan otorisasi tertulis Direksi/Komisaris.
2. **Tertibkan Akun & Hentikan *Shared Account*:** Terapkan prinsip 1 pengguna = 1 akun pribadi dengan nama & email sesuai identitas resmi; nonaktifkan/audit akun generik (`Admin`, `finance`, `Accounting`/`makasar@`) serta perbarui pemetaan `Sales 1–5` ke nama personel aktual.
3. **Tinjau Ulang Hak Akses & Matriks *SoD*:** Cabut hak `Ubah/Hapus` transaksi ber-e-Faktur dari staf operasional, cabut hak `Penyesuaian Harga/Diskon` serta perubahan tanggal dokumen dari fungsi gudang (`Warehouse and Delivery`), dan pastikan pembatasan hari/jam akses berjalan efektif di sistem.
4. **Larangan Pembayaran ke Rekening Pribadi & Perantara:** Tegaskan dalam surat edaran kepada seluruh pelanggan bahwa pembayaran hanya sah jika ditransfer ke rekening resmi perusahaan yang tercantum pada faktur, disertai rekonsiliasi bank mingguan oleh pihak independen.
5. **Tindak Lanjut Penagihan Piutang *Overdue*:** Prioritaskan konfirmasi dan rekonsiliasi atas `Rp9,81 miliar` piutang *overdue*, khususnya `KALAWATU PRIMA` (`Rp792,75 jt` gabungan 2025–2026) dan 9 pelanggan terbesar lainnya.

#### Jangka Menengah
6. **Bakukan SOP Diskon, Potongan & Retur:** Tetapkan batas otorisasi berjenjang (*approval matrix*) untuk diskon faktur, diskon pelunasan cepat (ketentuan tegas batas hari pembayaran), dan retur penjualan (wajib terhubung dengan BBMG fisik dari gudang).
7. **Kualitas Data & Validasi Sistem:** Standarisasi master data nama pelanggan (mencegah variasi penulisan ganda seperti 20 faktur pada 2026), aktifkan kontrol peringatan duplikasi nomor barang/pelanggan/nominal pada hari yang sama, dan perbaiki prosedur input diskon bertingkat agar tidak terpotong tanda baca.
8. **Pengamanan Ekspor & Audit Log Rutin:** Lakukan peninjauan berkala setiap bulan atas laporan `Daftar Log Aktifitas` (khususnya `Hapus`, `Ubah` berulang, `Jurnal Umum` manual, dan aktivitas akhir pekan) oleh pihak independen dari pelaksana pencatatan.

---

## DAFTAR LAMPIRAN (INDEKS KERTAS KERJA PENDUKUNG)

1. [01_Penelaahan_Laba_Rugi_2020-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/01_Penelaahan_Laba_Rugi_2020-2026.md) — `KKP-TAHAP1-01`
2. [03_Analisis_Log_Aktifitas_2020-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/03_Analisis_Log_Aktifitas_2020-2026.md) — `KKP-TAHAP2-03` *(beserta 3 lampiran CSV: `Log_Hapus_Prioritas`, `Log_Late_Edit_Backdate_90Hari`, `Log_Edit_Berulang`)*
3. [04_Pemeriksaan_Faktur_Penjualan_Tahunan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/04_Pemeriksaan_Faktur_Penjualan_Tahunan.md) — `KKP-TAHAP2-FP`
4. [05_Daftar_Faktur_Gap_2021-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/05_Daftar_Faktur_Gap_2021-2026.md) — `KKP-TAHAP2-FP-GAP`
5. [07_Rincian_Anomali_Faktur_Penjualan_2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/07_Rincian_Anomali_Faktur_Penjualan_2026.md) — `KKP-TAHAP2-07`
6. [11_Validasi_Memo_Temuan_Internal.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/11_Validasi_Memo_Temuan_Internal.md) — `KKP-TAHAP2-11`
7. [08_Pertanyaan_Audit_Keuangan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/08_Pertanyaan_Audit_Keuangan.md) — `KKP-TAHAP5-WWC-KEU`
8. [08B_Pertanyaan_Wawancara_GM.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/08B_Pertanyaan_Wawancara_GM.md) — `KKP-TAHAP5-WWC-GM`
9. [09_Pertanyaan_Sistem_Accurate.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/09_Pertanyaan_Sistem_Accurate.md) — `KKP-TAHAP5-WWC-ACC`
10. [Memo Temuan Awal Piutang Usaha dan Potongan Penjualan - Aprindo - 4 Des 2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Dokumen%20Pendukung/Memo%20Temuan%20Awal%20Piutang%20Usaha%20dan%20Potongan%20Penjualan%20-%20Aprindo%20-%204%20Des%202026.md) — *Memo Komisaris (4 Des 2026)*
