# Catatan Kertas Kerja — Informasi Internal Eksekutif & Pengamanan Objektivitas Audit

- **Kode Dokumen:** `KKP-CATATAN-01`
- **Objek Pemeriksaan:** PT Anugerah Prima Indojaya
- **Tanggal Pencatatan:** 27 Desember 2026
- **Klasifikasi Dokumen:** **RAHASIA — Hanya untuk Internal Tim Audit Investigasi (Tim Sunusi)**
- **Status Dokumen:** `[PERLU KONFIRMASI]` — *Catatan informasi awal dari eksekutif/manajemen yang wajib diverifikasi terhadap dokumen formal (SOP, uraian jabatan, SK penunjukan, bukti fisik, dan log sistem) serta tidak boleh menjadi dasar tunggal simpulan audit.*
- **Dokumen Terkait:**
  - [03_Analisis_Log_Aktifitas_2020-2026.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/03_Analisis_Log_Aktifitas_2020-2026.md)
  - [08_Pertanyaan_Audit_Keuangan.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/08_Pertanyaan_Audit_Keuangan.md)
  - [09_Pertanyaan_Sistem_Accurate.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/Kertas%20Kerja/09_Pertanyaan_Sistem_Accurate.md)
  - [kronologi.md](file:///c:/Users/RB%20WAHYU%20W/Documents/Audit%20Investigasi/PT%20ANUGERAH%20PRIMA%20INDOJAYA%20INVESTIGASI/kronologi.md)

---

## 1. Sumber & Kutipan Informasi Eksekutif

> **Sumber:** Catatan/penyampaian internal dari Eksekutif/Manajemen PT Anugerah Prima Indojaya kepada Tim Audit Investigasi (diterima 27 Desember 2026).

Ringkasan poin sebagaimana disampaikan:
1. **Dian** merupakan bagian *finance* yang dipercaya manajemen dan akan mendukung tim Sunusi selama proses audit.
2. Pihak yang sementara dicurigai manajemen adalah **Lastri** — yang bersangkutan **tidak mengetahui** sedang dicurigai dan **tidak mengetahui** adanya audit investigasi (hanya mengetahui adanya audit biasa).
3. **Kelengkapan data fisik** merupakan tanggung jawab **Lastri**.
4. **Kasir (*cashier*) / pemegang kas fisik** adalah **Lastri**.
5. **Penagihan kepada pelanggan (*customer collection*)** dilakukan oleh **Lastri**.

---

## 2. Tabel Pencatatan Terstruktur & Status Bukti

| No | Pihak / Area | Informasi yang Disampaikan | Implikasi Pemeriksaan (Objektif) | Status Bukti | Verifikasi / Bukti Primer yang Dibutuhkan |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Dian** (*Finance*) | Pihak internal *finance* yang dipercaya manajemen dan ditugaskan mendukung tim Sunusi. | Narahubung koordinasi data (*liaison*). Tetap wajib diverifikasi silang (*corroborated*) terhadap sumber primer guna mencegah *bias* kepercayaan dan memastikan akuntabilitas. | `[PERLU KONFIRMASI]` | Surat penugasan internal, uraian jabatan resmi, dan konfirmasi pemetaan akun Accurate *(catatan: nama `Dian` belum tercantum sebagai nama pengguna pada pemetaan log KKP 03)*. |
| 2 | **Lastri** (Fokus Awal Manajemen) | Pihak yang sementara dicurigai manajemen; **tidak mengetahui** status kecurigaan maupun sifat audit investigasi (hanya mengetahui audit biasa). | Diperlakukan sebagai **informasi awal non-final** (*praduga tak bersalah*). Komunikasi/permintaan data selama Tahap 2–4 tetap dibingkai sebagai audit rutin/biasa hingga bukti primer terkunci. | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` | Bukti primer transaksi, rekening koran resmi bank, konfirmasi pelanggan independen, serta tab *Audit Trail* detail Accurate. |
| 3 | **Lastri** (Data Fisik) | Bertanggung jawab atas kelengkapan dokumen/data fisik. | **Risiko kelengkapan bukti:** data fisik berada pada pihak terkait area pemeriksaan sehingga perlu uji kelengkapan (*completeness*) dari sumber independen dan pencatatan serah terima dokumen (*chain of custody*). | `[PERLU KONFIRMASI]` | SOP pengarsipan, daftar indeks dokumen fisik yang diserahkan, dan rekonsiliasi nomor urut dokumen terhadap sistem Accurate. |
| 4 | **Lastri** (Kas / *Cashier*) | Bertanggung jawab sebagai kasir (pemegang kas fisik perusahaan). | Area pengujian utama: *cash count* mendadak (*surprise cash count* bila diperlukan), buku kas harian, bukti kas masuk/keluar, dan rekonsiliasi setoran kas ke rekening bank. | `[PERLU KONFIRMASI]` | Struktur organisasi, uraian tugas kasir, berita acara *cash count*, buku kas, dan slip setoran bank. |
| 5 | **Lastri** (Penagihan / *Collection*) | Melakukan penagihan ke pelanggan (*customer*). | **Indikasi kelemahan pemisahan tugas (*Segregation of Duties* / SoD):** fungsi penagihan piutang, penerimaan/penyimpanan kas fisik, dan penyimpanan dokumen fisik berada pada satu orang (bila terkonfirmasi). | `[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]` | SOP penagihan & penerimaan pembayaran, bukti tanda terima/kuitansi penagihan, jadwal mutasi kas/bank, dan konfirmasi tertulis langsung dari pelanggan. |

---

## 3. Prinsip Independensi, Anti-Bias, dan Ruang Lingkup Menyeluruh

> **Catatan Pengendalian Kualitas Tim Audit:**  
> Meskipun manajemen/eksekutif telah menyampaikan catatan mengenai pihak yang dipercaya (**Dian**) maupun pihak yang sementara dicurigai (**Lastri**), **tim audit wajib menjaga independensi, skeptisisme profesional, dan tidak bersikap bias** (*confirmation bias* maupun *halo bias*).

Penerapan operasional selama penugasan:
1. **Tidak Berfokus pada Satu Individu Saja:** Pengujian dan rekonsiliasi tetap dilakukan secara **menyeluruh (*end-to-end*)** atas seluruh akun pengguna dan fungsi terkait, termasuk namun tidak terbatas pada:
   - Akun **`Lastri Accounting`** (`yenyen@aprindo.co.id`, `37.852` *record*, `22.964` `Ubah`, `231` `Hapus`) dan akun **`Desyana Ayu Wulandari`** (`lastri@aprindo.co.id`, `42.977` *record*, `11.475` `Ubah`, `53` `Hapus`) `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 5.1)*.
   - Akun generik/bersama lainnya: **`Accounting`** (`makasar@aprindo.co.id`, `1.064` `Hapus`), **`finance`** (`finance@aprindo.co.id`, **Super user**, `248` `Hapus`), dan **`Admin`** (`admin@aprindo.co.id`) `[TERVERIFIKASI]` *(Sumber: `03_Analisis_Log_Aktifitas_2020-2026.md`, Bagian 5.1)*.
   - Fungsi **Admin Pembuat Faktur** (`Miranda`), **Gudang & Pengiriman** (`Wati`), **Manajemen/Finance** (`Garnadi Tandjo`), serta **Tim Sales** (`Sales 1` s.d. `Sales 5`, termasuk `BOMBOM` & `M RONI SUBEKTI`).
