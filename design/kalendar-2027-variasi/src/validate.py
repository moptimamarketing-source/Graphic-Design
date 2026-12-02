#!/usr/bin/env python3
"""Check every variation page against the source content. Usage: validate.py [--all]"""
import datetime as dt, hashlib, re, sys
from html.parser import HTMLParser
from pathlib import Path
from pypdf import PdfReader
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, DATA, month, model

# highlights read visually from the source PDF (Kalendar_2027_Meriah_Cetak_Selang-Seli.pdf)
SRC = {1: ([], [29, 30, 31], {}), 2: ([6, 7], [], {1: 2}), 3: ([9, 10, 11, 13, 14], [29, 30, 31], {2: 5}),
       4: ([], [29, 30], {}), 5: ([1, 15, 16, 17], [29, 30, 31], {1: 1, 3: 3}), 6: ([7], [29, 30], {1: 1}),
       7: ([], [29, 30, 31], {}), 8: ([], [29, 30, 31], {}), 9: ([16], [29, 30], {3: 1}),
       10: ([28], [29, 30, 31], {4: 1}), 11: ([], [29, 30], {}), 12: ([], [29, 30, 31], {})}

class P(HTMLParser):
    def __init__(s): super().__init__(); s.cells=[]; s.weeks={}; s.notes=[]; s.cur=None; s.depth=0; s.cd=None; s.text=""
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "div": s.depth += 1
        if "data-day" in a: s.cells.append((int(a["data-day"]), int(a["data-wd"]), a["data-kind"]))
        if "data-week" in a: s.cur = a["data-week"]; s.weeks[s.cur] = ""; s.cd = s.depth
        if "data-note" in a: s.notes.append(a["data-note"])
    def handle_endtag(s, t):
        if t == "div":
            if s.cur and s.depth == s.cd: s.cur = None
            s.depth -= 1
    def handle_data(s, d):
        s.text += d + " "
        if s.cur: s.weeks[s.cur] += d + " "

logo_ok = hashlib.sha256((ROOT/"assets/logo.png").read_bytes()).hexdigest() == hashlib.sha256((ROOT.parent/"kalendar-2027-meriah/logo.png").read_bytes()).hexdigest()
rows, issues = [], []
for f in sorted((ROOT/"html").glob("v*.html")):
    m = int(re.search(r"_(\d\d)-", f.name).group(1)); mo = month(m); md = model(mo); y, r, badges = SRC[m]
    p = P(); p.feed(f.read_text(encoding="utf-8")); prob = []
    if [c[0] for c in p.cells] != list(range(1, md["nd"] + 1)): prob.append("date list")
    if any(dt.date(2027, m, d).weekday() != wd for d, wd, _ in p.cells): prob.append("weekday position")
    if [d for d, _, k in p.cells if k == "cuti"] != y: prob.append("yellow dates")
    if [d for d, _, k in p.cells if k == "m5"] != r: prob.append("red dates")
    for w in md["weeks"]:
        t = p.weeks.get(str(w["no"]), "")
        if f'{w["a"]} – {w["b"]} {mo["abbr"]}' not in t or f'Minggu {w["no"]}' not in t: prob.append(f"week {w['no']}")
        if w["no"] < 5 and badges.get(w["no"], 0) != (int(re.search(r"(\d+) hari cuti", t).group(1)) if "hari cuti" in t else 0): prob.append(f"badge {w['no']}")
    if md["has_w5"] and DATA["week5_note"] not in p.weeks.get("5", ""): prob.append("week5 note")
    if not md["has_w5"] and "none" not in p.weeks: prob.append("no-week5 box")
    if p.notes != [f'{h["label"]}|{h["desc"]}' for h in mo["holidays"]]: prob.append("holiday notes")
    for s in [mo["name"], mo["tagline"], DATA["eyebrow"], DATA["section_weeks"], DATA["legend_holiday"], DATA["legend_week5"], "2027"] + DATA["weekdays"]:
        if s not in p.text: prob.append(f"missing '{s}'")
    pdf = ROOT/"pdf"/(f.stem + ".pdf"); rd = PdfReader(str(pdf)); pg = rd.pages[0]
    if len(rd.pages) != 1: prob.append(f"{len(rd.pages)} PDF pages")
    if abs(float(pg.mediabox.width) - 595) > 2 or abs(float(pg.mediabox.height) - 842) > 2: prob.append("not A4 portrait")
    txt = re.sub(r"\s+", " ", pg.extract_text() or "")
    if mo["name"].lower() not in txt.lower().replace(" ", "") and mo["name"].lower() not in txt.lower(): prob.append("month name not in PDF text")
    rows.append((f.stem, "OK" if not prob else "; ".join(prob))); issues += prob
rep = ["# Validation — variation pages", "", f"Logo byte-identical to the original extracted logo: **{'yes' if logo_ok else 'NO'}** (every variation uses `assets/logo.png` with width only, height auto).", "",
       "| Page | Result |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows] + ["", "**All checks passed.**" if not issues and logo_ok else "**Issues found — see table.**"]
(ROOT/"VALIDATION_REPORT.md").write_text("\n".join(rep) + "\n", encoding="utf-8"); print("\n".join(rep))
