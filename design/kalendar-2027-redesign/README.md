# Minda Optima – Kalendar 2027 (redesign, monthly pages)

12 monthly pages, January → December, A4 portrait.

| Output | |
|---|---|
| `Minda_Optima_Kalendar_2027_Redesign.pdf` | 12-page print PDF (vector, live text) |
| `png/01-januari.png` … `png/12-disember.png` | previews (1588 x 2244 px) |
| `VALIDATION_REPORT.md` | automated checks + items for manual review |

## Edit & rebuild
- Text, holidays, taglines, accent colours: `src/data.json`
- Layout / typography / colours: `src/style.css`
- Page structure: `src/build.py`

```bash
python3 src/build.py          # -> html/
node src/render.js            # -> png/ + pdf/ (needs Playwright + Chromium)
python3 src/merge.py          # -> Minda_Optima_Kalendar_2027_Redesign.pdf
python3 src/validate.py       # -> VALIDATION_REPORT.md
```

`assets/logo.png` is the original logo, unmodified. `backup/` holds an untouched copy of the source PDF.
