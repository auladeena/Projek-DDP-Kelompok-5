# Modul Validasi Input
def validasi_input(nama, fasilitas, lokasi, deskripsi):
    daftar_fasilitas = [
        "AC",
        "Proyektor",
        "Lampu",
        "Kursi",
        "Meja",
        "Toilet"
    ]

    if not nama.strip():
        return False, "Nama pelapor harus diisi"

    if fasilitas not in daftar_fasilitas:
        return False, "Fasilitas tidak valid"

    if not lokasi.strip():
        return False, "Lokasi harus diisi"

    if not deskripsi.strip():
        return False, "Deskripsi harus diisi"

    return True, "Data berhasil divalidasi"


# Contoh pengujian
hasil, pesan = validasi_input(
    "Andi",
    "Proyektor",
    "Ruang 201",
    ""
)

print(hasil)
print(pesan)
