"""VARIATION 2 — CHEERFUL & COLOURFUL: Bauhaus-style geometric header, harmonised palette."""
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc

FONTS = "family=Fredoka:wght@500;600;700&family=Nunito:wght@600;700;800;900"
CSS = """
:root{--blue:#2563D9;--navy:#14275A;--yel:#FFC42E;--red:#EF4B3F;--teal:#1FB3A3;--pink:#F48FB1;--cream:#FFFBF2;--ink:#1D2740;--mute:#5E6A85}
body{font-family:'Nunito',sans-serif;color:var(--ink);background:var(--cream)}
.page{padding:28px 30px 28px}
.hero{position:relative;height:262px;border-radius:30px;background:var(--blue);overflow:hidden;padding:38px 40px}
.hero svg.geo{position:absolute;right:0;top:0;height:100%}
.eyebrow{position:relative;display:inline-block;background:var(--yel);color:var(--navy);font-weight:900;font-size:12px;letter-spacing:2.4px;padding:7px 14px;border-radius:10px}
h1{position:relative;margin-top:14px;font-family:'Fredoka';font-weight:700;font-size:SIZEpx;line-height:.95;color:#fff;letter-spacing:.5px}
h1 span{display:inline-block;font-size:.52em;background:#fff;color:var(--blue);padding:6px 16px 4px;border-radius:16px;vertical-align:middle;margin-left:12px;transform:rotate(-3deg)}
.tag{position:relative;margin-top:14px;font-size:17px;font-weight:800;color:#DCE7FF}
.logo{position:absolute;right:56px;top:136px;width:168px;height:168px;background:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(20,39,90,.18)}
.logo img{width:146px;height:auto}
.cal{flex:1;margin-top:50px;display:flex;flex-direction:column}
.wd,.grid{display:grid;grid-template-columns:repeat(7,1fr);gap:7px}
.wd div{text-align:center;font-family:'Fredoka';font-weight:600;font-size:17px;color:#fff;border-radius:12px;padding:6px 0}
.grid{flex:1;margin-top:8px}
.c{position:relative;border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1.5px #EEE8DA;padding:8px 10px}
.c.blank{background:transparent;box-shadow:none}
.c .n{font-family:'Fredoka';font-weight:600;font-size:24px;color:var(--ink)}
.c.we{background:#FFF4F7;box-shadow:inset 0 0 0 1.5px #FADDE7}
.c.we .n{color:#D2587F}
.c.cuti{background:var(--yel);box-shadow:none}
.c.cuti .n{color:var(--navy)}
.c.m5{background:var(--red);box-shadow:none;background-image:repeating-linear-gradient(135deg,rgba(255,255,255,.10) 0 8px,transparent 8px 16px)}
.c.m5 .n{color:#fff}
.c .lab{position:absolute;left:10px;bottom:7px;font-size:10px;font-weight:900}
.c.cuti .lab{color:var(--navy)}.c.m5 .lab{color:#fff}
.c .dot{position:absolute;right:9px;top:9px;width:9px;height:9px;border-radius:50%;background:#fff;opacity:.9}
.sec{margin-top:20px;display:flex;align-items:center;gap:10px;font-family:'Fredoka';font-weight:600;font-size:19px;color:var(--navy)}
.sec .shp{display:flex;gap:4px}.sec .shp i{width:10px;height:10px;display:block}
.weeks{margin-top:10px;display:grid;grid-template-columns:repeat(5,1fr);gap:9px}
.wk{position:relative;border-radius:18px;background:#fff;box-shadow:inset 0 0 0 1.5px #EEE8DA;padding:12px 12px 10px;min-height:98px;overflow:hidden}
.wk svg{position:absolute;right:-10px;top:-10px;width:52px;height:52px;opacity:.95}
.wk b{display:block;font-family:'Fredoka';font-weight:600;font-size:17px;color:var(--navy)}
.wk small{display:block;margin-top:2px;font-size:12px;font-weight:800;color:var(--mute)}
.wk .badge{display:inline-block;margin-top:8px;font-size:10.5px;font-weight:900;background:var(--yel);color:var(--navy);border-radius:8px;padding:2px 8px}
.wk.w5{background:var(--red);box-shadow:none}.wk.w5 b,.wk.w5 small{color:#fff}
.wk.w5 .badge{background:#fff;color:var(--red)}
.wk.none{background:transparent;box-shadow:inset 0 0 0 2px #E3DCCB;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:12px;color:var(--mute)}
.notes{margin-top:12px;border-radius:18px;background:#FFF1C7;padding:12px 18px;display:grid;grid-template-columns:150px 1fr 1fr;gap:14px}
.notes .t{font-family:'Fredoka';font-weight:600;font-size:15px;color:var(--navy);line-height:1.15}
.notes .t span{display:block;font-family:'Nunito';font-size:11.5px;font-weight:800;color:var(--mute)}
.notes b{display:block;font-size:13.5px;font-weight:900}.notes .it span{font-size:12.5px;font-weight:700;color:var(--mute)}
.foot{margin-top:12px;display:flex;justify-content:center;gap:22px;font-size:12px;font-weight:800;color:var(--mute)}
.foot i{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:7px;vertical-align:-1px}
"""
WD_COL = ["#2563D9", "#2563D9", "#2563D9", "#2563D9", "#2563D9", "#1FB3A3", "#1FB3A3"]
GEO = """<svg class="geo" viewBox="0 0 360 262" preserveAspectRatio="xMaxYMid slice">
<circle cx="300" cy="40" r="96" fill="#FFC42E"/><circle cx="300" cy="40" r="52" fill="#2563D9"/>
<path d="M150 262 A110 110 0 0 1 260 152 L260 262Z" fill="#EF4B3F"/>
<rect x="260" y="152" width="110" height="110" fill="#1FB3A3"/><path d="M260 262 A110 110 0 0 0 370 152 L370 262Z" fill="#14275A" opacity=".25"/>
<path d="M196 60 L236 128 L156 128Z" fill="#F48FB1"/>
<g fill="#fff" opacity=".35"><circle cx="120" cy="30" r="3"/><circle cx="138" cy="30" r="3"/><circle cx="156" cy="30" r="3"/><circle cx="120" cy="48" r="3"/><circle cx="138" cy="48" r="3"/><circle cx="156" cy="48" r="3"/><circle cx="120" cy="66" r="3"/><circle cx="138" cy="66" r="3"/><circle cx="156" cy="66" r="3"/></g>
</svg>"""
SHAPES = {1: '<circle cx="26" cy="26" r="22" fill="#2563D9"/>',
          2: '<path d="M26 4 L50 48 L2 48Z" fill="#1FB3A3"/>',
          3: '<rect x="4" y="4" width="44" height="44" rx="6" fill="#F48FB1"/>',
          4: '<path d="M4 48 A44 44 0 0 1 48 4 L48 48Z" fill="#FFC42E"/>',
          5: '<circle cx="26" cy="26" r="22" fill="#fff" opacity=".35"/>'}


