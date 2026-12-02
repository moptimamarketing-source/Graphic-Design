"""VARIATION 1 — MODERN PREMIUM: white space, hairline structure, refined type."""
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc

FONTS = "family=Manrope:wght@300;400;500;600;700;800"
CSS = """
:root{--navy:#13285C;--ink:#1C2333;--mute:#6B7487;--hair:#E4E7EE;--yel:#F2B630;--yel-s:#FFF6DD;--red:#D63F3A;--red-s:#FDECEA;--acc:ACC}
body{font-family:'Manrope',sans-serif;color:var(--ink);background:#fff}
.page{padding:58px 60px 40px}
.top{display:flex;justify-content:space-between;align-items:flex-start}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:3.2px;color:var(--navy);display:flex;align-items:center;gap:12px}
.eyebrow:after{content:'';width:46px;height:2px;background:var(--yel)}
.logo{width:132px;height:auto;display:block;margin-top:-10px}
h1{margin-top:22px;font-weight:800;font-size:SIZEpx;letter-spacing:-1.5px;line-height:.92;color:var(--navy)}
h1 span{font-weight:300;color:var(--acc);letter-spacing:-1px;margin-left:12px}
.tag{margin-top:16px;font-size:16px;font-weight:500;color:var(--mute)}
.cal{flex:1;margin-top:34px;display:flex;flex-direction:column}
.wd,.row{display:grid;grid-template-columns:repeat(7,1fr)}
.wd div{font-size:11px;font-weight:800;letter-spacing:2px;color:var(--mute);padding:0 0 10px 12px}
.wd div.we{color:var(--acc)}
.grid{flex:1;display:grid;grid-template-columns:repeat(7,1fr);border-top:2px solid var(--navy)}
.c{position:relative;border-bottom:1px solid var(--hair);border-left:1px solid var(--hair);padding:10px 12px}
.c:nth-child(7n+1){border-left:none}
.c.we{background:#F7F8FB}
.c .n{font-size:21px;font-weight:600;color:var(--ink);display:inline-flex;align-items:center;justify-content:center;min-width:0}
.c.we .n{color:var(--acc)}
.c.cuti{background:var(--yel-s)}
.c.cuti .n,.c.m5 .n{width:34px;height:34px;border-radius:50%;margin:-5px 0 0 -6px}
.c.cuti .n{background:var(--yel);color:var(--navy)}
.c.m5{background:var(--red-s)}
.c.m5 .n{background:var(--red);color:#fff}
.c .lab{position:absolute;left:12px;bottom:8px;font-size:9px;font-weight:700;letter-spacing:.6px;text-transform:uppercase}
.c.cuti .lab{color:#9A6B00}.c.m5 .lab{color:var(--red)}
.sec{margin-top:26px;font-size:11px;font-weight:800;letter-spacing:2.6px;text-transform:uppercase;color:var(--navy)}
.weeks{margin-top:12px;display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)}
.wk{position:relative;padding:14px 14px 14px;border-left:1px solid var(--hair);min-height:96px}
.wk:first-child{border-left:none;padding-left:0}
.wk .big{font-size:26px;font-weight:300;color:var(--acc);line-height:1}
.wk b{display:block;margin-top:6px;font-size:13px;font-weight:800;color:var(--navy)}
.wk small{display:block;margin-top:2px;font-size:12px;font-weight:500;color:var(--mute)}
.wk .badge{display:inline-block;margin-top:7px;font-size:10px;font-weight:700;color:#8A5E00;background:var(--yel-s);border-radius:99px;padding:2px 9px}
.wk.w5:before{content:'';position:absolute;left:0;right:0;top:-1px;height:3px;background:var(--red)}
.wk.w5 .big,.wk.w5 b{color:var(--red)}
.wk.w5 .badge{background:var(--red);color:#fff}
.wk.none{display:flex;align-items:center;font-size:12px;font-weight:600;color:var(--mute);font-style:italic}
.notes{margin-top:18px;display:grid;grid-template-columns:160px 1fr 1fr;gap:16px;padding-left:16px;border-left:3px solid var(--yel)}
.notes .t{font-size:11px;font-weight:800;letter-spacing:2px;color:var(--navy)}
.notes .t span{display:block;font-weight:500;letter-spacing:0;color:var(--mute);font-size:11.5px;margin-top:3px}
.notes b{display:block;font-size:13px;font-weight:800}.notes .it span{font-size:12.5px;color:var(--mute)}
.foot{margin-top:18px;display:flex;gap:24px;font-size:11px;font-weight:600;color:var(--mute)}
.foot i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px;vertical-align:-1px}
"""


def page(mo):
    md = model(mo)
    size = {9: 60, 8: 64, 7: 70}.get(len(mo["name"]), 78)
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
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5"><div class="big">05</div><b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}"><div class="big">0{w["no"]}</div><b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    body = f"""<div class="page" data-month="{mo['m']}">
<div class="top"><div class="eyebrow">{e(DATA['eyebrow'])}</div><img class="logo" src="{LOGO}" alt="Minda Optima"></div>
<h1>{e(mo['name'])}<span>{YEAR}</span></h1><div class="tag">{e(mo['tagline'])}</div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec">{e(DATA['section_weeks'])}</div><div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><span><i style="background:var(--yel)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:var(--red)"></i>{e(DATA['legend_week5'])}</span></div>
</div>"""
    return doc(f"{mo['name']} {YEAR}", FONTS, CSS.replace("ACC", mo["accent"]).replace("SIZE", str(size)), body)
