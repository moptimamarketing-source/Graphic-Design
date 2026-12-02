#!/usr/bin/env python3
"""Validate the redesign against the source calendar content.

Checks, per month:
  * month present, in Jan->Dec order, page is A4 portrait
  * every date 1..N present once, on the correct weekday column (independent datetime check)
  * highlighted dates (yellow = cuti umum, red = minggu ke-5) equal the source highlights
  * week tracking boxes: ranges + "N hari cuti" badges equal the source
  * holiday notes text equals the source
  * logo file is byte-identical to the extracted original and rendered with its native aspect ratio
Writes VALIDATION_REPORT.md.
"""
import datetime as dt
import hashlib
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "src/data.json").read_text(encoding="utf-8"))
PDF = ROOT / "Minda_Optima_Kalendar_2027_Redesign.pdf"
LOGO_SRC = ROOT.parent / "kalendar-2027-meriah/logo.png"

# Highlights as read visually from the source PDF (Kalendar_2027_Meriah_Cetak_Selang-Seli.pdf)
SOURCE = {
    1: dict(page=3,  yellow=[],                 red=[29, 30, 31], badges={}),
    2: dict(page=5,  yellow=[6, 7],             red=[],           badges={1: 2}),
    3: dict(page=7,  yellow=[9, 10, 11, 13, 14], red=[29, 30, 31], badges={2: 5}),
    4: dict(page=9,  yellow=[],                 red=[29, 30],     badges={}),
    5: dict(page=11, yellow=[1, 15, 16, 17],    red=[29, 30, 31], badges={1: 1, 3: 3}),
    6: dict(page=13, yellow=[7],                red=[29, 30],     badges={1: 1}),
    7: dict(page=14, yellow=[],                 red=[29, 30, 31], badges={}),
    8: dict(page=12, yellow=[],                 red=[29, 30, 31], badges={}),
    9: dict(page=10, yellow=[16],               red=[29, 30],     badges={3: 1}),
    10: dict(page=8, yellow=[28],               red=[29, 30, 31], badges={4: 1}),
    11: dict(page=6, yellow=[],                 red=[29, 30],     badges={}),
    12: dict(page=4, yellow=[],                 red=[29, 30, 31], badges={}),
}
NOTES = {
    2: [("6–7 Feb (Sab–Ahd)", "Tahun Baharu Cina")],
    3: [("9–11 Mac (Sel–Kha)", "Hari Raya Aidilfitri"), ("13–14 Mac (Sab–Ahd)", "Hari Raya Aidilfitri")],
    5: [("1 Mei (Sab)", "Hari Pekerja"), ("15–17 Mei (Sab–Isn)", "Hari Raya Haji")],
    6: [("7 Jun (Isn)", "Hari Keputeraan YDP Agong")],
    9: [("16 Sep (Kha)", "Hari Malaysia")],
    10: [("28 Okt (Kha)", "Hari Deepavali")],
}


class Cells(HTMLParser):
    def __init__(self):
        super().__init__(); self.cells = []; self.weeks = []; self.items = []; self._wk = None; self._it = None; self.h1 = ""; self._h1 = False
        self.depth = 0; self._wk_d = self._it_d = None
    def handle_starttag(self, tag, a):
        a = dict(a); cls = a.get("class", "")
        if tag == "div": self.depth += 1
        if "data-day" in a:
            self.cells.append((int(a["data-day"]), int(a["data-wd"]), cls))
        if tag == "div" and cls.startswith("wk"):
            self._wk = {"cls": cls, "text": ""}; self.weeks.append(self._wk); self._wk_d = self.depth
        if tag == "div" and cls == "it":
            self._it = []; self.items.append(self._it); self._it_d = self.depth
        if tag == "h1": self._h1 = True
    def handle_endtag(self, tag):
        if tag == "h1": self._h1 = False
        if tag == "div":
            if self._wk is not None and self.depth == self._wk_d: self._wk = None
            if self._it is not None and self.depth == self._it_d: self._it = None
            self.depth -= 1
    def handle_data(self, d):
        if self._h1: self.h1 += d
        if self._wk is not None: self._wk["text"] += d + " "
        if self._it is not None and d.strip(): self._it.append(d.strip())


issues, rows = [], []
reader = PdfReader(str(PDF))
if len(reader.pages) != 12:
    issues.append(f"PDF has {len(reader.pages)} pages, expected 12")

