"""
logika.py - Modul logika aplikasi FixCampus.
Penulis bagian ini: Muhammad Alvarrel Atta Alwi (Pengembang Logika)

Isi modul:
  - class LaporanKerusakan (+ turunan LaporanDarurat)
  - fungsi pengelola data: buat nomor, tambah, cari, perbarui status, tabel, hapus
Fungsi validasi_input() ditulis Zidane di validasi.py.
Fungsi hitung_rekap() ditulis Intan (memakai atribut .fasilitas dan .status).
"""

from validasi import validasi_input

# Tuple: data tetap yang tidak boleh berubah
# Dirapihkan oleh Alvarrel
STATUS_VALID = ("Menunggu", "Diproses", "Selesai")


# =====================================================================
# CLASS
# =====================================================================
class LaporanKerusakan:
    """Satu laporan kerusakan fasilitas kampus (satu objek = satu tiket)."""

    def __init__(self, nomor, nama_pelapor, fasilitas, lokasi, deskripsi):
        self.nomor = nomor
        self.nama_pelapor = nama_pelapor
        self.fasilitas = fasilitas
        self.lokasi = lokasi
        self.deskripsi = deskripsi
        self.status = "Menunggu"  # status awal setiap laporan baru

    def ubah_status(self, status_baru):
        """Ubah status. Return (berhasil, pesan)."""
        if status_baru in STATUS_VALID:
            self.status = status_baru
            return True, "Status berhasil diperbarui"
        return False, "Status tidak valid"

    def ke_dict(self):
        """Ubah objek menjadi dictionary (untuk tabel di Streamlit)."""
        return {
            "Nomor": self.nomor,
            "Pelapor": self.nama_pelapor,
            "Fasilitas": self.fasilitas,
            "Lokasi": self.lokasi,
            "Deskripsi": self.deskripsi,
            "Status": self.status,
        }

    def tampilkan_info(self):
        """Detail satu laporan dalam bentuk teks (untuk fitur Cari)."""
        data = self.ke_dict()
        baris = []
        for kunci, nilai in data.items():
            baris.append(kunci + ": " + str(nilai))
        return "\n".join(baris)


class LaporanDarurat(LaporanKerusakan):
    """Turunan LaporanKerusakan (inheritance) untuk kerusakan mendesak."""

    def __init__(self, nomor, nama_pelapor, fasilitas, lokasi, deskripsi):
        super().__init__(nomor, nama_pelapor, fasilitas, lokasi, deskripsi)
        self.prioritas = "Tinggi"

    def ke_dict(self):
        data = super().ke_dict()  # pakai ulang method induk
        data["Prioritas"] = self.prioritas
        return data


# =====================================================================
# FUNGSI PENGELOLA DATA
# =====================================================================
def buat_nomor_laporan(daftar_laporan):
    """Buat nomor tiket unik berurutan, contoh FC-001, FC-002."""
    urutan = len(daftar_laporan) + 1
    return "FC-" + str(urutan).zfill(3)


def tambah_laporan(daftar_laporan, nama, fasilitas, lokasi, deskripsi, darurat=False):
    """Validasi lalu simpan laporan baru.
    Return (berhasil, pesan, laporan). laporan = None bila gagal.
    """
    valid, pesan = validasi_input(nama, fasilitas, lokasi, deskripsi)
    if not valid:
        return False, pesan, None

    nomor = buat_nomor_laporan(daftar_laporan)
    nama = nama.strip()
    lokasi = lokasi.strip()
    deskripsi = deskripsi.strip()
    if darurat:
        laporan = LaporanDarurat(nomor, nama, fasilitas, lokasi, deskripsi)
    else:
        laporan = LaporanKerusakan(nomor, nama, fasilitas, lokasi, deskripsi)
    daftar_laporan.append(laporan)
    return True, "Laporan berhasil dikirim. Nomor tiket: " + nomor, laporan


def cari_laporan(daftar_laporan, nomor):
    """Cari laporan berdasarkan nomor tiket. Return objek atau None."""
    nomor = nomor.strip().upper()
    for laporan in daftar_laporan:
        if laporan.nomor == nomor:
            return laporan  # langsung berhenti saat ketemu
    return None


def perbarui_status(daftar_laporan, nomor, status_baru):
    """Cari laporan lalu ubah statusnya. Return (berhasil, pesan)."""
    laporan = cari_laporan(daftar_laporan, nomor)
    if laporan is None:
        return False, "Laporan tidak ditemukan"
    return laporan.ubah_status(status_baru)


def daftar_ke_tabel(daftar_laporan):
    """Ubah list objek laporan menjadi list of dictionary untuk tabel."""
    tabel = []
    for laporan in daftar_laporan:
        tabel.append(laporan.ke_dict())
    return tabel


def hapus_laporan(daftar_laporan, nomor):
    """Cari laporan berdasarkan nomor lalu hapus dari list."""
    laporan = cari_laporan(daftar_laporan, nomor)
    if laporan is None:
        return False, "Laporan tidak ditemukan"
    
    daftar_laporan.remove(laporan)
    return True, "Laporan berhasil dihapus dari sistem"


# =====================================================================
# UJI KONSOL (python logika.py) - tidak jalan saat di-import app.py
# =====================================================================
if __name__ == "__main__":
    data = []
    print(tambah_laporan(data, "Andi", "Proyektor", "Ruang 201", "Mati")[:2])
    print(tambah_laporan(data, "", "AC", "Lab 1", "Bocor")[:2])       # gagal
    print(tambah_laporan(data, "Sari", "AC", "Lab 1", "Panas", True)[:2])
    print(perbarui_status(data, "fc-002", "Diproses"))
    print(perbarui_status(data, "FC-002", "Rusak"))                    # gagal
    print(perbarui_status(data, "FC-999", "Selesai"))                  # gagal
    print(daftar_ke_tabel(data))
    print(cari_laporan(data, "FC-001").tampilkan_info())
    print(hapus_laporan(data, "FC-001"))