2. **Standar Bukti yang Sama untuk Semua Pihak:** Seluruh informasi, file, atau penjelasan yang disampaikan oleh **Dian** maupun **Lastri** tetap wajib diuji keandalan dan kelengkapannya melalui dokumen sumber primer dan konfirmasi independen (rekening koran resmi dari bank, balasan konfirmasi pelanggan, dan ekspor langsung sistem Accurate).
3. **Diksi Objektif & Praduga Tak Bersalah:** Sebelum bukti lengkap dan klarifikasi akhir (Tahap 5) diselesaikan, dilarang menyebut nama pihak mana pun sebagai "pelaku" atau "bersalah". Gunakan diksi: *"indikasi penyimpangan"*, *"ketidaksesuaian prosedur/SOP"*, *"selisih yang belum dapat dijelaskan"*, atau *"kelemahan pemisahan tugas"*.

---

## 4. Keterkaitan dengan Risiko *Segregation of Duties* (SoD) & KKP Sebelumnya

1. **Konsentrasi Fungsi Fisik & Operasional (`[INDIKASI/HIPOTESIS]` `[PERLU KONFIRMASI]`):**  
   Jika poin 3, 4, dan 5 terkonfirmasi benar (Lastri memegang kas fisik + penagihan ke pelanggan + kelengkapan data fisik), terjadi tumpang tindih fungsi berisiko tinggi (*custody* + *collection* + *archiving*). Pada sistem Accurate, perlu dipastikan apakah pemegang riil akun `Lastri Accounting` maupun email `lastri@aprindo.co.id` juga memiliki fungsi pencatatan (*recording*) dan modifikasi transaksi (`Ubah`/`Hapus`).