for i, mo in enumerate(DATA["months"]):
    m = mo["m"]; src = SOURCE[m]; prob = []
    html = (ROOT / "html" / f"{m:02d}-{mo['name'].lower()}.html").read_text(encoding="utf-8")
    p = Cells(); p.feed(html)
    # month order / name
    if i + 1 != m: prob.append("order")
    if mo["name"] not in p.h1 or "2027" not in p.h1: prob.append(f"heading '{p.h1}'")
    # dates & weekday alignment
    n = (dt.date(2027, m % 12 + 1, 1) - dt.timedelta(days=1)).day if m < 12 else 31
    days = [c[0] for c in p.cells]
    if days != list(range(1, n + 1)): prob.append("date sequence")
    for d, wd, _ in p.cells:
        if dt.date(2027, m, d).weekday() != wd: prob.append(f"{d} wrong weekday")
    # highlights
    yellow = [d for d, _, c in p.cells if "cuti" in c]
    red = [d for d, _, c in p.cells if "m5" in c]
    if yellow != src["yellow"]: prob.append(f"yellow {yellow} != source {src['yellow']}")
    if red != src["red"]: prob.append(f"red {red} != source {src['red']}")
    # weeks
    wk = [w for w in p.weeks if "none" not in w["cls"]]
    exp_ranges = [(1, 7), (8, 14), (15, 21), (22, 28)] + ([(29, n)] if n >= 29 else [])
    for (a, b), w in zip(exp_ranges, wk):
        if f"{a} – {b} {mo['abbr']}" not in w["text"]: prob.append(f"week range {a}-{b}")
    if len(wk) != len(exp_ranges): prob.append("week box count")
    for k, w in enumerate(wk[:4], 1):
        mt = re.search(r"(\d+) hari cuti", w["text"])
        got = int(mt.group(1)) if mt else 0
        if got != src["badges"].get(k, 0): prob.append(f"week {k} badge {got} != {src['badges'].get(k, 0)}")
    if n >= 29 and "Rehat · tiada kelas" not in wk[-1]["text"]: prob.append("week 5 note")
    if n < 29 and not any("none" in w["cls"] for w in p.weeks): prob.append("missing 'tiada minggu ke-5' box")
    # notes
    got_notes = [tuple(x) for x in p.items]
    if got_notes != NOTES.get(m, []): prob.append(f"notes {got_notes}")
    # PDF page: text layer + size
    pg = reader.pages[i]
    txt = pg.extract_text() or ""
    if mo["name"] not in txt: prob.append("month name not in PDF text")
    w, h = float(pg.mediabox.width), float(pg.mediabox.height)
    if not (abs(w - 595.3) < 2 and abs(h - 841.9) < 2): prob.append(f"page size {w:.1f}x{h:.1f}")
    rows.append((mo["name"], src["page"], n, len(yellow), len(red), "OK" if not prob else "; ".join(prob)))
    issues += [f"{mo['name']}: {x}" for x in prob]

# logo integrity
h1 = hashlib.sha256((ROOT / "assets/logo.png").read_bytes()).hexdigest()
h2 = hashlib.sha256(LOGO_SRC.read_bytes()).hexdigest()
logo_ok = h1 == h2
css = (ROOT / "src/style.css").read_text()
aspect_ok = ".logo-card img { width: 140px; height: auto;" in css
if not logo_ok: issues.append("logo file differs from extracted original")
if not aspect_ok: issues.append("logo CSS may distort aspect ratio")

_f = subprocess.run(["pdffonts", str(PDF)], capture_output=True, text=True).stdout.splitlines()[2:]
_names = sorted({l.split()[0].split("+")[-1] for l in _f})
fonts = f"{len(_f)} embedded font subsets ({', '.join(_names)}), all embedded: {all(' yes ' in l for l in _f)}"

rep = ["# Validation report — Minda Optima Kalendar 2027 (redesign)", "",
       f"Output: `{PDF.name}` · {len(reader.pages)} pages · A4 portrait (595 x 842 pt), same as source.", "",
       "| Month | Source page | Days | Cuti umum (yellow) | Minggu ke-5 (red) | Result |", "|---|---|---|---|---|---|"]
rep += [f"| {a} | {b} | {c} | {d} | {e} | {f} |" for a, b, c, d, e, f in rows]
rep += ["", f"Logo: byte-identical to extracted original: **{'yes' if logo_ok else 'NO'}**; rendered with width only, height auto (no distortion): **{'yes' if aspect_ok else 'NO'}**.",
        "", "Fonts: " + fonts + ". Text is live (selectable/searchable), not flattened to an image.", "",
        "## Automated checks", "", "**All checks passed.**" if not issues else "\n".join(f"- {x}" for x in issues)]
rep += ["", "## For manual review", "",
 "1. **Logo source.** The supplied PDF is fully flattened (every page is one raster image), so a crop from it would be a lower-resolution copy. The logo used is the lossless embedded image from the original `Kalendar_2027_PRINT_1_1.pdf` (1473x937 px, transparent): same artwork, unmodified, sharper for print.",
 "2. **New in-cell labels.** Highlighted cells now carry a small label taken from the legend: yellow = \"Cuti umum\", red = \"Tiada kelas\". Meaning unchanged; remove in `src/build.py` if not wanted.",
 "3. **31 Ogos (Hari Merdeka)** is not marked as a public holiday in the source (it falls in week 5, no class). Kept as in the source, not corrected.",
 "4. **Mei:** Hari Raya Haji is a single note \"15–17 Mei (Sab–Isn)\", exactly as in the source.",
 "5. **Print setup:** no bleed and no crop marks (the source had none either). Colours are RGB. Fonts are embedded by Chromium as Type 3 subsets; text stays vector and searchable, but if the printer asks for bleed, CMYK or outlined fonts, that needs a pre-press step.",
 "6. **Tagline / labels:** all text copied verbatim from the source; nothing was unclear or illegible."]
(ROOT / "VALIDATION_REPORT.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
print("\n".join(rep))
