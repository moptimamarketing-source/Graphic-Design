"""VARIATION 3 — ELEGANT FLORAL: serif typography, hand-composed vector botanicals, soft palette."""
import math
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc

FONTS = "family=DM+Serif+Display:ital@0;1&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Jost:wght@400;500;600"
CSS = """
:root{--navy:#1F3A5F;--ink:#2A3245;--mute:#7A7468;--line:#E3D7C3;--cream:#FBF6EE;--mus:#DDA93E;--mus-s:#F7EBCB;--coral:#D2604B;--coral-s:#F6DDD6;--sage:#8FA98A;--blue:#6E8FB8;--blush:#E9B9A9}
body{font-variant-numeric:lining-nums;font-family:'Jost',sans-serif;color:var(--ink);background:var(--cream)}
.page{padding:64px 64px 44px}
svg.flora{position:absolute;pointer-events:none;z-index:0}
.page>*:not(svg){position:relative;z-index:1}
.top{position:relative;display:flex;justify-content:space-between;align-items:flex-start}
.eyebrow{font-size:11px;font-weight:600;letter-spacing:4px;color:var(--sage);display:flex;align-items:center;gap:10px}
.eyebrow:before,.eyebrow:after{content:'';width:26px;height:1px;background:var(--sage)}
h1{margin-top:20px;font-family:'DM Serif Display';font-weight:400;font-size:SIZEpx;line-height:.95;color:var(--navy);letter-spacing:1px}
h1 span{font-variant-numeric:lining-nums;font-style:italic;color:var(--mus);margin-left:14px;font-size:.86em}
.tag{margin-top:12px;font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:23px;color:var(--mute)}
.logo{width:136px;height:auto;display:block;margin-top:-6px}
.cal{position:relative;flex:1;margin-top:30px;display:flex;flex-direction:column;background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:6px;padding:16px 18px 18px}
.cal:before{content:'';position:absolute;inset:6px;border:1px solid var(--line);border-radius:3px;pointer-events:none}
.wd,.grid{display:grid;grid-template-columns:repeat(7,1fr)}
.wd div{text-align:center;font-size:12px;font-weight:600;letter-spacing:2.5px;color:var(--navy);padding:8px 0 10px;border-bottom:1px solid var(--navy)}
.wd div.we{color:var(--coral)}
.grid{flex:1}
.c{position:relative;border-bottom:1px solid var(--line);text-align:center;padding-top:12px}
.c .n{font-family:'Cormorant Garamond';font-weight:600;font-size:30px;line-height:1;color:var(--ink);display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%}
.c.we .n{color:var(--coral)}
.c.cuti .n{background:var(--mus-s);box-shadow:inset 0 0 0 1.5px var(--mus);color:var(--navy)}
.c.m5 .n{background:var(--coral);color:#fff}
.c .lab{display:block;margin-top:4px;font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:13px}
.c.cuti .lab{color:#9B7220}.c.m5 .lab{color:var(--coral)}
.sec{margin-top:24px;text-align:center;font-family:'DM Serif Display';font-size:20px;color:var(--navy)}
.sec:before,.sec:after{content:'❦';font-size:13px;color:var(--sage);margin:0 12px;vertical-align:3px}
.weeks{margin-top:12px;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.wk{position:relative;text-align:center;background:#fff;border:1px solid var(--line);border-radius:60px 60px 10px 10px;padding:16px 8px 12px;min-height:104px}
.wk .r{font-family:'DM Serif Display';font-style:italic;font-size:24px;color:var(--blue);line-height:1}
.wk b{display:block;margin-top:4px;font-size:12.5px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;color:var(--navy)}
.wk small{display:block;margin-top:3px;font-family:'Cormorant Garamond';font-weight:600;font-size:16px;color:var(--mute)}
.wk .badge{display:inline-block;margin-top:5px;font-size:10px;font-weight:600;color:#8A6417;background:var(--mus-s);border-radius:99px;padding:2px 9px}
.wk.w5{background:var(--coral);border-color:var(--coral)}.wk.w5 .r,.wk.w5 b,.wk.w5 small{color:#fff}
.wk.w5 .badge{background:rgba(255,255,255,.22);color:#fff}
.wk.none{display:flex;align-items:center;justify-content:center;font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:16px;color:var(--mute);border-style:dashed;background:transparent}
.notes{margin-top:14px;display:grid;grid-template-columns:150px 1fr 1fr;gap:14px;align-items:start;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 4px}
.notes .t{font-size:11px;font-weight:600;letter-spacing:2.5px;color:var(--navy)}
.notes .t span{display:block;font-family:'Cormorant Garamond';font-style:italic;letter-spacing:0;font-size:15px;color:var(--mute)}
.notes b{display:block;font-size:13px;font-weight:600;color:var(--navy)}.notes .it span{font-family:'Cormorant Garamond';font-size:16px;font-weight:600;color:var(--mute)}
.foot{margin-top:14px;display:flex;justify-content:center;gap:26px;font-size:11.5px;font-weight:500;color:var(--mute)}
.foot i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:7px;vertical-align:-1px}
"""


