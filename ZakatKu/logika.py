"""Logika zakat dan infaq. Tanpa input() dan print(), jadi bisa dipakai konsol.py dan app.py."""

NISAB = 7_640_144   # nisab zakat penghasilan per bulan (SK BAZNAS No. 15 Tahun 2026)
KADAR = 0.025       # 2,5%


def rp(angka):
    """Format angka: 225000 -> 'Rp225.000'."""
    return "Rp{:,.0f}".format(angka).replace(",", ".")


class ZakatPenghasilan:
    """Zakat penghasilan satu orang."""

    def __init__(self, nama, penghasilan):
        self.nama = nama
        self.penghasilan = penghasilan
        self.nisab = NISAB

    def sudah_nisab(self):
        return self.penghasilan >= self.nisab

    def hitung(self):
        """Jumlah zakat, 0 jika belum nisab."""
        if self.sudah_nisab():
            return self.penghasilan * KADAR
        return 0


class ZakatMal(ZakatPenghasilan):
    """Turunan (inheritance): hanya nisab yang berbeda, yaitu 85 gram emas."""

    def __init__(self, nama, harta, harga_emas):
        super().__init__(nama, harta)
        self.nisab = 85 * harga_emas


def tambah_infaq(daftar, nama, jumlah):
    """Tambah infaq ke list. True jika berhasil."""
    if nama.strip() == "" or jumlah <= 0:
        return False
    daftar.append({"nama": nama.strip(), "jumlah": jumlah})
    return True


def total_infaq(daftar):
    total = 0
    for item in daftar:
        total += item["jumlah"]
    return total
