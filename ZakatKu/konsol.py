"""Versi terminal: uji logika dulu di sini sebelum dibungkus Streamlit."""
from logika import ZakatPenghasilan, tambah_infaq, total_infaq, rp


def baca_angka(pesan):
    """Ulangi sampai pengguna mengetik angka."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka. Coba lagi.")


def menu_zakat():
    gaji = baca_angka("Penghasilan per bulan (Rp): ")
    if gaji < 0:
        print("Penghasilan tidak boleh negatif.")
        return
    z = ZakatPenghasilan("Pengguna", gaji)
    if z.sudah_nisab():
        print("Zakat yang harus dibayar:", rp(z.hitung()))
    else:
        print("Belum mencapai nisab, belum wajib zakat.")


def menu_infaq(daftar):
    nama = input("Nama donatur: ")
    jumlah = baca_angka("Jumlah infaq (Rp): ")
    if tambah_infaq(daftar, nama, jumlah):
        print("Infaq tercatat.")
    else:
        print("Gagal: nama wajib diisi dan jumlah harus lebih dari 0.")


def lihat_infaq(daftar):
    if len(daftar) == 0:
        print("Belum ada infaq.")
        return
    for nomor, item in enumerate(daftar, 1):
        print("{}. {} - {}".format(nomor, item["nama"], rp(item["jumlah"])))
    print("Total infaq:", rp(total_infaq(daftar)))


def main():
    daftar_infaq = []
    while True:
        print("\n=== KALKULATOR ZAKAT ===")
        print("1. Hitung zakat penghasilan\n2. Catat infaq\n3. Lihat rekap infaq\n0. Keluar")
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            menu_zakat()
        elif pilihan == "2":
            menu_infaq(daftar_infaq)
        elif pilihan == "3":
            lihat_infaq(daftar_infaq)
        elif pilihan == "0":
            print("Terima kasih.")
            break
        else:
            print("Menu tidak dikenal.")


if __name__ == "__main__":
    main()