def page(mo):
    md = model(mo)
    size = {9: 62, 8: 68, 7: 74}.get(len(mo["name"]), 84)
    wd = "".join(f'<div style="background:{WD_COL[i]}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))
    cells = []
    for c in md["cells"]:
        if c is None:
            cells.append('<div class="c blank"></div>'); continue
        cls = "c" + (f' {c["kind"]}' if c["kind"] else (" we" if c["we"] else ""))
        lab = {"cuti": "Cuti umum", "m5": "Tiada kelas"}.get(c["kind"], "")
        cells.append(f'<div class="{cls}" {cell_attrs(c)}><span class="n">{c["d"]}</span>'
                     + (f'<span class="dot"></span><span class="lab">{lab}</span>' if lab else "") + "</div>")
    wks = []
    for w in md["weeks"]:
        shp = f'<svg viewBox="0 0 52 52">{SHAPES[w["no"]]}</svg>'
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5">{shp}<b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}">{shp}<b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    body = f"""<div class="page" data-month="{mo['m']}">
<div class="hero">{GEO}<div class="eyebrow">{e(DATA['eyebrow'])}</div>
<h1>{e(mo['name'])}<span>{YEAR}</span></h1><div class="tag">{e(mo['tagline'])}</div></div>
<div class="logo"><img src="{LOGO}" alt="Minda Optima"></div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec"><span class="shp"><i style="background:#2563D9;border-radius:50%"></i><i style="background:#FFC42E"></i><i style="background:#EF4B3F;border-radius:50% 50% 0 0"></i></span>{e(DATA['section_weeks'])}</div>
<div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><span><i style="background:var(--yel)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:var(--red)"></i>{e(DATA['legend_week5'])}</span></div>
</div>"""
    return doc(f"{mo['name']} {YEAR}", FONTS, CSS.replace("SIZE", str(size)), body)
