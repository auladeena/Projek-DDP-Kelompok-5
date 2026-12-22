# FixCampus

Aplikasi Pelaporan Kerusakan Fasilitas Kampus  
Project Dasar-Dasar Pemrograman (DDP) — Kelompok 5, TI02.

**Tautan Aplikasi:** https://projek-ddp-kelompok-5git-kmtyfjgnxgsrdcvrkeubqz.streamlit.app/

## 1. Deskripsi

FixCampus adalah aplikasi berbasis web yang dibuat menggunakan Python dan Streamlit untuk membantu proses pelaporan kerusakan fasilitas kampus. Mahasiswa dapat mengirim laporan kerusakan dengan mengisi nama pelapor, jenis fasilitas, lokasi, dan deskripsi kerusakan. Pengelola/admin dapat melihat laporan, mencari laporan berdasarkan nomor tiket, memperbarui status perbaikan, serta menghapus laporan yang tidak diperlukan.

## 2. Tujuan

- Memudahkan mahasiswa menyampaikan laporan kerusakan fasilitas kampus.
- Membantu pengelola melihat dan mengelola laporan yang masuk.
- Menyediakan nomor tiket untuk memudahkan pencarian laporan.
- Menampilkan rekap jumlah laporan berdasarkan status.

## 3. Fitur Aplikasi

### Mahasiswa (User)

- Mengisi formulir laporan kerusakan.
- Memilih jenis fasilitas: AC, Proyektor, Lampu, Kursi, Meja, atau Toilet.
- Mengisi lokasi dan deskripsi kerusakan.
- Menandai laporan sebagai prioritas.
- Melihat daftar laporan yang sudah masuk.
- Mencari laporan menggunakan nomor tiket.
- Mengunduh daftar laporan dalam format CSV.

### Admin (Pengelola)

- Login ke mode admin.
- Melihat daftar laporan.
- Mencari laporan berdasarkan nomor tiket.
- Memperbarui status laporan menjadi Menunggu, Diproses, atau Selesai.
- Menghapus laporan setelah memberikan konfirmasi.

### Dashboard Rekap

Dashboard menampilkan total laporan dan jumlah laporan dengan status Menunggu, Diproses, serta Selesai. Rekap dihitung menggunakan fungsi `hitung_rekap()` pada file `hitung.py`.

## 4. Teknologi yang Digunakan

- **Python** — bahasa pemrograman.
- **Streamlit** — membuat antarmuka aplikasi web.
- **Pandas** — mengolah data laporan untuk ditampilkan dalam tabel dan diekspor ke CSV.

## 5. Struktur File Utama

```text
Projek DDP Kelompok 5/
├── app.py           # Halaman utama dan antarmuka aplikasi Streamlit
├── logika.py        # Class laporan dan fungsi pengelolaan laporan
├── validasi.py      # Validasi data laporan yang dimasukkan
├── hitung.py        # Fungsi perhitungan rekap laporan
├── requirements.txt # Daftar dependensi project
└── README.md        # Dokumentasi project
```

## 6. Penjelasan Modul

### `app.py`

Menjalankan aplikasi Streamlit, mengatur pilihan akses mahasiswa/admin, menampilkan dashboard, formulir laporan, tabel laporan, pencarian, pembaruan status, dan penghapusan laporan. File ini memanggil fungsi dari modul `logika.py` dan `hitung.py`.

### `logika.py`

Berisi:

- `LaporanKerusakan`: class untuk menyimpan data satu laporan.
- `LaporanDarurat`: class turunan untuk laporan dengan prioritas tinggi.
- `buat_nomor_laporan()`: membuat nomor tiket berurutan, misalnya FC-001.
- `tambah_laporan()`: memvalidasi dan menambahkan laporan.
- `cari_laporan()`: mencari laporan berdasarkan nomor tiket.
- `perbarui_status()`: mengubah status laporan.
- `daftar_ke_tabel()`: mengubah data laporan menjadi bentuk tabel.
- `hapus_laporan()`: menghapus laporan berdasarkan nomor tiket.

### `validasi.py`

Berisi fungsi `validasi_input()` untuk memeriksa apakah nama pelapor, fasilitas, lokasi, dan deskripsi sudah sesuai. Nama, lokasi, dan deskripsi tidak boleh kosong, sedangkan fasilitas harus termasuk pilihan yang disediakan.

### `hitung.py`

Berisi fungsi `hitung_rekap(daftar_laporan)` untuk menghitung:

