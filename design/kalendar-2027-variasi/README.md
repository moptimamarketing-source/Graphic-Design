# Minda Optima – Kalendar 2027: variasi reka bentuk

## Pilihan akhir: Variasi 1 + elemen pendidikan & tadika (`v6_modern_edukasi`)
- `final/Minda_Optima_Kalendar_2027_Redesign.pdf`: 12 halaman, Januari → Disember, A4 menegak, teks vektor
- `final/png/`: 12 pratonton PNG (1588 x 2244)
- `VALIDATION_REPORT.md`: semakan tarikh, hari, sorotan, kotak minggu, nota cuti, logo

## Kalendar lengkap (cover + ucapan + 12 bulan + catatan penting), 15 halaman
- `final/Minda_Optima_Kalendar_2027_Lengkap.pdf`: susunan biasa (cover, ucapan, Jan → Dis, catatan)
- `final/Minda_Optima_Kalendar_2027_Cetak_Selang-Seli.pdf`: susunan cetak (cover, ucapan, Jan, Dis, Feb, Nov, Mac, Okt, Apr, Sep, Mei, Ogos, Jun, Jul, catatan)
- Cover, ucapan dan catatan: imej asal tanpa ubahan (`final/extra/`). Jana semula: `python3 src/assemble.py`

## Peringkat pemilihan
- `Perbandingan_5_Variasi_Januari.png`: 5 konsep Januari sebelah-menyebelah
- `png/v1..v5-*_01-januari.png`, `pdf/v1..v5-*_01-januari.pdf`

## Edit & jana semula
- Teks / cuti / warna aksen bulan: `src/data.json`
- Reka bentuk pilihan: `src/v6_modern_edukasi.py` (asas `src/v1_modern_premium.py`)

```bash
python3 src/build.py --var 6 --all   # -> html/
node src/render.js v6                # -> png/ + pdf/
python3 src/merge.py v6              # -> final/Minda_Optima_Kalendar_2027_Redesign.pdf
python3 src/validate.py              # -> VALIDATION_REPORT.md
cp png/v6-*.png final/png/
```
`assets/logo.png` = logo asal tanpa ubahan. `backup/` = salinan PDF sumber.
