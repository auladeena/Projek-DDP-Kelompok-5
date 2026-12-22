#Dirapihkan Oleh Intan
def hitung_rekap(daftar_laporan):
    """Menghitung total laporan, rekap per status, dan rekap per fasilitas.
    Mendukung list berisi objek laporan (punya .status dan .fasilitas)
    maupun list berisi dictionary.
    """
    total = len(daftar_laporan)
    rekap_status = {
        "Menunggu": 0,
        "Diproses": 0,
        "Selesai": 0,
    }
    rekap_fasilitas = {}

    for laporan in daftar_laporan:
        if isinstance(laporan, dict):
            status = laporan.get("Status") or laporan.get("status")
            fasilitas = laporan.get("Fasilitas") or laporan.get("fasilitas") or "Tidak Diketahui"
        else:
            status = getattr(laporan, "status", None)
            fasilitas = getattr(laporan, "fasilitas", None) or "Tidak Diketahui"

        if status in rekap_status:
            rekap_status[status] += 1

        rekap_fasilitas[fasilitas] = rekap_fasilitas.get(fasilitas, 0) + 1

    return {
        "total": total,
        "menunggu": rekap_status["Menunggu"],
        "diproses": rekap_status["Diproses"],
        "selesai": rekap_status["Selesai"],
        "per_status": rekap_status,
        "per_fasilitas": rekap_fasilitas,
    }