2. **Ketidaksesuaian Identitas Akun di Log Accurate (`[TERVERIFIKASI]` metadata):**  
   Berdasarkan `03_Analisis_Log_Aktifitas_2020-2026.md` Bagian 5.1 & 5.3:
   - Nama pengguna **`Lastri Accounting`** terdaftar dengan email **`yenyen@aprindo.co.id`** (`Yenyen` tercatat di `daftar_karyawan` sebagai `E-0001`).
   - Nama pengguna **`Desyana Ayu Wulandari`** terdaftar dengan email **`lastri@aprindo.co.id`**.
   - Pada cetak `daftar_akses_grup` tanggal 22 Des 2026, grup **`Finance`** (`Garnadi Tandjo`, `Lastri Accounting`) tercatat `Ubah = TIDAK` untuk `Penerimaan Penjualan` dan `Jurnal Umum`, namun log 2020–2026 mencatat `22.964` tindakan `Ubah` oleh akun `Lastri Accounting`.
   - **Implikasi:** Tim audit **tidak boleh mengasumsikan** bahwa seluruh aktivitas pada akun `Lastri Accounting` otomatis dilakukan secara fisik oleh Lastri sebelum kepemilikan kredensial dan riwayat *shared account* dikonfirmasi secara resmi *(lihat `ACC-02` & `ACC-04` di `09_Pertanyaan_Sistem_Accurate.md`)*.
3. **Nama `Dian` Belum Terpetakan di Log Pengguna (`[PERLU KONFIRMASI]`):**  
   Dalam pemetaan nama pengguna log aktivitas `2020–2026` di `KKP 03`, nama `Dian` tidak muncul sebagai nama tampilan pengguna (hanya terdapat nama pelanggan `PD Dian Stationery` pada daftar faktur gap di `KKP 05`). Perlu dikonfirmasi apakah Dian baru bergabung, tidak menggunakan Accurate secara langsung, atau menggunakan salah satu akun generik/bersama (`finance`, `Accounting`, `Admin`, dsb.).

---

## 5. Protokol Pengamanan Kerja (OPSEC) & Tindak Lanjut

- [ ] **Kerahasiaan Status Investigasi:** Jaga kerahasiaan dokumen ini (`KKP-CATATAN-01`); seluruh permintaan dokumen fisik kepada bagian operasional/kasir tetap dibingkai sebagai prosedur audit rutin/biasa selama Tahap 2–4.
- [ ] **Uji Kelengkapan Independen:** Minta **rekening koran resmi langsung dari bank/manajemen** dan lakukan **konfirmasi tertulis langsung ke pelanggan** tanpa melalui perantara *sales* atau kasir/penagihan.
- [ ] **Pemetaan Akun & Wewenang Riil:** Konfirmasikan secara tertulis kepada manajemen/IT mengenai pemegang riil seluruh akun/email (`lastri@`, `yenyen@`, `finance@`, `makasar@`, `admin@`) termasuk status dan akun kerja **Dian**.
- [ ] **Verifikasi SOP & Struktur Organisasi:** Dapatkan struktur organisasi terbaru, uraian tugas resmi (*job description*), serta SOP kasir, penagihan piutang, dan pengarsipan dokumen untuk mengonfirmasi poin 1, 3, 4, dan 5.
- [ ] **Pertimbangan *Cash Count*:** Bila relevan dengan ruang lingkup, pertimbangkan pelaksanaan *cash count* mendadak dengan saksi internal yang independen untuk memvalidasi saldo kas fisik terhadap buku kas.
- [ ] **Gate Kontrol Wawancara (Tahap 5):** Wawancara klarifikasi terhadap Lastri maupun personel lain (termasuk Dian bila diperlukan untuk kejelasan proses) tetap baru dilaksanakan **setelah seluruh bukti dokumen primer terkumpul dan terkunci**.

---

## 6. Log Pembaruan Catatan

| Tanggal | Ringkasan Pembaruan | Pencatat |
| :--- | :--- | :--- |
| 27 Des 2026 | Pembuatan `KKP-CATATAN-01` berdasarkan 5 poin catatan awal eksekutif PT Anugerah Prima Indojaya serta penegasan prinsip independensi/anti-bias dan keterkaitan dengan KKP 03, 08, dan 09. | Asisten Auditor Investigasi |
