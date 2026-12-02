"""VARIATION 5 — CREATIVE EDITORIAL: magazine grid, oversized numerals, geometric blocks."""
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc

FONTS = "family=Archivo:wght@400;500;600;700;800;900&family=Archivo+Black&family=Fraunces:ital,opsz,wght@1,9..144,400;1,9..144,600"
CSS = """
:root{--navy:#0F2152;--ink:#141A2B;--mute:#6A7083;--yel:#FFC12E;--red:#E2412F;--paper:#F7F5F0;--rule:#D9D5CB;--acc:ACC}
body{font-family:'Archivo',sans-serif;color:var(--ink);background:var(--paper)}
.page{padding:40px 50px 34px}
.bar{display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid var(--ink);padding-bottom:12px}
.bar .k{font-size:11px;font-weight:800;letter-spacing:3px}
.bar img{width:112px;height:auto;display:block}
.hero{position:relative;height:262px;display:flex;align-items:flex-end;border-bottom:1.5px solid var(--ink)}
.num{position:relative;width:318px;height:100%;}
.num .circle{position:absolute;left:96px;top:26px;width:200px;height:200px;border-radius:50%;background:var(--yel)}
.num .sq{position:absolute;left:0;bottom:0;width:84px;height:84px;background:var(--red)}
.num .tri{position:absolute;left:250px;bottom:0;width:0;height:0;border-left:56px solid transparent;border-bottom:56px solid var(--acc)}
.num b{position:absolute;left:14px;bottom:-18px;font-family:'Archivo Black';font-weight:400;font-size:250px;line-height:1;letter-spacing:-14px;color:var(--navy)}
.ttl{flex:1;padding:0 0 22px 22px;border-left:1.5px solid var(--ink);margin-left:12px;align-self:stretch;display:flex;flex-direction:column;justify-content:flex-end}
.ttl .yr{font-family:'Archivo';font-weight:800;font-size:15px;letter-spacing:6px;color:var(--red)}
h1{margin-top:6px;font-family:'Archivo Black';font-weight:400;font-size:SIZEpx;line-height:.9;color:var(--navy);letter-spacing:-1px}
.tag{margin-top:14px;font-family:'Fraunces';font-style:italic;font-weight:400;font-size:22px;line-height:1.2;color:var(--ink);max-width:330px}
.cal{flex:1;margin-top:20px;display:flex;flex-direction:column}
.wd,.grid{display:grid;grid-template-columns:repeat(7,1fr)}
.wd{border-top:6px solid var(--navy)}
.wd div{font-size:11px;font-weight:900;letter-spacing:2px;padding:9px 10px;border-bottom:1.5px solid var(--ink)}
.wd div.we{color:var(--red)}
.grid{flex:1}
.c{position:relative;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule);padding:8px 10px}
.c:nth-child(7n){border-right:none}
.c .n{font-weight:700;font-size:25px;letter-spacing:-.5px;line-height:1}
.c.we .n{color:var(--red)}
.c.cuti{background:var(--yel)}
.c.m5{background:var(--red);background-image:repeating-linear-gradient(-45deg,rgba(255,255,255,.14) 0 2px,transparent 2px 9px)}
.c.m5 .n{color:#fff}
.c .lab{position:absolute;left:10px;bottom:8px;font-size:9px;font-weight:900;letter-spacing:1.4px;text-transform:uppercase}
.c.cuti .lab{color:var(--navy)}.c.m5 .lab{color:#fff}
.sec{margin-top:20px;display:flex;align-items:baseline;gap:12px}
.sec b{font-family:'Archivo Black';font-weight:400;font-size:20px;letter-spacing:-.3px;color:var(--navy)}
.sec span{flex:1;height:1.5px;background:var(--ink)}
.weeks{margin-top:10px;display:grid;grid-template-columns:repeat(5,1fr)}
.wk{position:relative;padding:4px 12px 12px;border-left:1.5px solid var(--ink);min-height:92px}
.wk:first-child{border-left:none;padding-left:0}
.wk .ix{font-family:'Archivo Black';font-size:40px;line-height:1;color:transparent;-webkit-text-stroke:1.4px var(--navy)}
.wk b{display:block;margin-top:4px;font-size:12px;font-weight:900;letter-spacing:1.5px;text-transform:uppercase}
.wk small{display:block;font-family:'Fraunces';font-style:italic;font-size:15px;color:var(--mute)}
.wk .badge{display:inline-block;white-space:nowrap;margin-top:5px;font-size:9px;font-weight:900;letter-spacing:.4px;text-transform:uppercase;background:var(--yel);padding:2px 7px}
.wk.w5 .ix{color:var(--red);-webkit-text-stroke:0}
.wk.w5 b{color:var(--red)}
.wk.w5 .badge{background:var(--red);color:#fff}
.wk.none{display:flex;align-items:center;font-family:'Fraunces';font-style:italic;font-size:15px;color:var(--mute)}
.notes{margin-top:12px;display:grid;grid-template-columns:150px 1fr 1fr;gap:14px;border-top:1.5px solid var(--ink);padding-top:10px}
.notes .t{font-size:11px;font-weight:900;letter-spacing:2px}
.notes .t span{display:block;font-family:'Fraunces';font-style:italic;font-weight:400;letter-spacing:0;font-size:14px;color:var(--mute)}
.notes b{display:block;font-size:13px;font-weight:800}.notes .it span{font-family:'Fraunces';font-style:italic;font-size:15px;color:var(--mute)}
.foot{margin-top:14px;padding-top:10px;border-top:1.5px solid var(--ink);display:flex;justify-content:space-between;font-size:11px;font-weight:700;color:var(--ink)}
.foot .lg{display:flex;gap:22px}
.foot i{display:inline-block;width:12px;height:12px;margin-right:7px;vertical-align:-2px}
.foot .pg{font-weight:900;letter-spacing:2px}
"""


