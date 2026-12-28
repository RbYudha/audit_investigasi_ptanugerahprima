# Daftar Pertanyaan Wawancara Klarifikasi — Sisi Sistem Accurate

- **Kode Dokumen:** KKP-TAHAP5-WWC-ACC (`ACC-01` s.d. `ACC-22`)
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Cakupan Periode:** 2020–2026 *(dipisahkan antara **Prioritas Utama** dan **Klarifikasi Sekunder/Teknis**)*
- **Status Dokumen:** `[PERLU KONFIRMASI]` — *Draft persiapan wawancara klarifikasi Tahap 5. Laporan `Daftar Log Aktifitas` Accurate hanya memuat metadata (nomor referensi, tanggal, tindakan, pengguna, email, IP) tanpa nilai nominal maupun perubahan before vs after. Seluruh pertanyaan konfrontasi wajib disandingkan dengan tab **Riwayat / Audit Trail** detail di Accurate Web sebelum sesi dilaksanakan.*
- **Dokumen Pasangan (Audit Keuangan):** [08_Pertanyaan_Audit_Keuangan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/08_Pertanyaan_Audit_Keuangan.md) (`KEU-01` s.d. `KEU-25`)
- **Acuan Pedoman:**
  - `Dokumen Pendukung/Wawancara investigatif dilakukan pada tahap akhir setelah seluruh bukti dokumen.docx`
  - `audit_flow.md` (*Gate Kontrol* Tahap 4 ke Tahap 5)
  - `Dokumen Pendukung/BERITA ACARA WAWANCARA KE MASING MASING PERSONAL.docx`

---

## Peta Keterkaitan Kertas Kerja & *Cross-Reference* ke Audit Keuangan

| Sumber KKP | Nama File | Cakupan pada File Ini |
| :--- | :--- | :--- |
| **KKP-TAHAP2-03** | `03_Analisis_Log_Aktifitas_2020-2026.md` | Populasi **225.794 record** log (2020–2026), *shared account*, akses akhir pekan, SoD matriks akses, IP, lonjakan `Ubah`/`Hapus`/`Jurnal Umum`, `Hapus`→`Buat` ulang, *late edit/backdate* Sep–Okt 2026, transaksi diedit ≥ 12× (`ACC-01` s.d. `ACC-06`, `ACC-08`, `ACC-09`, `ACC-11` s.d. `ACC-13`, `ACC-18` s.d. `ACC-20`) |
| **KKP-TAHAP1-01** | `01_Penelaahan_Laba_Rugi_2020-2026.md` | Korelasi anomali *mapping* akun `Penjualan Non-KIP` 2025, jurnal & retur 2022–2023 (`ACC-07`, `ACC-12`) |
| **KKP-TAHAP2-FP** | `04_Pemeriksaan_Faktur_Penjualan_Tahunan.md` | Mekanisme status `Lunas` tanpa pembayaran, parsing formula diskon item, PPN inklusif/eksklusif (`ACC-10`, `ACC-16`, `ACC-17`) |
| **KKP-TAHAP2-07** | `07_Rincian_Anomali_Faktur_Penjualan_2026.md` | Peringatan duplikasi faktur/baris, *post-dated* `CV KAKA`, `INV/11/2026/00057` lintas bulan, inkonsistensi master nama pelanggan (20 faktur), 341 faktur Sabtu (`ACC-03`, `ACC-13` s.d. `ACC-17`) |
| **KKP-CATATAN-01** *(RAHASIA)* | [10_Catatan_Kertas_Kerja.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/10_Catatan_Kertas_Kerja.md) | Catatan internal eksekutif (peran Dian & Lastri — **RAHASIA, jangan diungkap saat wawancara**), keharusan verifikasi kepemilikan riil akun `lastri@`/`yenyen@` & status akun **Dian** (belum muncul di log KKP 03), serta prinsip anti-bias (`ACC-02`, `ACC-04`, `ACC-13`) |
| **KKP-TAHAP2-11** | [11_Validasi_Memo_Temuan_Internal.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/11_Validasi_Memo_Temuan_Internal.md) | Validasi silang *Memo Temuan Awal* (4 Des 2026) vs raw Log Accurate 2020–2026: klaster *backdate* `102001.2024.01.00345–00351`, perubahan non-`Penerimaan Penjualan` Sep–Okt 2026, input pasca 10 Nov 2026, dan kejanggalan `INV/05/2021/00238` vs `INV/06/2021/00491` (`ACC-21`, `ACC-22`) |

---

## Ringkasan Indeks Pertanyaan (`ACC-01` s.d. `ACC-22`)

