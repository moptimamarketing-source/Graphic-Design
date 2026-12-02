"""Shared content model + markup helpers for all 5 design variations.

Every variation renders the SAME content from data.json. Semantic data-* attributes
(data-day / data-wd / data-kind / data-week / data-note) let validate.py check content
independently of the visual design.
"""
import calendar
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "src/data.json").read_text(encoding="utf-8"))
YEAR = DATA["year"]
LOGO = "../assets/logo.png"
# page geometry in CSS px; build_typeA.py overrides this for the printer template (155 x 212 mm)
PAGE = {"w": 794, "h": 1122, "page_css": "size:A4;margin:0", "extra_css": ""}
e = html.escape


def month(m):
    return next(x for x in DATA["months"] if x["m"] == m)


def model(mo):
    m = mo["m"]
    nd = calendar.monthrange(YEAR, m)[1]
    first = calendar.weekday(YEAR, m, 1)          # 0 = Isnin
    hol = sorted({d for h in mo["holidays"] for d in range(h["from"], h["to"] + 1)})
    weeks = []
    for w in range(1, 5):
        a, b = 7 * (w - 1) + 1, 7 * w
        weeks.append(dict(no=w, a=a, b=b, cuti=sum(a <= d <= b for d in hol)))
    if nd >= 29:
        weeks.append(dict(no=5, a=29, b=nd, cuti=None))
    cells = [None] * first
    for d in range(1, nd + 1):
        wd = (first + d - 1) % 7
        kind = "m5" if d >= 29 else ("cuti" if d in hol else "")
        cells.append(dict(d=d, wd=wd, kind=kind, we=wd >= 5))
    rows = (len(cells) + 6) // 7
    cells += [None] * (rows * 7 - len(cells))
    return dict(nd=nd, first=first, cells=cells, rows=rows, weeks=weeks, hol=hol,
                has_w5=nd >= 29, notes=mo["holidays"])


def rng(w, mo):
    return f'{w["a"]} – {w["b"]} {e(mo["abbr"])}'


def cell_attrs(c):
    return f'data-day="{c["d"]}" data-wd="{c["wd"]}" data-kind="{c["kind"]}"'


def doc(title, fonts, css, body):
    return f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><title>{e(title)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>@page{{{PAGE["page_css"]}}}*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{PAGE["w"]}px;height:{PAGE["h"]}px;overflow:hidden}}body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{position:relative;width:{PAGE["w"]}px;height:{PAGE["h"]}px;overflow:hidden;display:flex;flex-direction:column}}
{css}{PAGE["extra_css"]}</style></head><body>{body}</body></html>"""
