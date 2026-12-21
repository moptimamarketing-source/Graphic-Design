# LED Billboard 2 — v2 Setapak (720×1080, 2:3, 60fps, 15s, tanpa audio)

Dibina daripada `../led-billboard-2/` (v1 tidak diubah) mengikut handoff "Minda Optima Setapak".

| Scene | Masa | Isi | Perubahan daripada v1 |
|---|---|---|---|
| 01 | 0.0–2.2s | RISAU ANAK BELUM BOLEH BACA? (`slide1-risau/`) | Tiada |
| 02 | 2.2–4.4s | KELAS MEMBACA, zoom paling dekat (`slide2-kelas/`) | Tiada |
| 03 | 4.4–6.5s | TEKNIK MUDAH & SANTAI | Blob pop-up dari **kiri** |
| 04 | 6.5–8.6s | HASIL DALAM 22 HARI + nota kelayakan | Blob pop-up dari **kanan** + penekanan (denyut 105%) |
| 05 | 8.0–9.8s | SEJAK 1995, tolak masuk tengah | Tiada |
| 06 | 9.8–15.0s | Peta asal 16 lokasi (`slide3-peta/`) → **Slide 4** | 0–1.2s peta + 16 pin & nama → 1.25–1.9s kamera zoom lancar ke Setapak (skala 1.8, anjakan sama seperti `map_focus` Slide 4, jadi latar bersambung tanpa potong) → pin merah 3D jatuh + lantun, ripple, label Jalan Genting Klang → **SETAPAK** 3D pop-up 80→106→100% → blob navy + **PENDAFTARAN / 2027 DIBUKA** bounce (berperingkat) → tahan ≈1.15s. Lapisan Slide 4 dari Drive (Layers_720x1080), CTA dinaikkan 30px supaya tidak bertindih jalur telefon + QR |

Tipografi USP (Scene 02–05) dibina semula ikut storyboard final: blob navy organik lebih besar (≈585×270 px), tulisan putih Poppins ExtraBold rapat (TEKNIK 63/81/79 px, 22 HARI 104 px + nota 30/27 px, 1995 120 px). Skrip: blob dijana dengan bentuk bucu bulat + tepi beralun.

Telefon + QR: lapisan skrin tetap `kenalan/kenalan-overlay.png`, 0–15s.
Eksport: `video-15s/minda-optima-led2-v2-setapak-15s-720x1080.mp4` — H.264 High, CRF 10 (~9.6 Mbps), BT.709, tanpa audio.

Perlu disahkan sebelum tayangan: status pendaftaran 2027 cawangan Setapak.

Masa video penuh: Slide 1 0–2.2s, Slide 2 2.2–9.8s (klip 7.8s), Peta → Slide 4 9.8–15.0s (klip 5.3s; peta 0–1.55s, zoom 1.6–2.25s); pudar silang 0.2s (offset 2.1 & 9.7).

Logo Minda Optima (Drive: MindaOptima logo latest.png) di kanan atas, lebar logo 140 px (147×99 termasuk stroke, x565 y6), stroke putih nipis 1.6 px ikut bentuk logo, tiada bayang, tiada plat; sebahagian lapisan tetap `kenalan/kenalan-overlay-logo.png` bersama telefon + QR, 0–15s. Untuk memberi ruang: tajuk Slide 1 dikecilkan 89% (paksi bawah-tengah), blob USP Slide 2 diturunkan 45–75px (kamera B/C/D direndahkan), tajuk peta Slide 3 diturunkan 45px. Nota "Peta ilustrasi kawasan" dibuang. Label Shah Alam kini navy seperti label lain.
Sorotan kuning label Setapak dibuang atas arahan.