- Jumlah seluruh laporan (`total`).
- Jumlah laporan berstatus Menunggu (`menunggu`).
- Jumlah laporan berstatus Diproses (`diproses`).
- Jumlah laporan berstatus Selesai (`selesai`).
- Rekap berdasarkan status (`per_status`).
- Rekap berdasarkan jenis fasilitas (`per_fasilitas`).

Fungsi ini dapat membaca data laporan berbentuk objek maupun dictionary.

## 7. Persiapan dan Instalasi

Pastikan Python sudah terpasang. Project ini dikembangkan menggunakan Python 3.13.

Buka terminal pada folder project, lalu jalankan:

```bash
python -m venv .venv
```

Aktifkan virtual environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

Install library yang digunakan aplikasi:

```bash
python -m pip install streamlit pandas
```

## 8. Cara Menjalankan Aplikasi

Pastikan terminal berada di folder yang berisi `app.py`, kemudian jalankan:

```bash
streamlit run app.py
```

Aplikasi akan terbuka melalui browser pada alamat lokal yang ditampilkan oleh Streamlit di terminal.

## 9. Alur Penggunaan Singkat

1. Buka aplikasi FixCampus.
2. Pilih mode **User (Mahasiswa)** untuk membuat laporan atau melihat daftar laporan.
3. Isi nama pelapor, fasilitas, lokasi, dan deskripsi kerusakan, lalu kirim laporan.
4. Sistem membuat nomor tiket untuk laporan yang berhasil ditambahkan.
5. Pilih mode **Admin (Pengelola)** dan lakukan login untuk mengelola laporan.
6. Admin dapat mencari laporan, memperbarui status, atau menghapus laporan.
7. Dashboard menampilkan rekap laporan sesuai statusnya.

## 10. Catatan Pengujian

Pengujian aplikasi dapat dilakukan dengan beberapa skenario berikut:

| No. | Skenario | Hasil yang diharapkan |
|---|---|---|
| 1 | Mengirim laporan dengan seluruh data valid | Laporan berhasil ditambahkan dan memperoleh nomor tiket |
| 2 | Mengirim laporan dengan nama kosong | Sistem menolak laporan dan menampilkan pesan validasi |
| 3 | Mengirim laporan dengan lokasi kosong | Sistem menolak laporan dan menampilkan pesan validasi |
| 4 | Mengirim laporan dengan deskripsi kosong | Sistem menolak laporan dan menampilkan pesan validasi |
| 5 | Memilih fasilitas di luar daftar yang diizinkan melalui pemanggilan fungsi | Validasi menolak data fasilitas |
| 6 | Mencari nomor tiket yang tersedia | Detail laporan ditampilkan |
| 7 | Memperbarui status laporan dengan status yang valid | Status laporan berubah |
| 8 | Memperbarui status dengan nomor tiket yang tidak ditemukan | Sistem menampilkan pesan laporan tidak ditemukan |
| 9 | Menghitung rekap laporan | Total dan jumlah setiap status sesuai data laporan |

Catat hasil aktual dan lampirkan screenshot setelah setiap skenario dijalankan.

## 11. Batasan Aplikasi

- Data laporan disimpan di `st.session_state` selama sesi aplikasi berjalan. Data belum menggunakan database permanen dan dapat hilang ketika sesi di-reset atau aplikasi dimulai ulang.
- Fitur unduh menghasilkan file CSV, bukan file Excel `.xlsx`.
- Untuk penggunaan nyata, autentikasi admin perlu ditingkatkan dan kredensial tidak boleh disimpan langsung di dalam source code.

## 12. Anggota dan Pembagian Tugas

Pembagian peran anggota Kelompok 5 berdasarkan proposal proyek akhir DDP adalah sebagai berikut:

| No. | Nama Anggota | Peran | Tanggung Jawab Utama | Fungsi/Class yang Ditulis |
|---|---|---|---|---|
| 1 | Zidane Hafizh Ali | Analis dan Perancang | Merumuskan masalah, menyusun flowchart, dan memastikan fitur sesuai kebutuhan pengguna. | `validasi_input()` |
| 2 | Muhammad Alvarrel Atta Alwi | Pengembang Logika | Menulis modul `logika.py`, membuat class, dan mengolah struktur data. | `class LaporanKerusakan` |
| 3 | Rizkia Auladina | Pengembang Antarmuka dan Deploy | Menulis `app.py`, mengelola repositori GitHub, dan melakukan deploy ke Streamlit. | `tampilkan_form()` |
| 4 | Intan Nirmala | Penguji dan Dokumentasi | Menyusun kasus uji (input benar dan salah), menulis README, dan menyiapkan slide presentasi. | `hitung_rekap()` |

---

**FixCampus — Kelompok 5 DDP TI02**
