import streamlit as st
import pandas as pd

# Import fungsi dari modul logika dan hitung
from logika import tambah_laporan, daftar_ke_tabel, cari_laporan, perbarui_status, hapus_laporan
from hitung import hitung_rekap

# Konfigurasi halaman aplikasi
st.set_page_config(page_title="FixCampus Dashboard", layout="wide")

# Inisialisasi session state
if 'database_laporan' not in st.session_state:
    st.session_state.database_laporan = []

if 'is_admin' not in st.session_state:
    st.session_state.is_admin = False

if 'pesan_sukses' not in st.session_state:
    st.session_state.pesan_sukses = None

# ==========================================
# 1. SIDEBAR & ROLE ACCESS
# ==========================================
with st.sidebar:
    st.title("FixCampus")
    st.markdown("Sistem Pelaporan Fasilitas Kampus Terpadu by Kelompok 5 DDP TI02.")
    st.divider()
    
    st.subheader("Mode Akses")
    role = st.selectbox("Masuk Sebagai:", ["User (Mahasiswa)", "Admin (Pengelola)"])
    
    if role == "Admin (Pengelola)" and not st.session_state.is_admin:
        password_admin = st.text_input("Masukkan Password Admin", type="password")
        if st.button("Login Admin", type="primary"):
            if password_admin == "kelompok5DDPTI02":
                st.session_state.is_admin = True
                st.rerun()
            else:
                st.error("Password Salah! Coba lagi.")
                
    elif role == "Admin (Pengelola)" and st.session_state.is_admin:
        st.success("Login Admin Berhasil")
        if st.button("Logout"):
            st.session_state.is_admin = False
            st.rerun()
            
    st.info(f"Status: **{role}**")

# ==========================================
# 2. HEADER UTAMA & METRICS (Dashboard Rekap)
# ==========================================
st.title("Dashboard Pelaporan Kerusakan Fasilitas Kampus STT-Nurul Fikri")

rekap = hitung_rekap(st.session_state.database_laporan)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Laporan", rekap["total"])
col2.metric("Menunggu", rekap["menunggu"])
col3.metric("Diproses", rekap["diproses"])
col4.metric("Selesai", rekap["selesai"])

# Tampilkan pesan sukses setelah rerun
if st.session_state.pesan_sukses:
    st.success(st.session_state.pesan_sukses)
    st.session_state.pesan_sukses = None

# Rekap per fasilitas
if rekap["per_fasilitas"]:
    with st.expander("Lihat Rekap Laporan per Fasilitas"):
        df_fasilitas = pd.DataFrame(
            list(rekap["per_fasilitas"].items()),
            columns=["Fasilitas", "Jumlah Laporan"]
        )
        st.dataframe(df_fasilitas, use_container_width=True)

st.divider()

# ==========================================
# 3. FUNGSI KOMPONEN UI
# ==========================================
def render_form_tambah():
    st.subheader("Formulir Laporan Baru")
    with st.form("form_laporan_baru", clear_on_submit=True):
        col_kiri, col_kanan = st.columns(2)
        with col_kiri:
            pelapor = st.text_input("Nama Pelapor", placeholder="Masukkan nama lengkap")
            fasilitas = st.selectbox("Fasilitas yang Rusak", ["AC", "Proyektor", "Lampu", "Kursi", "Meja", "Toilet"])
            lokasi = st.text_input("Lokasi (Contoh: Lab 6)", placeholder="Gedung / Ruangan")
        with col_kanan:
            deskripsi = st.text_area("Deskripsi Kerusakan", placeholder="Jelaskan detail kerusakannya...")
            is_darurat = st.checkbox("Tandai sebagai Prioritas")
            
        submitted = st.form_submit_button("Kirim Laporan", type="primary", use_container_width=True)
        
        if submitted:
            berhasil, pesan, laporan = tambah_laporan(
                st.session_state.database_laporan, pelapor, fasilitas, lokasi, deskripsi, darurat=is_darurat
            )
            if berhasil:
                st.session_state.pesan_sukses = pesan
                st.rerun()
            else:
                st.error(f"Gagal: {pesan}")

def render_tabel_laporan():
    st.subheader("Daftar Laporan Masuk")
    if st.session_state.database_laporan:
        kata_kunci = st.text_input("Cari Nomor Tiket (Contoh: FC-001)", "")
        
        if kata_kunci:
            hasil_cari = cari_laporan(st.session_state.database_laporan, kata_kunci)
            if hasil_cari:
                st.info(hasil_cari.tampilkan_info())
            else:
                st.warning("Laporan tidak ditemukan.")
        else:
            data_tabel = daftar_ke_tabel(st.session_state.database_laporan)
            df = pd.DataFrame(data_tabel)
            st.dataframe(df, use_container_width=True)
            
            # CSV rapi di Excel Indonesia
            csv = df.to_csv(index=False, sep=';').encode('utf-8-sig')
            st.download_button(
                label="Download Data ke Excel (CSV)",
                data=csv,
                file_name='laporan_fasilitas.csv',
                mime='text/csv',
            )
    else:
        st.info("Belum ada laporan.")

# ==========================================
# 4. LOGIKA TAB BERDASARKAN ROLE
# ==========================================
if role == "Admin (Pengelola)" and st.session_state.is_admin == True:
    tab1, tab2, tab3, tab4 = st.tabs(["Tambah Laporan", "Daftar & Cari", "Update Status", "Hapus Laporan"])
    
    with tab1:
        render_form_tambah()
        
    with tab2:
        render_tabel_laporan()
        
    with tab3:
        st.subheader("Update Status Perbaikan")
        if st.session_state.database_laporan:
            list_nomor = [lap.nomor for lap in st.session_state.database_laporan]
            with st.form("form_update_status"):
                pilih_nomor = st.selectbox("Pilih Nomor Tiket", list_nomor)
                status_baru = st.selectbox("Ubah Status Menjadi", ["Menunggu", "Diproses", "Selesai"])
                btn_update = st.form_submit_button("Update Status", type="primary")
                
                if btn_update:
                    berhasil, pesan = perbarui_status(st.session_state.database_laporan, pilih_nomor, status_baru)
                    if berhasil:
                        st.session_state.pesan_sukses = pesan
                        st.rerun()
                    else:
                        st.error(f"Gagal: {pesan}")
        else:
            st.info("Belum ada laporan untuk di-update.")
            
    with tab4:
        st.subheader("Hapus Laporan dari Sistem")
        st.write("Gunakan tab ini jika ada laporan yang salah masuk.")
        if st.session_state.database_laporan:
            list_nomor = [lap.nomor for lap in st.session_state.database_laporan]
            with st.form("form_hapus"):
                pilih_hapus = st.selectbox("Pilih Nomor Tiket yang akan dihapus", list_nomor)
                konfirmasi = st.checkbox("Saya yakin ingin menghapus laporan ini secara permanen.")
                btn_hapus = st.form_submit_button("Hapus Laporan", type="primary")
                
                if btn_hapus:
                    if konfirmasi:
                        berhasil, pesan = hapus_laporan(st.session_state.database_laporan, pilih_hapus)
                        if berhasil:
                            st.session_state.pesan_sukses = pesan
                            st.rerun()
                        else:
                            st.error(f"Gagal: {pesan}")
                    else:
                        st.warning("Centang kotak konfirmasi dulu sebelum menghapus!")
        else:
            st.info("Belum ada laporan yang bisa dihapus.")

else:
    tab1, tab2 = st.tabs(["Tambah Laporan", "Daftar Laporan"])
    
    with tab1:
        render_form_tambah()
        
    with tab2:
        render_tabel_laporan()