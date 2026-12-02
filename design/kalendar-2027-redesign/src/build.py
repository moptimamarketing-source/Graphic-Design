#!/usr/bin/env python3
"""Build the 12 monthly HTML pages from data.json + style.css.

    python src/build.py            # all months
    python src/build.py 1          # January only
"""
import calendar
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "html"
OUT.mkdir(exist_ok=True)
DATA = json.loads((SRC / "data.json").read_text(encoding="utf-8"))
CSS = (SRC / "style.css").read_text(encoding="utf-8")
YEAR = DATA["year"]
FONTS = ("https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap")

ICON_BOOK = ('<svg viewBox="0 0 64 44" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
             'stroke-linejoin="round"><path d="M32 8C24 3 12 2 4 4v34c8-2 20-1 28 4 8-5 20-6 28-4V4c-8-2-20-1-28 4z"/>'
             '<path d="M32 8v34"/><path d="M10 13c5-1 11 0 16 2M10 21c5-1 11 0 16 2M38 15c5-2 11-3 16-2M38 23c5-2 11-3 16-2"/></svg>')
ICON_PENCIL = ('<svg viewBox="0 0 24 64" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round">'
               '<rect x="5" y="4" width="14" height="42" rx="2"/><path d="M5 46l7 14 7-14"/><path d="M5 12h14"/></svg>')
ICON_STAR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.7-6.2 3.7 1.6-7L2 9.2l7.1-.6z"/></svg>'


def month_model(mo):
    """Pure data model of one month (also used by validate.py)."""
    m = mo["m"]
    ndays = calendar.monthrange(YEAR, m)[1]
    first = calendar.weekday(YEAR, m, 1)          # 0 = Isnin
    hol = sorted({d for h in mo["holidays"] for d in range(h["from"], h["to"] + 1)})
    wk5 = list(range(29, ndays + 1))
    weeks = []
    for w in range(1, 5):
        a, b = 7 * (w - 1) + 1, 7 * w
        weeks.append({"no": w, "from": a, "to": b, "cuti": sum(1 for d in hol if a <= d <= b)})
    if ndays >= 29:
        weeks.append({"no": 5, "from": 29, "to": ndays, "cuti": None})
    return {"ndays": ndays, "first": first, "holidays": hol, "week5": wk5, "weeks": weeks}


def page(mo):
    md = month_model(mo)
    e = html.escape
    cells = ['<div class="c blank"></div>'] * md["first"]
    for d in range(1, md["ndays"] + 1):
        wd = (md["first"] + d - 1) % 7
        cls, tag = "c", ""
        if d in md["week5"]:
            cls += " m5"; tag = '<span class="tag">Tiada kelas</span>'
        elif d in md["holidays"]:
            cls += " cuti"; tag = '<span class="tag">Cuti umum</span>'
        elif wd >= 5:
            cls += " we"
        cells.append(f'<div class="{cls}" data-day="{d}" data-wd="{wd}"><span class="n">{d}</span>{tag}</div>')
    rows = (len(cells) + 6) // 7
    cells += ['<div class="c blank"></div>'] * (rows * 7 - len(cells))

    wd_html = "".join(f'<div class="{"we" if i >= 5 else ""}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))

    wk_html = []
    for w in md["weeks"]:
        rng = f'{w["from"]} – {w["to"]} {e(mo["abbr"])}'
        if w["no"] == 5:
            wk_html.append(f'<div class="wk w5"><span class="no">5</span><b>Minggu 5</b><small>{rng}</small>'
                           f'<span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            badge = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wk_html.append(f'<div class="wk"><span class="no">{w["no"]}</span><b>Minggu {w["no"]}</b><small>{rng}</small>{badge}</div>')
    if len(md["weeks"]) == 4:
        wk_html.append(f'<div class="wk none">{e(DATA["no_week5"])}</div>')

    notes = ""
    if mo["holidays"]:
        items = "".join(f'<div class="it"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in mo["holidays"])
        notes = (f'<div class="notes"><div class="ttl">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>'
                 f'<div class="items">{items}</div></div>')

    # title size by name length, so the heading never reaches the logo card
    tsize = {9: 48, 8: 52, 7: 60}.get(len(mo["name"]), 66)
    stars = "".join(f'<div class="deco star" style="left:{x}px;top:{y}px;width:{s}px;opacity:{o}">{ICON_STAR}</div>'
                    for x, y, s, o in [(578, 196, 12, .9), (728, 222, 9, .75), (586, 228, 7, .6)])
    return f"""<!doctype html>
<html lang="ms"><head><meta charset="utf-8"><title>{e(mo['name'])} {YEAR} – Minda Optima</title>
<link rel="stylesheet" href="{FONTS}">
<style>{CSS}</style></head>
<body><div class="page" style="--accent:{mo['accent']};--tint:{mo['tint']}" data-month="{mo['m']}">
  <div class="band"><div class="dots"></div><div class="stripe"></div></div>
  <div class="deco book">{ICON_BOOK}</div><div class="deco pencil">{ICON_PENCIL}</div>{stars}
  <header>
    <div class="titles">
      <div class="eyebrow"><i></i>{e(DATA['eyebrow'])}</div>
      <h1 style="font-size:{tsize}px">{e(mo['name'])}<span class="yr">{YEAR}</span></h1>
      <div class="tagline">{e(mo['tagline'])}</div>
    </div>
    <div class="logo-card"><img src="../assets/logo.png" alt="Minda Optima"></div>
  </header>
  <section class="cal"><div class="wd">{wd_html}</div><div class="grid" style="grid-template-rows:repeat({rows},1fr)">{''.join(cells)}</div></section>
  <div class="sec">{ICON_BOOK}{e(DATA['section_weeks'])}</div>
  <div class="weeks">{''.join(wk_html)}</div>
  {notes}
  <footer><span><i style="background:var(--yellow)"></i>{e(DATA['legend_holiday'])}</span>
          <span><i style="background:var(--red)"></i>{e(DATA['legend_week5'])}</span></footer>
</div></body></html>"""


def main():
    only = {int(a) for a in sys.argv[1:]}
    for mo in DATA["months"]:
        if only and mo["m"] not in only:
            continue
        f = OUT / f"{mo['m']:02d}-{mo['name'].lower()}.html"
        f.write_text(page(mo), encoding="utf-8")
        print("built", f.name)


if __name__ == "__main__":
    main()
