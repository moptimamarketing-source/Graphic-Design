# LED Billboard 2 — Minda Optima (720×1080, 60fps)

| Slide | Folder | Status |
|---|---|---|
| 1 | `slide1-risau/` | 2.2s dalam video 15s. Sama seperti Slide 1 LED Billboard 1 (versi akhir: tajuk dalam 0.3s, Amanda 0.68 + pemadam dinaikkan 90px, ruang telefon + QR) |
| 2 | `slide2-kelas/` | Kelas membaca, 8.6s (klip 8.8s; tulisan kekal ≈2.1–2.3s setiap satu, bertukar tanpa tindih): satu USP pada satu masa. KELAS MEMBACA (zoom paling dekat) → zoom keluar → TEKNIK (zoom masuk ke cikgu/kiri) → zoom keluar → 22 HARI (zoom masuk ke Amanda/kanan) → zoom keluar → SEJAK 1995 (tolak masuk tengah, kekal). Latar kabur, kelipan mata |
| 3 | `slide3-peta/` | Peta 16 cawangan, 4.2s (klip 4.3s, pin bermula 0.3s): zoom peta 100→105%, tajuk scale-up, 16 pin jatuh berturut (0.12s), nama + garisan selepas setiap pin, tahan ≥2s. Seluruh peta + pin + nama dinaikkan 55px secara seragam (latar dipanjangkan 70px di bawah); nota peta di bawah tajuk (y 178) |

Nombor telefon + QR (dari Drive) ditindih sebagai SATU lapisan tetap `kenalan/kenalan-overlay.png` (720×1080) pada setiap slide, 0s hingga tamat: bar telefon 540×87 di x24 y855, kad QR 117×117 di x578 y840 (123px dari tepi bawah supaya jelas dilihat) (modul 3px, zon senyap 3 modul, decode: wa.me/60125426056). Zon y 840–957 mesti dikosongkan dalam setiap slide.

## Video penuh 15s
`video-15s/minda-optima-led2-15s-720x1080.mp4`: Slide 1 (0–2.2s, klip dipotong 2.3s) → Slide 2 (2.2–10.8s) → Slide 3 (10.8–15s), pudar silang 0.2s (xfade offset 2.1 & 10.7), lapisan telefon + QR ditindih sekali di atas cantuman (statik 0–15s). Slide 4 belum ada.

## Eksport HD
Setiap slide dirender tanpa kehilangan (CRF 0), kemudian dicantum dan dikod SEKALI: H.264 High@4.2, CRF 10, ~10 Mbps, keyframe setiap 1s, BT.709, 720×1080, 60fps, 15.000s. Blob Slide 2 disediakan pada saiz paparan sebenar (Lanczos + tajam ringan), bukan diregang pelayar.
