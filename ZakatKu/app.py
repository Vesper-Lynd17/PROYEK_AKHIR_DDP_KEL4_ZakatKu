"""Tampilan Streamlit. Jalankan: streamlit run app.py"""
import streamlit as st

from logika import ZakatPenghasilan, ZakatMal, tambah_infaq, total_infaq, rp

if "infaq" not in st.session_state:
    st.session_state.infaq = []
infaq = st.session_state.infaq

st.title("Kalkulator Zakat dan Pencatat Infaq")
menu = st.selectbox("Menu", ["Hitung zakat", "Catat infaq", "Rekap infaq"])

if menu == "Hitung zakat":
    jenis = st.selectbox("Jenis zakat", ["Penghasilan (per bulan)", "Mal (harta)"])
    mal = jenis.startswith("Mal")
    jumlah = st.number_input("Jumlah (Rp)", min_value=0.0, step=100000.0)
    if mal:
        emas = st.number_input("Harga emas per gram (Rp)", min_value=0.0, step=10000.0)
    if st.button("Hitung"):
        if mal and emas <= 0:
            st.error("Harga emas harus lebih dari 0.")
        else:
            z = ZakatMal("Pengguna", jumlah, emas) if mal else ZakatPenghasilan("Pengguna", jumlah)
            st.write("Nisab:", rp(z.nisab))
            if z.sudah_nisab():
                st.success("Zakat yang harus dibayar: " + rp(z.hitung()))
            else:
                st.info("Belum mencapai nisab, belum wajib zakat.")

elif menu == "Catat infaq":
    nama = st.text_input("Nama donatur")
    nominal = st.number_input("Jumlah infaq (Rp)", min_value=0.0, step=10000.0)
    if st.button("Simpan"):
        if tambah_infaq(infaq, nama, nominal):
            st.success("Infaq tercatat.")
        else:
            st.error("Gagal: nama wajib diisi dan jumlah harus lebih dari 0.")

else:
    if len(infaq) == 0:
        st.info("Belum ada infaq.")
    else:
        st.table(infaq)
        st.metric("Total infaq", rp(total_infaq(infaq)))