| ID | Prioritas | Target Narasumber | Fase | Topik Inti | *Cross-Ref* Keuangan |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `ACC-01` | Prioritas Utama | Manajemen / IT / Admin Accurate | 1 | Wewenang COA, `Preferensi` & kunci periode (*Period Locking*) | `KEU-01` |
| `ACC-02` | Prioritas Utama | Manajemen / IT / Admin Accurate | 1 | Ketidaksesuaian nama vs email (*shared account* / rotasi akun) | — |
| `ACC-03` | Prioritas Utama | Manajemen / IT / Admin Accurate | 2 | Pembatasan Senin–Jumat vs 22.261 log & 341 faktur Sabtu | — |
| `ACC-04` | Prioritas Utama | Manajemen / IT / Admin Accurate | 2 | SoD matriks akses, hak e-Faktur & perubahan `Akses Grup` | `KEU-06` |
| `ACC-05` | Sekunder / Teknis | Manajemen / IT / Admin Accurate | 2 | Pola alamat IP (2023–2026) & IP kosong (2020–2022) | — |
| `ACC-06` | Sekunder / Teknis | Manajemen / IT / Admin Accurate | 2 | Nama file log 2020/2021 tertukar & kelengkapan ekspor | — |
| `ACC-07` | Prioritas Utama | Kepala Accounting / Finance | 2 | Perubahan *mapping* akun `Penjualan (Non-KIP)` di 2025 | `KEU-03` |
| `ACC-08` | Prioritas Utama | Kepala Accounting / Finance | 1 | Prosedur koreksi, `Ubah` & `Hapus`→`Buat` ulang di Accurate | — |
| `ACC-09` | Prioritas Utama | Kepala Accounting / Finance | 2 | Lonjakan `Ubah` (+91,3%), `Hapus` & `Jurnal Umum` (+763%) | — |
| `ACC-10` | Prioritas Utama | Kepala Accounting / Finance | 2 | Mekanisme Accurate membuat faktur `Lunas` saat `Bayar < Total` | `KEU-17`, `KEU-18` |
| `ACC-11` | Prioritas Utama | Kepala Accounting / Finance | 2 | Gelombang *late edit*/*backdate* > 90 hari (puncak Sep–Okt 2026) | `KEU-17` |
| `ACC-12` | Sekunder / Teknis | Kepala Accounting / Finance | 3 | Hapus transaksi 2020–2021 di Okt 2026, korelasi `JV`/`IA`/`SRT`, `INV/01/2016` | `KEU-08` s.d. `KEU-10` |
| `ACC-13` | Prioritas Utama | Kepala Accounting / Finance | 3 | Referensi diedit ekstrem (≥ 12×), seri `07/2025`→2026 & `CV KAKA` | `KEU-14` |
| `ACC-14` | Prioritas Utama | Admin Pembuat Faktur (`Miranda`, `Lastri`) | 2–3 | Peringatan duplikasi faktur/baris & alur tarik SO/DO | `KEU-15`, `KEU-16` |
| `ACC-15` | Sekunder / Teknis | Admin Pembuat Faktur (`Miranda`, `Lastri`) | 3 | Perubahan tanggal lintas bulan (`INV/11/2026/00057`) & `Tanggal Maju` | — |
| `ACC-16` | Sekunder / Teknis | Admin Pembuat Faktur / Admin Master Data | 3 | Inkonsistensi nama pelanggan (20 faktur) & *setting* PPN 2021–2022 | — |
| `ACC-17` | Prioritas Utama | Admin Pembuat Faktur (`Miranda`, `Lastri`) | 3 | Validasi formula diskon terpotong titik/koma & otorisasi diskon header | `KEU-06`, `KEU-20` |
| `ACC-18` | Prioritas Utama | Gudang (`Wati`) & Tim Sales | 2 | Penggunaan hak akses diskon & ubah tanggal transaksi | `KEU-24` |
| `ACC-19` | Prioritas Utama | Tim Sales | 2 | Keamanan kredensial, IP dinamis & aktivitas akhir pekan sales | — |
| `ACC-20` | Sekunder / Teknis | Admin IT / Vendor Accurate | 3 | Ekspor *audit trail* detail & pengerasan kontrol sistem | — |
| `ACC-21` | Prioritas Utama | Kepala Accounting / Finance | 3 | Klaster *backdate* `102001.2024.01.00345–00351`, perubahan non-PP Sep–Okt 2026 & lonjakan pasca 10 Nov 2026 | — |
| `ACC-22` | Prioritas Utama | Kepala Accounting / Admin Faktur | 3 | Konfirmasi silang `INV/05/2021/00238` vs `INV/06/2021/00491` (nominal `Rp 124,15 jt`) | `KEU-25` |

---

## Bagian A — Manajemen / IT / Administrator Sistem Accurate

### Fase 1 — Pembuka & Tata Kelola Sistem (*Baseline*)

#### `ACC-01` [Prioritas Utama] — Wewenang COA, `Preferensi` Sistem, & Kunci Periode
- **Fakta & Sitasi:** Di log aktivitas 2020–2026 tercatat **`15` tindakan `Ubah`** pada **`Preferensi`** dan **`39` tindakan `Ubah`** pada **`Akses Grup`** `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 1.2)*.
- **Pertanyaan:**
  1. Siapa yang berwenang menambah/mengubah/menonaktifkan kode akun (*Chart of Accounts*) dan mengubah menu `Preferensi` di Accurate, serta bagaimana pendokumentasian persetujuannya?
  2. Apakah perusahaan mengaktifkan fitur **kunci periode / tutup buku bulanan** (*Period Locking*) di Accurate? Jika ya, siapa yang berhak membukanya kembali untuk mengubah transaksi tahun-tahun sebelumnya? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** SOP IT/sistem Accurate, *approval matrix*, dan riwayat perubahan `Preferensi`.
- ***Cross-Ref* Keuangan:** `KEU-01`.

#### `ACC-02` [Prioritas Utama] — Kepemilikan & Rotasi Akun Pengguna (Indikasi *Shared Account*)
- **Fakta & Sitasi:** Pemetaan log aktivitas terhadap `daftar_karyawan` menunjukkan ketidaksesuaian nama pengguna vs alamat email terdaftar `[TERVERIFIKASI]` *(metadata)*:
  - **`Desyana Ayu Wulandari`** → email **`lastri@aprindo.co.id`** (`42.977` *record*; `11.475` `Ubah`; `53` `Hapus`; `2020–2025`)
  - **`Lastri Accounting`** → email **`yenyen@aprindo.co.id`** (`37.852` *record*; `22.964` `Ubah`; `231` `Hapus`; `2020–2026`; `Yenyen` tercantum di `daftar_karyawan` sebagai `E-0001`)
  - **`Accounting`** → email generik **`makasar@aprindo.co.id`** (`27.890` *record*; `5.179` `Ubah`; `1.064` `Hapus`; `2021–2026`)
  - **`finance`** → `finance@aprindo.co.id` (`2.891` *record*; `1.951` `Ubah`; `248` `Hapus`; **Super user**; `2021–2026`)
  - **`Admin`** → `admin@aprindo.co.id` (`9.994` *record*; `7.541` `Ubah`; `82` `Hapus`; **tidak tercantum** pada cetak daftar akses grup `22 Des 2026`)
  - **`BOMBOM`** → `sales1@aprindo.co.id` (`1.934` *record*) dan **`M RONI SUBEKTI`** → `sales4@aprindo.co.id` (`760` *record*)  
  *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 1.3 & 5.1)*.
- **Pertanyaan:** Siapa pemegang riil masing-masing kredensial/email tersebut sepanjang 2020–2026? Apakah pernah terjadi pemakaian bersama (*shared account*) atau serah terima akun antar-karyawan tanpa mengganti nama/email dan kata sandi? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Daftar karyawan aktif/resign 2020–2026, berita acara serah terima akun, dan daftar user aktif Accurate Web.

---

### Fase 2 — Pembatasan Akses, Pemisahan Tugas (*SoD*), & Integritas Log

#### `ACC-03` [Prioritas Utama] — Pembatasan Hari Kerja (Senin–Jumat) vs Aktivitas Akhir Pekan
- **Fakta & Sitasi:** Pada cetak `daftar_akses_grup` (`22 Des 2026`), **seluruh 8 grup akses** dibatasi hanya **Senin–Jumat** (sebagian bahkan pukul `00.00–12.00`). Namun log mencatat **`22.261` aktivitas pada Sabtu/Minggu** sepanjang 2020–2026 (`15.925` `Buat`, **`6.230` `Ubah`**, **`106` `Hapus`**; naik menjadi **`4.922` di 2026**), didominasi `Ubah`/`Hapus` oleh `Lastri Accounting` (`1.965`), `Miranda` (`1.762`), `Desyana Ayu Wulandari` (`988`), `Wati` (`824`), `Accounting` (`443`), dan `finance` (`190`). Selaras dengan itu, pada CSV faktur 2026 terdapat **`341` faktur bertanggal Sabtu** (Minggu = `0`) `[TERVERIFIKASI]` *(metadata)* *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 5.2; `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 1)*.
- **Pertanyaan:**
  1. Kapan pembatasan akses Senin–Jumat mulai diterapkan di Accurate?
  2. Apakah aktivitas akhir pekan dan `341` faktur hari Sabtu (2026) merupakan jam kerja/lembur resmi yang disetujui, atau terjadi perubahan pengaturan akses grup sewaktu-waktu? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Riwayat `39` kali `Ubah` pada `Akses Grup` & jadwal operasional/lembur resmi.

#### `ACC-04` [Prioritas Utama] — Kelemahan Pemisahan Tugas (*Segregation of Duties*) & Perubahan Hak Akses
- **Fakta & Sitasi:** Berdasarkan cetak `daftar_akses_grup` (`22 Des 2026`) `[TERVERIFIKASI]`:
  - Grup **`Sales Dept` & `Sales Operator`**: memiliki hak `Buat/Ubah/Hapus` atas `Penyesuaian Harga/Diskon` dan `Mengubah Diskon Jual/Faktur = YA`.
  - Grup **`Warehouse and Delivery` (`Wati`)**: memiliki hak yang sama **ditambah** `Dapat Mengubah Tanggal Faktur/Penerimaan/Retur Penjualan = YA`.
  - Grup **`Accounting` & `Super user` (`finance`)**: memiliki hak **mengubah/menghapus transaksi yang sudah memiliki e-Faktur**.
  - Grup **`Finance` (`Garnadi Tandjo`, `Lastri Accounting`)**: tercatat `Ubah = TIDAK` untuk `Penerimaan Penjualan` dan `Jurnal Umum`, padahal sepanjang 2020–2026 akun `Lastri Accounting` mencatat **`22.964` tindakan `Ubah`**.  
  *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 5.3)*.
- **Pertanyaan:**
  1. Siapa yang menyetujui pemberian hak akses diskon kepada `Sales`/`Gudang` serta hak ubah/hapus transaksi ber-e-Faktur kepada `Accounting`/`Super user`?
  2. Kapan dan atas dasar apa hak akses grup `Finance` diubah sehingga menjadi `Ubah = TIDAK` pada cetak `22 Des 2026` (atau apakah `Lastri Accounting` sebelumnya berada di grup lain)? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Kebijakan otorisasi IT & riwayat perubahan hak akses `Akses Grup`.
- ***Cross-Ref* Keuangan:** `KEU-06` (otorisasi pengurang header).

#### `ACC-05` [Klarifikasi Sekunder/Teknis] — Pola Alamat IP (2023–2026) & IP Kosong (2020–2022)
- **Fakta & Sitasi:** Kolom `Alamat IP` pada log `2020–2022` seluruhnya kosong (pencatatan dimulai `2023`). Pada 2023–2026, akun `Wati`, `Lastri Accounting`, `Miranda`, dan `Accounting` berbagi IP kantor **`182.253.135.76`** dan **`182.253.245.18`**; sementara `Admin` (`1.394`), `finance` (`249`), dan `Garnadi Tandjo` (`69`) berbagi IP **`103.234.255.27`**. Adapun penghapusan `SRT/09/2024/00012` oleh `Admin` mencatat IP berbeda **`180.243.8.180`** `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 2.2 & 5.4)*.
- **Pertanyaan:** Lokasi/jaringan mana yang menggunakan IP `103.234.255.27` dan `180.243.8.180` dibandingkan IP kantor pusat `182.253.135.76` / `182.253.245.18`? Apakah akun `Admin` diakses dari luar jaringan kantor? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Informasi ISP/jaringan kantor & log login Accurate Web.

#### `ACC-06` [Klarifikasi Sekunder/Teknis] — Penamaan File Log Tertukar & Kelengkapan Data Ekspor
- **Fakta & Sitasi:** File `daftar_log_aktifitas_ptanugerahprima_2021.txt` ternyata berisi periode aktual **`2020`**, sedangkan `..._2020.txt` berisi periode aktual **`2021`**. Selain itu, ekspor faktur penjualan **Nov–Des 2022**, **Nov–Des 2023**, serta Laba/Rugi **Des 2026** belum tersedia `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Header; `04_Pemeriksaan_Faktur_Penjualan_Tahunan.md`, Ringkasan)*.
- **Pertanyaan:** Siapa yang melakukan penarikan ekspor log 2020–2021 sehingga namanya tertukar, dan apakah ekspor data Nov–Des 2022, Nov–Des 2023, serta Des 2026 Laba/Rugi dapat segera ditarik ulang dari Accurate? `[PERLU KONFIRMASI]`

---

## Bagian B — Kepala Accounting / Finance (`Lastri Accounting`, `finance`, `Accounting`, `Garnadi Tandjo`)

### Fase 1 — Prosedur Input & Koreksi Transaksi di Accurate (*Baseline*)

#### `ACC-07` [Prioritas Utama] — Perubahan *Mapping* / Pengaturan Akun Penjualan di Accurate (2025)
- **Fakta & Sitasi:** Pada laporan Laba/Rugi Accurate 2025, akun `Penjualan (Umum / Non-KIP)` turun menjadi **`Rp 0`** (dari **`Rp 11,19 M` di 2024**), lalu kembali bersaldo **`Rp 273,09 jt` di Jan–Nov 2026** `[TERVERIFIKASI]` *(Sumber: `01_Penelaahan_Laba_Rugi_2020-2026.md`, Bagian 2)*.
- **Pertanyaan:** Apakah pada awal 2025 dilakukan perubahan pemetaan akun default penjualan pada master barang/kategori barang, sehingga seluruh transaksi penjualan otomatis terposting ke `Penjualan - KIP`? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Pengaturan *Akun Perkiraan* pada kategori barang & riwayat perubahan master data Accurate.
- ***Cross-Ref* Keuangan:** `KEU-03`.

#### `ACC-08` [Prioritas Utama] — Prosedur Standar Koreksi, `Ubah`, dan `Hapus`→`Buat` Ulang
- **Pertanyaan:** Bagaimana SOP koreksi apabila terjadi kesalahan input pada `Faktur Penjualan`, `Penerimaan Penjualan`, `Retur Penjualan`, atau `Jurnal Umum` di Accurate? Apakah staf diperbolehkan langsung melakukan `Hapus` lalu `Buat` ulang dengan nomor referensi yang sama tanpa jurnal koreksi atau persetujuan tertulis atasan?
- **Dokumen Pembanding:** SOP administrasi sistem/akuntansi tertulis.

---

### Fase 2 — Lonjakan Log `Ubah`/`Hapus`, Mekanisme `Lunas`, & Gelombang *Late Edit*

#### `ACC-09` [Prioritas Utama] — Lonjakan Drastis `Ubah` (+91,3%), `Hapus` & `Jurnal Umum` (+763%)
- **Fakta & Sitasi:** Dari total populasi **`225.794` *record*** (2020–2026) `[TERVERIFIKASI]`:
  - **`Ubah`** melonjak dari `8.393` (2024) → `11.523` (2025) → **`16.056` (2026)** (+91,3%; rasio `Ubah`/`Buat` naik dari `32,5%` ke **`69,1%`**).
  - **`Hapus`** melonjak menjadi **`922` (2025)** (dominan `Pembayaran Pembelian`: `582`) dan **`340` (2026)** (dominan `Penerimaan Penjualan`: **`119`** dan `Jurnal Umum`: **`72`**).
  - Volume total aktivitas **`Jurnal Umum`** melonjak dari **`16` (2021)** → **`109` (2024)** → **`310` (2025)** → **`941` (2026)** (+763% vs 2024).  
  *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 1.1–1.2 & 6)*.
- **Pertanyaan:** Apa penyebab teknis/operasional di balik lonjakan masif `Ubah`, `Hapus`, serta aktivitas `Jurnal Umum` pada 2025–2026? Siapa yang menginstruksikan penghapusan `582` `Pembayaran Pembelian` (2025) serta `119` `Penerimaan Penjualan` dan `72` `Jurnal Umum` (2026)? `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** `Log_Hapus_Prioritas_2020-2026.csv` & tab *Riwayat* Accurate Web.

#### `ACC-10` [Prioritas Utama] — Mekanisme Sistem Accurate Menjadikan Faktur `Lunas` dengan `Pembayaran < Total`
- **Fakta & Sitasi:** Terdapat **725 faktur** (2020–2026) dengan selisih `Total − (Pembayaran + Piutang + Piutang Pajak) > Rp 1` senilai **`Rp 2.818.307.542,90`**, yang mayoritas berstatus **`Lunas`** meskipun kolom `Pembayaran` tercatat `Rp 0` atau lebih kecil dari `Total` `[TERVERIFIKASI]` *(angka faktur)* *(Sumber: `04_Pemeriksaan_Faktur_Penjualan_Tahunan.md`, Ringkasan Lintas Tahun; `05_Daftar_Faktur_Gap_2021-2026.md`)*.
- **Pertanyaan:** Fitur atau perlakuan transaksi apa saja di dalam Accurate yang mengubah status faktur menjadi `Lunas` tanpa mengisi penuh kolom `Pembayaran` pada ekspor *Rincian Faktur Penjualan* (mis. aplikasi `Retur Penjualan`, `Kredit Memo`, `Uang Muka`, `Diskon` pada modul `Penerimaan Penjualan`, *write-off*, atau *setting* tertentu)? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Demo/sampel 3 faktur di Accurate Web + *Rincian Penerimaan Penjualan* & *Rincian Retur Penjualan*.
- ***Cross-Ref* Keuangan:** `KEU-17`, `KEU-18`.

#### `ACC-11` [Prioritas Utama] — Gelombang *Late Edit* / *Backdate* (> 90 Hari) Berpuncak di Sep–Okt 2026
- **Fakta & Sitasi:** Dari **`4.301` *record*** dengan jeda `Tgl Log − Tgl Transaksi > 90 hari` (atau lintas tahun > 30 hari) pada 2020–2026, **10 besar bulan terbanyak seluruhnya berada di tahun 2026**, dengan puncak di **Oktober 2026 (`674` *record*: `Jurnal Umum` 210, `Penerimaan Penjualan` 460, `Faktur Penjualan` 4)** dan **September 2026 (`554` *record*: `Jurnal Umum` 197, `Penerimaan Penjualan` 353, `Faktur Penjualan` 4)** `[TERVERIFIKASI]` *(metadata)* *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 3.2)*.
- **Pertanyaan:**
  1. Proyek, instruksi, atau aktivitas rekonsiliasi apa yang menyebabkan ratusan transaksi historis diubah secara massal sepanjang 2026 (khususnya September–Oktober 2026)?
  2. Apakah ada memo/persetujuan tertulis manajemen untuk membuka kembali dan memodifikasi transaksi periode buku tahun-tahun sebelumnya? `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** `Log_Late_Edit_Backdate_90Hari_2020-2026.csv` & instruksi tertulis/email internal Sep–Okt 2026.
- ***Cross-Ref* Keuangan:** `KEU-17`.

---

### Fase 3 — Konfrontasi Nomor Referensi Spesifik (Tab *Riwayat* Accurate Web)

#### `ACC-12` [Klarifikasi Sekunder/Teknis — 2020–2023] — Pola `Hapus`→`Buat` Ulang, Penghapusan Lama Okt 2026, & Korelasi `JV`/`IA`/`SRT`
- **Fakta & Sitasi:** `[TERVERIFIKASI]` *(metadata)* *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 2.1–2.3, 3.1, 6 & 7)*:
  1. **Pola `Hapus` → `Buat` Ulang (`244` dari `701` hapus prioritas / `34,8%`):** termasuk `INV-Mksr/01/2022/00004`, `INV-Mksr/01/2022/00006`, `102001.2022.12.00171`, `102001.2023.12.00197`, `SRT/12/2020/00002` (hapus `Admin` & buat ulang `Desyana` di hari sama), serta sejumlah `JV` (`JV/04/2021/01495`, `JV/10/2022/01686`, `JV/12/2023/00324–00326`).
  2. **Penghapusan transaksi 2020–2021 pada Okt 2026:** `JV/11/2020/00065` (jeda **`2.132` hari**), `JV/12/2020/00900` (**`2.109` hari**), **`JV/01/2026/00677`** (nomor seri **2026**, Tgl Trx **`28 Feb 2021`**, **`2.042` hari**), `102001.2021.07.00343` (**`1.906` hari**, `finance`), `100001.2021.08.00097` (**`1.873` hari**, `Lastri Accounting`).
  3. **Faktur bertanggal 2016:** `INV/01/2016/00001` & `00002` bertanggal `19 Jan 2016` namun baru dibuat `03 Agt 2021` oleh `finance` (jeda **`2.023` hari**).
  4. **Korelasi L/R 2022–2023:** ≥ 15 `JV` seri 2020–2021 bertanggal `30 Apr 2022` diubah massal `Accounting` (incl. `JV/10/2021/01953`, **`17×` `Ubah`**); 11 *record* `IA` Agt 2022 (`IA/08/2022/00001–00004`, `IA-Mksr/08/2022/00001`, `DFT.00379` oleh `Garnadi Tandjo` & `Lastri Accounting`); 8 retur `SRT/11/2022/00014–00021` dihapus massal `Admin` `01 Feb 2023`; dan `SRT/02/2023/00006` dihapus `Admin` `07 Mar 2023` bertepatan dengan pembuatan & `2×` `Ubah` `SRT/02/2023/00012` oleh `Desyana Ayu Wulandari`.
- **Pertanyaan:** Apa alasan perubahan/penghapusan dan apa perbedaan isi (*before vs after*) pada masing-masing kelompok referensi di atas? Khususnya mengapa `JV/01/2026/00677` memiliki nomor seri 2026 namun bertanggal transaksi 2021, dan mengapa 8 retur `SRT/11/2022/00014–00021` dihapus massal sekaligus? `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Tab *Riwayat* Accurate Web & arsip fisik dokumen 2020–2023.
- ***Cross-Ref* Keuangan:** `KEU-08`, `KEU-09`, `KEU-10`, `KEU-18`.

#### `ACC-13` [Prioritas Utama] — Transaksi Diedit Berulang Ekstrem (≥ 12×), Seri `07/2025`→2026, & Edit `CV KAKA`
- **Fakta & Sitasi:** Sebanyak **`1.461` nomor referensi** pada 4 modul inti mengalami `Ubah ≥ 3×` (2020–2026), dengan kasus paling ekstrem `[TERVERIFIKASI]` *(metadata)*:
  - **`102001.2023.08.00004`** (`Ubah` **`25×`** dlm 20 hari, `Lastri Accounting`; `Accounting`) & **`102001.2023.10.00009`** (**`20×`** dlm 67 hari)
  - **Kelompok seri `07/2025` yang tanggal transaksinya bergeser ke tahun `2026`:** **`102001.2025.07.00020`** (**`18×`**, Tgl Trx **`31 Jan 2026`**, edit `15 Jul 2025 s/d 29 Sep 2026`), **`00063`** (**`14×`**, Tgl Trx **`10 Feb 2026`**, edit s/d `30 Sep 2026`), **`00016`** (**`13×`**, Tgl Trx **`02 Agt 2026`**, edit s/d `29 Sep 2026`), serta `00065`, `00030`, `00135`
  - **`102001.2024.01.00338`** (**`17×`**, jeda **`987` hari** s/d `10 Okt 2026`), **`102001.2023.10.00276`** (**`16×`**, jeda **`1.116` hari**), **`102001.2023.01.00002`** (**`15×`**, jeda **`1.306` hari**)
  - **`INV/06/2023/00334`** (**`18×`**), **`INV/06/2023/00062`** (**`17×`**), **`INV/10/2023/00139`** (**`16×`**, jeda **`1.087` hari** s/d `30 Sep 2026`), **`INV/11/2025/00222`** (**`13×`**)
  - **Korelasi Anomali A1 (`KKP 07`):** Keempat faktur **`CV KAKA`** (`INV/03/2026/00052–00055`) dibuat oleh `Miranda` pada **`04 Mar 2026`** (*post-dated* +1 hari ke `05 Mar 2026`) dan **keempatnya diubah oleh `Lastri Accounting` pada `04 Mar 2026`** *(log baris 172882–172959)*; `INV/05/2026/00032` (`Toko Salam`) diubah `Lastri Accounting` `05 Mei 2026` *(baris 125906)*; `INV/06/2026/00059` (`PT.BAZIC BANGKIT INDONESIA`) diubah `Lastri Accounting` `05 Jun 2026` *(baris 112539)*.  
  *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 4 & 7; `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 2.A1)*.
- **Pertanyaan:**
  1. Field apa yang diubah berulang kali (nominal, diskon, metode bayar, akun bank, atau tanggal transaksi) pada daftar transaksi di atas?
  2. Mengapa kelompok `Penerimaan Penjualan` bernomor seri **`07/2025`** (mulai diedit `15 Jul 2025`) bergeser tanggal transaksinya ke **`31 Jan 2026`**, **`10 Feb 2026`**, dan **`02 Agt 2026`**, lalu diedit ulang massal pada **Sep 2026**?
  3. Perubahan apa yang dilakukan `Lastri Accounting` terhadap faktur `CV KAKA` (`00052–00055`), `Toko Salam` (`00032`), dan `PT.BAZIC BANGKIT INDONESIA` (`00059`) tepat pada hari pembuatannya? `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** `Log_Edit_Berulang_2020-2026.csv`, tab *Riwayat* Accurate Web, dan mutasi rekening koran.
- ***Cross-Ref* Keuangan:** `KEU-14`.

---

## Bagian C — Admin Pembuat Faktur (`Miranda`, `Lastri Accounting`), Gudang (`Wati`), & Tim Sales

#### `ACC-14` [Prioritas Utama] — Peringatan Duplikasi & Alur Tarik SO/DO ke Faktur (Anomali C, A1, B)
- **Fakta & Sitasi:** Seluruh **5 pasang Anomali A1** (`Rp 31,42 jt`) dan mayoritas **Anomali C** (`84` kelompok baris ganda / kelebihan **`Rp 164,12 jt`**) dibuat oleh **`Miranda`** (**`Rp 162.480.125,19`** vs `Lastri Accounting` **`Rp 1.635.493,50`**) `[TERVERIFIKASI]` *(Sumber: `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 2–4)*.
- **Pertanyaan:**
  1. Bagaimana alur teknis Anda menarik data `Pesanan Penjualan` (SO) / `Pengiriman Pesanan` (DO) ke `Faktur Penjualan` di Accurate — apakah sistem memungkinkan satu SO/DO atau baris barang ditarik lebih dari satu kali ke faktur yang sama?
  2. Apakah Accurate memunculkan peringatan (*warning*) apabila ada kode barang identik dalam satu faktur atau dua faktur sama persis pada hari yang sama? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** *Setting* `Preferensi` penjualan Accurate & contoh kasus `INV/10/2026/00163`, `INV/03/2026/00136`, `INV/11/2026/00326`, dan `INV/05/2026/00110`.
- ***Cross-Ref* Keuangan:** `KEU-15`, `KEU-16`.

#### `ACC-15` [Klarifikasi Sekunder/Teknis] — Perubahan Tanggal Lintas Bulan (`INV/11/2026/00057`) & `Tanggal Maju`
- **Fakta & Sitasi:** Ditemukan **`INV/11/2026/00057`** (`Subur, Tk`, `Rp 2.550,00`, `Miranda`) yang nomor serinya berbulan **November 2026** tetapi bertanggal transaksi **`2026-10-28`**: log mencatat `Buat` **`05 Nov 2026`** *(TglTrx `05 Nov 2026`)* lalu `Ubah` **`05 Nov 2026`** *(TglTrx mundur ke `28 Okt 2026`, baris 22901 & 22898)*. Selain itu, secara kumulatif terdapat `Tanggal Maju (< 0 hari)` masif pada `Pengiriman Pesanan` (**`9.701`** `Buat`) dan `Faktur Penjualan` (**`7.079`** `Buat`, **`1.280`** `Ubah`) `[TERVERIFIKASI]` *(Sumber: `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 5; `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 3.1)*.
- **Pertanyaan:**
  1. Atas dasar apa tanggal transaksi `INV/11/2026/00057` diubah mundur lintas bulan ke `28 Okt 2026` tanpa mengubah nomor seri `INV/11/`?
  2. Apakah praktik pembuatan dokumen bertanggal maju (*post-dated*, seperti `CV KAKA` dibuat `04 Mar` untuk tanggal `05 Mar`) merupakan prosedur operasional standar? `[PERLU KONFIRMASI]`

#### `ACC-16` [Klarifikasi Sekunder/Teknis] — Inkonsistensi Master Nama Pelanggan (20 Faktur) & *Setting* PPN Historis
- **Fakta & Sitasi:** Ditemukan **20 faktur tahun 2026** yang memuat dua variasi penulisan nama pelanggan dalam 1 nomor faktur (`SEDERHANA DAGANG HUTAMA` vs `... PT`: 13 faktur; `PT FAJAR AGUNG` vs `... INDOCEMERLANG`: 4 faktur; `CV WINATARA  HARMONI` vs `... SEMESTA`: 3 faktur). Pada periode historis 2021–2022 ditemukan selisih header negatif akibat PPN eksklusif pada `PT KHARISMA INTERPLAST PRA` (`2021`: `-Rp 348,75 jt`; `2022`: `INV/04/2022/00243` `-Rp 366.300,00`) `[TERVERIFIKASI]` *(Sumber: `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 6; `04_Pemeriksaan_Faktur_Penjualan_Tahunan.md`, Tahun 2021–2022)*.
- **Pertanyaan:** Mengapa dalam satu nomor faktur dapat muncul dua versi nama pelanggan yang berbeda di hasil ekspor Accurate (apakah akibat perubahan nama master pelanggan atau fitur cetak/field terpisah)? Apakah pengaturan PPN inklusif/eksklusif pada pelanggan `PT KHARISMA INTERPLAST PRA` kini sudah distandarisasi? `[PERLU KONFIRMASI]`

#### `ACC-17` [Prioritas Utama] — Parsing Formula Diskon Item & Wewenang Input Diskon Header
- **Fakta & Sitasi:** Accurate menerima string diskon terpotong tanda titik/koma (`25+2.`, `25+7.`, `17,5+5+15+14,`) pada 2021, 2022 (`INV-Mksr/01/2022/00003`), 2025 (`INV/12/2025/00285`, `-Rp 260.870,63`), dan 2026 (`INV/01/2026/00062` `-Rp 260.870,63`; `INV/08/2026/00262` `-Rp 214.150,50`), serta 5 baris 2024 & `INV/10/2023/00341` (`-Rp 10,46 jt`) tanpa string `Diskon %` namun `Total Harga < Qty × @Harga`. Di sisi lain, **`Miranda`** menginput **`Rp 1.112.984.100,00`** diskon header 2026 tanpa kontrol sistem persetujuan berjenjang yang terlihat di cetak akses grup `[TERVERIFIKASI]` *(Sumber: `04_Pemeriksaan_Faktur_Penjualan_Tahunan.md`, Tahun 2021–2026; `07_Rincian_Anomali_Faktur_Penjualan_2026.md`, Bagian 1)*.
- **Pertanyaan:**
  1. Bagaimana cara Accurate menghitung baris diskon saat tanda titik/koma tertinggal di akhir string (apakah menjadi potongan nominal/kesalahan sistem)?
  2. Apakah ada tahap *review* kedua atau fitur *approval workflow* di Accurate sebelum faktur berdiskon header besar disimpan/dicetak? `[PERLU KONFIRMASI]`
- ***Cross-Ref* Keuangan:** `KEU-06`, `KEU-20`.

#### `ACC-18` [Prioritas Utama] — Penggunaan Hak Akses Diskon & Ubah Tanggal oleh Gudang (`Wati`) & Sales
- **Fakta & Sitasi:** Di log aktivitas 2020–2026 tercatat **`237` tindakan `Ubah`** dan **`7` `Hapus`** pada **`Penyesuaian Harga/Diskon`**, sementara grup `Warehouse and Delivery` (`Wati`), `Sales Dept`, dan `Sales Operator` memiliki hak penuh tersebut (`Wati` juga memiliki hak `Ubah Tanggal`) `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 1.2 & 5.3)*.
- **Pertanyaan:** Apakah Anda pernah menggunakan hak akses tersebut untuk membuat/mengubah penyesuaian harga/diskon atau mengubah tanggal faktur/penerimaan/retur penjualan? Jika pernah, atas perintah/persetujuan tertulis siapa? `[PERLU KONFIRMASI]`
- ***Cross-Ref* Keuangan:** `KEU-24`.

#### `ACC-19` [Prioritas Utama] — Keamanan Kredensial & Aktivitas Akhir Pekan Tim Sales
- **Fakta & Sitasi:** Akun sales lapangan mencatat aktivitas `Ubah`/`Hapus` akhir pekan (`Sales 2`: `51`, `BOMBOM`: `46`, `Sales 3`: `30`) serta ratusan IP dinamis unik (`BOMBOM`: `648`, `Sales 2`: `448`, `M RONI SUBEKTI`: `352`, `Sales 3`: `309`) `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 5.2 & 5.4)*.
- **Pertanyaan:** Apakah akun Anda hanya dipakai sendiri (tidak dipinjamkan ke admin/sales lain) dan pernahkah terjadi login/perubahan transaksi dari perangkat yang tidak Anda kenali? `[PERLU KONFIRMASI]`

---

## Bagian D — Admin IT / Vendor Accurate (Teknis & Penguatan Kontrol)

#### `ACC-20` [Klarifikasi Sekunder/Teknis] — Ekspor *Audit Trail* Detail & Rencana Pengerasan Kontrol Sistem
- **Pertanyaan:**
  1. Apakah Accurate Web memungkinkan ekspor otomatis *audit trail* detail (*before vs after* termasuk nominal & field yang berubah) secara massal untuk daftar nomor referensi prioritas pada `ACC-12` dan `ACC-13`?
  2. Apa kendala teknis untuk segera menerapkan: **(a)** akun individual per karyawan (menghapus akun generik `Accounting`/`finance`/`Admin`), **(b)** penguncian periode buku bulanan, **(c)** pencabutan hak ubah/hapus transaksi ber-e-Faktur, **(d)** pencabutan hak diskon & ubah tanggal dari `Gudang`/`Sales`, serta **(e)** peringatan duplikasi kode barang/faktur pada hari sama dan validasi format input diskon? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Dokumentasi fitur Accurate Web & rencana aksi perbaikan *internal control* (untuk Bab V LHAI).

---

## Bagian E — Tambahan Validasi Silang *Memo Temuan Awal* (`KKP-TAHAP2-11`)

#### `ACC-21` [Prioritas Utama] — Klaster *Backdate* `102001.2024.01.00345–00351`, Modul Non-PP Sep–Okt 2026, & Input Pasca 10 Nov 2026
- **Fakta & Sitasi:** Validasi silang *Memo Temuan Awal* (4 Des 2026) terhadap raw Log Aktivitas Accurate 2020–2026 mengungkap hal berikut `[TERVERIFIKASI]` *(metadata)* *(Sumber: `11_Validasi_Memo_Temuan_Internal.md`, Bagian 2–4)*:
  1. **Klaster `102001.2024.01.00345` s.d. `00351`** (seluruhnya `Lastri Accounting` / `yenyen@aprindo.co.id`, *backdate* ke Jan 2024 pada `29 Sep – 10 Okt 2026`):
     - `00345` (`Buat` `29 Sep 2026`, `Penerimaan`, Tgl Trx `18 Jan 2024`, IP `140.213.2.67` — **identik tanggal & IP** dengan penghapusan `102001.2024.01.00169`)
     - **`00346`** (`Buat` `29 Sep 2026`, `Penerimaan`, `18 Jan 2024`, IP `140.213.2.67`; lalu **`Ubah` 2× pada `01 Okt 2026`**, IP `140.213.0.221`: Tgl Trx **loncat ke `09 Jan 2026` lalu balik ke `12 Feb 2024`**)
     - **`00347`** (`Buat` `30 Sep 2026`, `Penerimaan Penjualan`, `03 Jan 2024`, IP `140.213.2.67`)
     - **`00348`** (`Buat` `01 Okt 2026`, `Penerimaan`, `16 Jan 2024`, IP `140.213.0.221`)
     - **`00349`** (`Buat` `01 Okt 2026`, `Penerimaan`, `02 Jan 2024`, IP `140.213.0.221`)
     - **`00350`** (`Buat` `01 Okt 2026`, `Penerimaan Penjualan`, `18 Jan 2024`, IP `140.213.0.221`)
     - **`00351`** (`Buat` `10 Okt 2026`, `Penerimaan Penjualan`, `16 Jan 2024`, IP `110.138.188.161`)
  2. **Perubahan tambahan pada kasus spesifik Memo:** `102001.2025.02.00217` semula dibuat `13 Mar 2025` dengan Tgl Trx `01 Feb 2025` lalu mundur ke `02 Des 2023` (diubah `28 Jul` & `26 Sep 2026`); `102001.2025.11.00004` (`Nusantara Grosir ATK`) ikut diubah **`09 Okt 2026`** (jeda 339 hari).
  3. **Perubahan modul non-`Penerimaan Penjualan` pada `29 Sep – 21 Okt 2026` (Tgl Trx 2020–2025):** `Jurnal Umum` (**283 baris / 210 ref**), `Pembayaran` (**117 baris / 111 ref**), `Penerimaan` (**50 baris / 28 ref**), `Pembayaran Pembelian` (15), `Aset Tetap` (14), `Penyesuaian Persediaan` (8), `Retur Pembelian` (8), dan `Faktur Penjualan` (5).
  4. **Lonjakan input pasca *cut-off* Memo (`11 Nov – 22 Des 2026`):** Akun `Accounting` (`makasar@aprindo.co.id`) menginput **`496` `Penerimaan Penjualan` baru** (bandingkan `79` pada periode `1 Jan – 10 Nov 2026`).
- **Pertanyaan:**
  1. Atas dasar dokumen dan instruksi siapa bukti berurutan `102001.2024.01.00346` s.d. `00351` dibuat *backdate* ke Jan 2024 pada 29 Sep – 10 Okt 2026, serta mengapa tanggal `00346` diubah loncat dari `18 Jan 2024` ke `09 Jan 2026` lalu ke `12 Feb 2024` pada `01 Okt 2026`?
  2. Apa alasan pemunduran tanggal `102001.2025.02.00217` (dari `01 Feb 2025` ke `02 Des 2023`) dan pengubahan `102001.2025.11.00004` pada `09 Okt 2026`?
  3. Perubahan apa yang dilakukan pada `210` `Jurnal Umum` dan `111` `Pembayaran` selama 29 Sep – 21 Okt 2026, serta proyek apa yang mendorong input `496` `Penerimaan Penjualan` baru oleh akun `Accounting` setelah 10 Nov 2026? `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Tab *Riwayat / Audit Trail* Accurate Web untuk seluruh nomor bukti di atas, rekening koran BCA `069-5555755`, dan memo koreksi pembukuan internal.

#### `ACC-22` [Prioritas Utama] — Konfirmasi Silang `INV/05/2021/00238` vs `INV/06/2021/00491` (`Rp 124.146.000`)
- **Fakta & Sitasi:** *Memo Temuan Awal* (Bag. 9.1.a) menyebut faktur **`INV/06/2021/00491`** atas nama **PT Mediagram Mitra Solusi** senilai **Rp 124.146.000** tidak muncul pada laporan penjualan bulanan pemasaran. Di sisi lain, `KKP 04` (Tahun 2021) & `KKP 05` (baris 542) menemukan nominal **identik `Rp 124.146.000,00`** (`Lunas`, `Pembayaran = Rp 0,00`) pada **`INV/05/2021/00238`** atas nama **`Median Toko`** (`28 Mei 2021`). Di raw Log Accurate 2021, **keduanya tercatat dibuat oleh `Desyana Ayu Wulandari` (`lastri@aprindo.co.id`)**: `INV/05/2021/00238` (`Buat` `14 Jun 2021`) dan `INV/06/2021/00491` (`Buat` `07 Jul 2021`) `[TERVERIFIKASI]` *(metadata)* *(Sumber: `11_Validasi_Memo_Temuan_Internal.md`, Bagian 5.1)*.
- **Pertanyaan:** Mohon dibuka langsung kedua nomor faktur tersebut (`INV/05/2021/00238` dan `INV/06/2021/00491`) di Accurate Web: siapa nama pelanggan, berapa nominal total, bagaimana status pelunasannya, dan apakah salah satunya merupakan penggantian atau duplikasi dari faktur yang lain? `[PERLU KONFIRMASI]`
- **Dokumen Pembanding:** Cetakan Accurate Web & dokumen fisik (PO, Surat Jalan, faktur pajak/e-Faktur) kedua faktur tersebut.
- ***Cross-Ref* Keuangan:** `KEU-25`.