def blossom(cx, cy, r, petal, center, n=5, rot=0):
    out = []
    for i in range(n):
        a = rot + 360 / n * i
        out.append(f'<ellipse cx="{cx}" cy="{cy - r * .55:.1f}" rx="{r * .42:.1f}" ry="{r * .62:.1f}" fill="{petal}" transform="rotate({a:.0f} {cx} {cy})"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * .26:.1f}" fill="{center}"/>')
    for i in range(6):
        a = math.radians(rot + 60 * i)
        out.append(f'<circle cx="{cx + math.cos(a) * r * .14:.1f}" cy="{cy + math.sin(a) * r * .14:.1f}" r="{r * .05:.1f}" fill="#fff" opacity=".7"/>')
    return "".join(out)


def leaf(x, y, L, ang, col, vein=True):
    p = f'<path d="M0 0 C {L*.3:.0f} {-L*.28:.0f} {L*.75:.0f} {-L*.24:.0f} {L} 0 C {L*.75:.0f} {L*.24:.0f} {L*.3:.0f} {L*.28:.0f} 0 0Z" fill="{col}"/>'
    v = f'<path d="M2 0 L{L*.85:.0f} 0" stroke="#fff" stroke-width="1" opacity=".45"/>' if vein else ""
    return f'<g transform="translate({x} {y}) rotate({ang})">{p}{v}</g>'


def bud(x, y, r, col):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x - r*.3:.1f}" cy="{y - r*.3:.1f}" r="{r*.35:.1f}" fill="#fff" opacity=".35"/>'


def spray(flip=False):
    """Corner spray, composed for the top-left corner (mirrored for bottom-right)."""
    g = [
        '<path d="M-10 170 C 60 140 110 90 140 10" stroke="#8FA98A" stroke-width="2" fill="none"/>',
        '<path d="M-10 120 C 70 120 150 150 230 120" stroke="#8FA98A" stroke-width="1.6" fill="none"/>',
        leaf(40, 140, 46, -70, "#A9C0A1"), leaf(78, 112, 40, -120, "#8FA98A"), leaf(110, 70, 38, -60, "#A9C0A1"),
        leaf(126, 40, 30, -130, "#8FA98A"), leaf(150, 134, 40, 20, "#A9C0A1"), leaf(190, 128, 36, -30, "#8FA98A"),
        leaf(18, 158, 34, 160, "#8FA98A"),
        blossom(62, 88, 34, "#E9B9A9", "#DDA93E", 5, 10), blossom(140, 14, 24, "#6E8FB8", "#F7EBCB", 6, 0),
        blossom(214, 118, 20, "#F2CDBF", "#D2604B", 5, 30), blossom(10, 30, 30, "#6E8FB8", "#F7EBCB", 6, 15),
        bud(100, 140, 7, "#D2604B"), bud(176, 98, 6, "#DDA93E"), bud(36, 176, 6, "#E9B9A9"),
    ]
    t = 'transform="translate(794 1122) rotate(180) scale(.62)"' if flip else ""
    return f'<g {t}>{"".join(g)}</g>'


def sprig(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M0 0 C 20 -10 40 -10 64 -4" stroke="#8FA98A" stroke-width="1.4" fill="none"/>'
            + leaf(14, -5, 18, -40, "#A9C0A1", False) + leaf(30, -8, 16, 30, "#8FA98A", False) + leaf(46, -7, 16, -35, "#A9C0A1", False)
            + bud(66, -4, 5, "#E9B9A9") + "</g>")


def page(mo):
    md = model(mo)
    size = {9: 58, 8: 62, 7: 68}.get(len(mo["name"]), 76)
    wd = "".join(f'<div class="{"we" if i >= 5 else ""}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))
    cells = []
    for c in md["cells"]:
        if c is None:
            cells.append('<div class="c"></div>'); continue
        cls = "c" + (f' {c["kind"]}' if c["kind"] else (" we" if c["we"] else ""))
        lab = {"cuti": "cuti umum", "m5": "tiada kelas"}.get(c["kind"], "")
        cells.append(f'<div class="{cls}" {cell_attrs(c)}><span class="n">{c["d"]}</span>'
                     + (f'<span class="lab">{lab}</span>' if lab else "") + "</div>")
    roman = ["i", "ii", "iii", "iv", "v"]
    wks = []
    for w in md["weeks"]:
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5"><div class="r">{roman[4]}</div><b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}"><div class="r">{roman[w["no"]-1]}</div><b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    flora = f'<svg class="flora" style="left:0;top:0" width="794" height="1122" viewBox="0 0 794 1122">{spray()}{spray(True)}</svg>'
    body = f"""<div class="page" data-month="{mo['m']}">{flora}
<div class="top"><div style="padding-left:130px;padding-top:6px"><div class="eyebrow">{e(DATA['eyebrow'])}</div></div><img class="logo" src="{LOGO}" alt="Minda Optima"></div>
<div style="position:relative;padding-left:130px"><h1>{e(mo['name'])}<span>{YEAR}</span></h1><div class="tag">{e(mo['tagline'])}</div></div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec">{e(DATA['section_weeks'])}</div><div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><span><i style="background:var(--mus)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:var(--coral)"></i>{e(DATA['legend_week5'])}</span></div>
</div>"""
    return doc(f"{mo['name']} {YEAR}", FONTS, CSS.replace("SIZE", str(size)), body)
