"""VARIATION 6 (chosen) — Modern Premium (V1) + education & kindergarten elements.

Base: V1 layout, type and hairline grid. Added: flat ABC blocks, crayons, rainbow,
paper plane trail, ruler ticks and crayon-coloured week markers. Calendar grid stays clean.
"""
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc
import v1_modern_premium as v1

DY = 0          # vertical shift of header decorations (px); build_typeA.py sets this

FONTS = v1.FONTS + "&family=Fredoka:wght@600;700"
CRAYON = ["#2F6BD8", "#F2B630", "#E2554B", "#22A37A", "#8A5CD0", "#F28C38"]

EXTRA = """
.page{padding:56px 60px 38px}
.deco{position:absolute;pointer-events:none}
.page>*:not(.deco){position:relative;z-index:1}
.eyebrow{position:relative}
.tag:before{content:'';display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--yel);margin-right:10px;vertical-align:1px}
.c .n{font-feature-settings:'tnum'}
.weeks{border-top:none;position:relative;padding-top:6px}
.weeks:before{content:'';position:absolute;left:0;right:0;top:0;height:9px;
  background:linear-gradient(var(--hair),var(--hair)) 0 0/100% 1px no-repeat,
  repeating-linear-gradient(90deg,#C6CCD8 0 1px,transparent 1px 10px) 0 0/100% 5px no-repeat,
  repeating-linear-gradient(90deg,#9AA3B5 0 1.4px,transparent 1.4px 50px) 0 0/100% 9px no-repeat}
.wk{padding-top:16px}
.wk .big{font-family:'Fredoka';font-weight:600;font-size:15px;color:#fff;width:34px;height:34px;border-radius:12px;display:flex;align-items:center;justify-content:center;transform:rotate(-4deg)}
.wk.w5 .big{background:var(--red)!important;color:#fff}
.wk .ico{position:absolute;right:12px;top:16px;width:30px;height:30px;opacity:.9}
.sec{display:flex;align-items:center;gap:10px}
.sec svg{width:22px;height:22px}
.foot{align-items:center}
h1{width:max-content}
.foot .crayons{margin-left:auto;width:150px;height:47px;margin-top:-20px}
"""

# --- flat illustration pieces -------------------------------------------------
def block(x, y, s, col, top, side, letter):
    d = s * .28
    return (f'<polygon points="{x},{y} {x+s},{y} {x+s+d},{y-d} {x+d},{y-d}" fill="{top}"/>'
            f'<polygon points="{x+s},{y} {x+s+d},{y-d} {x+s+d},{y+s-d} {x+s},{y+s}" fill="{side}"/>'
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="{col}"/>'
            f'<rect x="{x+4}" y="{y+4}" width="{s-8}" height="{s-8}" rx="3" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>'
            f'<text x="{x+s/2}" y="{y+s*.73}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="{s*.62:.0f}" fill="#fff">{letter}</text>')


def crayon(x, y, L, col, ang):
    w = 11
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<rect x="0" y="{-w/2}" width="{L}" height="{w}" rx="2.5" fill="{col}"/>'
            f'<rect x="{L*.18:.0f}" y="{-w/2}" width="{L*.5:.0f}" height="{w}" fill="#fff" opacity=".28"/>'
            f'<rect x="{L*.22:.0f}" y="{-w/2}" width="2" height="{w}" fill="#fff" opacity=".6"/><rect x="{L*.64:.0f}" y="{-w/2}" width="2" height="{w}" fill="#fff" opacity=".6"/>'
            f'<path d="M{L} {-w/2} L{L+13} -1.5 L{L+13} 1.5 L{L} {w/2}Z" fill="{col}"/>'
            f'<path d="M{L} {-w/2} L{L+13} -1.5 L{L+13} 1.5 L{L} {w/2}Z" fill="#000" opacity=".12"/></g>')


def hero_illo():
    """ABC blocks + rainbow + crayons + stars. 200x130 box."""
    return f"""<svg class="deco" style="left:538px;top:{140 + DY}px" width="206" height="136" viewBox="0 0 206 136">
<g fill="none" stroke-linecap="round" stroke-width="7" opacity=".9">
 <path d="M28 120 A62 62 0 0 1 152 120" stroke="#E2554B"/><path d="M38 120 A52 52 0 0 1 142 120" stroke="#F2B630"/>
 <path d="M48 120 A42 42 0 0 1 132 120" stroke="#22A37A"/><path d="M58 120 A32 32 0 0 1 122 120" stroke="#2F6BD8"/></g>
<ellipse cx="22" cy="118" rx="16" ry="9" fill="#fff"/><ellipse cx="34" cy="114" rx="11" ry="9" fill="#fff"/><ellipse cx="14" cy="114" rx="9" ry="7" fill="#fff"/>
<g opacity=".95">{block(92, 88, 34, "#2F6BD8", "#7FA6EE", "#1F4DAA", "A")}{block(130, 88, 34, "#E2554B", "#F09A93", "#B73A31", "B")}{block(110, 50, 34, "#F2B630", "#F8D47A", "#C98F12", "C")}</g>
{crayon(176, 40, 40, "#22A37A", 70)}{crayon(190, 46, 36, "#8A5CD0", 82)}
<g fill="#F2B630"><path d="M62 14l3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/></g><path d="M186 18l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#2F6BD8"/>
<circle cx="88" cy="36" r="3.5" fill="#E2554B"/><circle cx="196" cy="92" r="3" fill="#22A37A"/>
</svg>"""


