# Validation report — Minda Optima Kalendar 2027 (redesign)

Output: `Minda_Optima_Kalendar_2027_Redesign.pdf` · 12 pages · A4 portrait (595 x 842 pt), same as source.

| Month | Source page | Days | Cuti umum (yellow) | Minggu ke-5 (red) | Result |
|---|---|---|---|---|---|
| JANUARI | 3 | 31 | 0 | 3 | OK |
| FEBRUARI | 5 | 28 | 2 | 0 | OK |
| MAC | 7 | 31 | 5 | 3 | OK |
| APRIL | 9 | 30 | 0 | 2 | OK |
| MEI | 11 | 31 | 4 | 3 | OK |
| JUN | 13 | 30 | 1 | 2 | OK |
| JULAI | 14 | 31 | 0 | 3 | OK |
| OGOS | 12 | 31 | 0 | 3 | OK |
| SEPTEMBER | 10 | 30 | 1 | 2 | OK |
| OKTOBER | 8 | 31 | 1 | 3 | OK |
| NOVEMBER | 6 | 30 | 0 | 2 | OK |
| DISEMBER | 4 | 31 | 0 | 3 | OK |

Logo: byte-identical to extracted original: **yes**; rendered with width only, height auto (no distortion): **yes**.

Fonts: 162 embedded font subsets (PlusJakartaSans-Regular), all embedded: True. Text is live (selectable/searchable), not flattened to an image.

## Automated checks

**All checks passed.**

## For manual review

1. **Logo source.** The supplied PDF is fully flattened (every page is one raster image), so a crop from it would be a lower-resolution copy. The logo used is the lossless embedded image from the original `Kalendar_2027_PRINT_1_1.pdf` (1473x937 px, transparent): same artwork, unmodified, sharper for print.
2. **New in-cell labels.** Highlighted cells now carry a small label taken from the legend: yellow = "Cuti umum", red = "Tiada kelas". Meaning unchanged; remove in `src/build.py` if not wanted.
3. **31 Ogos (Hari Merdeka)** is not marked as a public holiday in the source (it falls in week 5, no class). Kept as in the source, not corrected.
4. **Mei:** Hari Raya Haji is a single note "15–17 Mei (Sab–Isn)", exactly as in the source.
5. **Print setup:** no bleed and no crop marks (the source had none either). Colours are RGB. Fonts are embedded by Chromium as Type 3 subsets; text stays vector and searchable, but if the printer asks for bleed, CMYK or outlined fonts, that needs a pre-press step.
6. **Tagline / labels:** all text copied verbatim from the source; nothing was unclear or illegible.
