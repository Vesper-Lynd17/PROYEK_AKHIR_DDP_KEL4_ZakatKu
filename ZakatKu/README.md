# Kalkulator Zakat dan Pencatat Infaq

Menghitung zakat penghasilan dan zakat mal, serta mencatat dan merekap infaq masjid.

- Link aplikasi: (isi setelah deploy)

## Cara menjalankan
    pip install -r requirements.txt
    python konsol.py          # versi terminal
    streamlit run app.py      # versi web

## Struktur
- `logika.py` : class dan fungsi (tanpa input/print)
- `konsol.py` : antarmuka terminal
- `app.py`    : antarmuka Streamlit

## Sumber
Nisab zakat penghasilan Rp7.640.144 per bulan: SK Ketua BAZNAS No. 15 Tahun 2026 (dapat berubah tiap tahun).

## Penggunaan AI
Kami menggunakan AI pada bagian `app.py` dan hampir 85% kami menggunakan AI pada 

## Pembagian tugas
| Anggota | Bagian yang ditulis |
|---|---|
| Orang 1 | Class ZakatPenghasilan dan ZakatMal |
| Orang 2 | tambah_infaq |
| Orang 3 | total_infaq dan baca_angka |
| Orang 4 | Kasus uji, README, menu_infaq dan lihat_infaq |