def page(mo):
    md = model(mo)
    size = {9: 50, 8: 54, 7: 60}.get(len(mo["name"]), 68)
    wd = "".join(f'<div class="{"we" if i >= 5 else ""}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))
    cells = []
    for c in md["cells"]:
        if c is None:
            cells.append('<div class="c"></div>'); continue
        cls = "c" + (f' {c["kind"]}' if c["kind"] else (" we" if c["we"] else ""))
        lab = {"cuti": "Cuti umum", "m5": "Tiada kelas"}.get(c["kind"], "")
        cells.append(f'<div class="{cls}" {cell_attrs(c)}><span class="n">{c["d"]}</span>'
                     + (f'<span class="lab">{lab}</span>' if lab else "") + "</div>")
    wks = []
    for w in md["weeks"]:
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5"><div class="ix">05</div><b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}"><div class="ix">0{w["no"]}</div><b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    body = f"""<div class="page" data-month="{mo['m']}">
<div class="bar"><span class="k">{e(DATA['eyebrow'])}</span><img src="{LOGO}" alt="Minda Optima"></div>
<div class="hero"><div class="num"><div class="circle"></div><div class="sq"></div><div class="tri"></div><b>{mo['m']:02d}</b></div>
<div class="ttl"><div class="yr">{YEAR}</div><h1>{e(mo['name'])}</h1><div class="tag">{e(mo['tagline'])}</div></div></div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec"><b>{e(DATA['section_weeks'])}</b><span></span></div><div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><div class="lg"><span><i style="background:var(--yel)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:var(--red)"></i>{e(DATA['legend_week5'])}</span></div><span class="pg">{mo['m']:02d} / 12</span></div>
</div>"""
    return doc(f"{mo['name']} {YEAR}", FONTS, CSS.replace("ACC", mo["accent"]).replace("SIZE", str(size)), body)