PLANE = """<svg class="deco" style="left:330px;top:{top}px" width="190" height="44" viewBox="0 0 190 44">
<path d="M4 34 C 40 40 70 10 110 22 S 150 30 158 20" fill="none" stroke="#9AA3B5" stroke-width="1.6" stroke-dasharray="4 5" stroke-linecap="round"/>
<g transform="translate(160 6) rotate(-8)"><path d="M0 14 L28 0 L18 26 L13 17Z" fill="#2F6BD8"/><path d="M0 14 L13 17 L28 0Z" fill="#7FA6EE"/><path d="M13 17 L18 26 L16 16Z" fill="#1F4DAA"/></g></svg>"""

WEEK_ICONS = {
    1: '<path d="M15 6C11 3 5 3 2 4v18c3-1 9-1 13 2 4-3 10-3 13-2V4c-3-1-9-1-13 2z" fill="#E8EEFB" stroke="#2F6BD8" stroke-width="1.8" stroke-linejoin="round"/><path d="M15 6v18" stroke="#2F6BD8" stroke-width="1.8"/>',
    2: '<g transform="rotate(-40 15 15)"><rect x="3" y="11" width="20" height="8" rx="1.5" fill="#F2B630"/><path d="M23 11 L29 15 L23 19Z" fill="#F6D7AE"/><path d="M27 13.7 L29 15 L27 16.3Z" fill="#1C2333"/><rect x="0" y="11" width="4" height="8" rx="1.5" fill="#E2554B"/></g>',
    3: '<rect x="4" y="9" width="22" height="13" rx="2" fill="#FCE7E5" stroke="#E2554B" stroke-width="1.8"/><path d="M8 9v5M12 9v3M16 9v5M20 9v3M24 9v5" stroke="#E2554B" stroke-width="1.5"/>',
    4: '<path d="M15 3l3.6 7.6 8.2 1-6 5.7 1.6 8.2L15 21.6 7.6 25.5l1.6-8.2-6-5.7 8.2-1z" fill="#DFF3EC" stroke="#22A37A" stroke-width="1.8" stroke-linejoin="round"/>',
    5: '<circle cx="15" cy="15" r="11.5" fill="#FDECEA" stroke="#D63F3A" stroke-width="1.8"/><path d="M10.5 12.5h.1M19.5 12.5h.1" stroke="#D63F3A" stroke-width="3" stroke-linecap="round"/><path d="M10 17.5c2.8 3.2 7.2 3.2 10 0" stroke="#D63F3A" stroke-width="1.9" fill="none" stroke-linecap="round"/>',
}
BOOK = '<svg viewBox="0 0 30 30">' + WEEK_ICONS[1] + '</svg>'
FOOT_CRAYONS = ('<svg class="crayons" viewBox="0 0 190 60">'
                + "".join(crayon(14 + i * 30, 58, 28 + (i % 3) * 6, c, -90 + (i - 2.5) * 4) for i, c in enumerate(CRAYON))
                + "</svg>")


def page(mo):
    md = model(mo)
    size = {9: 58, 8: 62, 7: 68}.get(len(mo["name"]), 76)
    wd = "".join(f'<div class="{"we" if i >= 5 else ""}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))
    cells = []
    for c in md["cells"]:
        if c is None:
            cells.append('<div class="c"></div>'); continue
        cls = "c" + (" we" if c["we"] else "") + (f' {c["kind"]}' if c["kind"] else "")
        lab = {"cuti": "Cuti umum", "m5": "Tiada kelas"}.get(c["kind"], "")
        cells.append(f'<div class="{cls}" {cell_attrs(c)}><span class="n">{c["d"]}</span>'
                     + (f'<span class="lab">{lab}</span>' if lab else "") + "</div>")
    wks = []
    for w in md["weeks"]:
        ico = f'<svg class="ico" viewBox="0 0 30 30">{WEEK_ICONS[w["no"]]}</svg>'
        num = f'<div class="big" style="background:{CRAYON[w["no"]-1]}">{w["no"]}</div>'
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5">{num}{ico}<b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}">{num}{ico}<b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    body = f"""<div class="page" data-month="{mo['m']}">{PLANE.replace("{top}", str(44 + DY))}{hero_illo()}
<div class="top"><div class="eyebrow">{e(DATA['eyebrow'])}</div><img class="logo" src="{LOGO}" alt="Minda Optima"></div>
<h1>{e(mo['name'])}<span>{YEAR}</span></h1><div class="tag">{e(mo['tagline'])}</div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec">{BOOK}{e(DATA['section_weeks'])}</div><div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><span><i style="background:var(--yel)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:var(--red)"></i>{e(DATA['legend_week5'])}</span>{FOOT_CRAYONS}</div>
</div>
<script>/* shrink the month title so it never reaches the illustration (max 470px wide) */
document.fonts.ready.then(()=>{{const h=document.querySelector('h1');let s=parseFloat(getComputedStyle(h).fontSize);
while(h.getBoundingClientRect().width>470&&s>40){{s-=1;h.style.fontSize=s+'px'}}document.body.dataset.fit=s}});</script>"""
    css = (v1.CSS + EXTRA).replace("ACC", mo["accent"]).replace("SIZE", str(size))
    return doc(f"{mo['name']} {YEAR}", FONTS, css, body)
