"""VARIATION 4 — 3D EDUCATIONAL: vector 3D-style school objects, raised tiles, soft depth."""
from common import DATA, YEAR, LOGO, e, model, rng, cell_attrs, doc

FONTS = "family=Outfit:wght@400;500;600;700;800;900"
CSS = """
:root{--navy:#142B63;--ink:#1D2A48;--mute:#5F6B88;--blue:#2E6BE6;--yel:#FFC83A;--red:#E5483B}
body{font-family:'Outfit',sans-serif;color:var(--ink);background:linear-gradient(180deg,#E8F0FF 0,#F6F9FF 38%,#FAFBFF 100%)}
.page{padding:36px 40px 30px}
.blob{position:absolute;border-radius:50%;filter:blur(50px);opacity:.55;z-index:0}
.page>*:not(.blob){position:relative;z-index:1}
.head{display:flex;justify-content:space-between;height:268px}
.left{width:440px}
.logo{display:inline-flex;align-items:center;justify-content:center;width:150px;height:96px;border-radius:22px;background:linear-gradient(180deg,#fff,#F3F6FC);box-shadow:0 2px 0 #fff inset,0 6px 0 #DCE4F3,0 16px 26px rgba(20,43,99,.14)}
.logo img{width:124px;height:auto}
.eyebrow{margin-top:20px;display:inline-block;font-size:12px;font-weight:800;letter-spacing:2.8px;color:var(--blue);background:#fff;border-radius:10px;padding:6px 12px;box-shadow:0 3px 0 #DCE4F3}
h1{margin-top:12px;font-weight:900;font-size:SIZEpx;line-height:.95;color:var(--navy);letter-spacing:-.5px;
  text-shadow:0 1px 0 #9DB8F3,0 2px 0 #8EADF0,0 3px 0 #7FA1EC,0 4px 0 #6F95E8,0 5px 0 #5F89E4,0 12px 16px rgba(20,43,99,.22)}
.yr{display:inline-block;margin-left:10px;font-size:.5em;vertical-align:middle;color:var(--navy);text-shadow:none;padding:6px 14px 5px;border-radius:14px;
  background:linear-gradient(180deg,#FFE07A,#FFC31F);box-shadow:0 1px 0 #fff inset,0 5px 0 #D99A00,0 10px 16px rgba(217,154,0,.3)}
.tag{margin-top:16px;font-size:17px;font-weight:600;color:var(--mute)}
.illo{width:282px;height:268px}
.cal{flex:1;margin-top:4px;display:flex;flex-direction:column;background:rgba(255,255,255,.7);border-radius:26px;padding:14px;box-shadow:0 1px 0 #fff inset,0 18px 40px rgba(20,43,99,.10)}
.wd,.grid{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.wd div{text-align:center;font-weight:800;font-size:15px;color:#fff;border-radius:12px;padding:7px 0;background:linear-gradient(180deg,#4C86F5,#2E6BE6);box-shadow:0 4px 0 #1E4FB5}
.wd div.we{background:linear-gradient(180deg,#9BB3E8,#7F9BDA);box-shadow:0 4px 0 #6380C2}
.grid{flex:1;margin-top:14px}
.c{position:relative;border-radius:14px;padding:8px 11px;background:linear-gradient(180deg,#fff,#F2F6FD);box-shadow:0 1px 0 #fff inset,0 4px 0 #DCE3F1,0 8px 12px rgba(20,43,99,.06)}
.c.blank{background:none;box-shadow:inset 0 2px 4px rgba(20,43,99,.06);background-color:rgba(232,238,250,.6)}
.c .n{font-weight:700;font-size:23px;color:var(--ink)}
.c.we .n{color:#4A67B0}
.c.cuti{background:linear-gradient(180deg,#FFE58F,#FFC83A);box-shadow:0 1px 0 #FFF3C4 inset,0 4px 0 #D99A00,0 8px 12px rgba(217,154,0,.25)}
.c.cuti .n{color:var(--navy)}
.c.m5{background:linear-gradient(180deg,#F57A6E,#E5483B);box-shadow:0 1px 0 #FFB2AA inset,0 4px 0 #A92E22,0 8px 12px rgba(169,46,34,.28)}
.c.m5 .n{color:#fff}
.c .lab{position:absolute;left:11px;bottom:8px;font-size:10px;font-weight:800}
.c.cuti .lab{color:#7A5500}.c.m5 .lab{color:#fff}
.sec{margin-top:18px;font-size:18px;font-weight:800;color:var(--navy);display:flex;align-items:center;gap:10px}
.sec svg{width:30px}
.weeks{margin-top:10px;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.wk{position:relative;border-radius:18px;padding:12px 12px 10px 12px;min-height:96px;background:linear-gradient(180deg,#fff,#F2F6FD);box-shadow:0 1px 0 #fff inset,0 5px 0 #DCE3F1,0 12px 18px rgba(20,43,99,.08)}
.coin{float:left;width:32px;height:32px;margin-right:8px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:15px;color:#fff;
  background:radial-gradient(circle at 35% 30%,#7FA8FF,#2E6BE6 60%,#1E4FB5);box-shadow:0 3px 0 #173F95}
.wk b{display:block;font-weight:800;font-size:14.5px;color:var(--navy);padding-top:1px}
.wk small{display:block;font-size:12px;font-weight:600;color:var(--mute)}
.wk .badge{clear:both;display:inline-block;margin-top:10px;font-size:10.5px;font-weight:800;color:#6B4A00;border-radius:8px;padding:3px 8px;background:linear-gradient(180deg,#FFE58F,#FFC83A);box-shadow:0 2px 0 #D99A00}
.wk.w5{background:linear-gradient(180deg,#F57A6E,#E5483B);box-shadow:0 1px 0 #FFB2AA inset,0 5px 0 #A92E22,0 12px 18px rgba(169,46,34,.25)}
.wk.w5 b,.wk.w5 small{color:#fff}
.wk.w5 .coin{background:radial-gradient(circle at 35% 30%,#fff,#FFE3DF 70%);color:var(--red);box-shadow:0 3px 0 #C9665B}
.wk.w5 .badge{background:#fff;color:var(--red);box-shadow:0 2px 0 #C9665B}
.wk.none{display:flex;align-items:center;justify-content:center;text-align:center;font-size:12.5px;font-weight:700;color:var(--mute);background:rgba(232,238,250,.6);box-shadow:inset 0 2px 5px rgba(20,43,99,.08)}
.notes{margin-top:12px;border-radius:18px;padding:12px 16px;display:grid;grid-template-columns:150px 1fr 1fr;gap:14px;background:linear-gradient(180deg,#FFF6D6,#FFEBB0);box-shadow:0 4px 0 #EFC75A}
.notes .t{font-weight:900;font-size:13px;letter-spacing:1px;color:var(--navy)}
.notes .t span{display:block;font-weight:600;letter-spacing:0;font-size:12px;color:var(--mute)}
.notes b{display:block;font-size:13.5px;font-weight:800}.notes .it span{font-size:12.5px;font-weight:500;color:var(--mute)}
.foot{margin-top:14px;display:flex;justify-content:center;gap:24px;font-size:12px;font-weight:600;color:var(--mute)}
.foot i{display:inline-block;width:14px;height:14px;border-radius:5px;margin-right:7px;vertical-align:-2px}
"""

ILLO = """<svg class="illo" viewBox="0 0 282 268">
<defs>
 <linearGradient id="bb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B8FF7"/><stop offset="1" stop-color="#1F55C9"/></linearGradient>
 <linearGradient id="br" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7766A"/><stop offset="1" stop-color="#C8392D"/></linearGradient>
 <linearGradient id="by" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD866"/><stop offset="1" stop-color="#EFA90F"/></linearGradient>
 <linearGradient id="pg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF8E8"/><stop offset="1" stop-color="#E8DCC2"/></linearGradient>
 <linearGradient id="pc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFD24D"/><stop offset=".33" stop-color="#FFD24D"/><stop offset=".34" stop-color="#F5B514"/><stop offset=".66" stop-color="#F5B514"/><stop offset=".67" stop-color="#D89708"/><stop offset="1" stop-color="#D89708"/></linearGradient>
 <linearGradient id="fe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9EDF5"/><stop offset=".5" stop-color="#AEB7C8"/><stop offset="1" stop-color="#8D97AB"/></linearGradient>
 <linearGradient id="er" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF9DB0"/><stop offset="1" stop-color="#E0607A"/></linearGradient>
 <linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F6D7AE"/><stop offset="1" stop-color="#D9A86E"/></linearGradient>
 <radialGradient id="sh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#142B63" stop-opacity=".28"/><stop offset="1" stop-color="#142B63" stop-opacity="0"/></radialGradient>
 <linearGradient id="cubeF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3DCCB9"/><stop offset="1" stop-color="#14A08E"/></linearGradient>
 <linearGradient id="cubeF2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7766A"/><stop offset="1" stop-color="#D23F32"/></linearGradient>
</defs>
<ellipse cx="146" cy="246" rx="128" ry="16" fill="url(#sh)"/>
<!-- book 1 (blue, bottom) -->
<polygon points="26,196 222,196 244,180 48,180" fill="#8FB2FA"/>
<polygon points="222,196 244,180 244,216 222,232" fill="url(#pg)"/>
<g stroke="#D8CBAE" stroke-width="1"><line x1="224" y1="203" x2="242" y2="190"/><line x1="224" y1="210" x2="242" y2="197"/><line x1="224" y1="217" x2="242" y2="204"/><line x1="224" y1="224" x2="242" y2="211"/></g>
<rect x="26" y="196" width="196" height="36" rx="3" fill="url(#bb)"/>
<rect x="40" y="196" width="8" height="36" fill="#fff" opacity=".22"/><rect x="194" y="196" width="8" height="36" fill="#fff" opacity=".22"/>
<rect x="80" y="206" width="88" height="14" rx="4" fill="#fff" opacity=".9"/>
<!-- book 2 (red) -->
<polygon points="40,164 210,164 230,150 60,150" fill="#F9A39A"/>
<polygon points="210,164 230,150 230,182 210,196" fill="url(#pg)"/>
<g stroke="#D8CBAE" stroke-width="1"><line x1="212" y1="171" x2="228" y2="160"/><line x1="212" y1="178" x2="228" y2="167"/><line x1="212" y1="185" x2="228" y2="174"/></g>
<rect x="40" y="164" width="170" height="32" rx="3" fill="url(#br)"/>
<rect x="52" y="164" width="7" height="32" fill="#fff" opacity=".22"/>
<circle cx="125" cy="180" r="8" fill="#FFD866"/>
<!-- book 3 (yellow, top) -->
<polygon points="34,136 196,136 214,124 52,124" fill="#FFE59A"/>
<polygon points="196,136 214,124 214,152 196,164" fill="url(#pg)"/>
<g stroke="#D8CBAE" stroke-width="1"><line x1="198" y1="143" x2="212" y2="133"/><line x1="198" y1="150" x2="212" y2="140"/><line x1="198" y1="157" x2="212" y2="147"/></g>
<rect x="34" y="136" width="162" height="28" rx="3" fill="url(#by)"/>
<rect x="46" y="136" width="6" height="28" fill="#fff" opacity=".3"/><rect x="74" y="145" width="80" height="10" rx="3" fill="#fff" opacity=".7"/>
<!-- cube A (teal) -->
<polygon points="52,86 98,86 114,75 68,75" fill="#7FE3D5"/>
<polygon points="98,86 114,75 114,121 98,132" fill="#0F8576"/>
<rect x="52" y="86" width="46" height="46" rx="5" fill="url(#cubeF)"/>
<text x="75" y="121" text-anchor="middle" font-family="Outfit" font-weight="900" font-size="32" fill="#fff">A</text>
<!-- cube B (red) -->
<polygon points="114,98 148,98 160,90 126,90" fill="#FBB0A8"/>
<polygon points="148,98 160,90 160,124 148,132" fill="#A92E22"/>
<rect x="114" y="98" width="34" height="34" rx="4" fill="url(#cubeF2)"/>
<text x="131" y="124" text-anchor="middle" font-family="Outfit" font-weight="900" font-size="24" fill="#fff">B</text>
<!-- pencil -->
<g transform="translate(184 128) rotate(24)">
 <rect x="-9" y="-112" width="18" height="96" fill="url(#pc)"/>
 <polygon points="-9,-16 9,-16 0,8" fill="url(#wood)"/><polygon points="-3,-2 3,-2 0,8" fill="#2A2F3D"/>
 <rect x="-9.5" y="-124" width="19" height="13" fill="url(#fe)"/><line x1="-9" y1="-119" x2="9" y2="-119" stroke="#7F889C" stroke-width="1"/>
 <rect x="-9" y="-140" width="18" height="17" rx="5" fill="url(#er)"/>
</g>
<!-- sparkles -->
<g fill="#FFC83A"><path d="M246 40l4 9 9 4-9 4-4 9-4-9-9-4 9-4z"/><path d="M30 60l3 6 6 3-6 3-3 6-3-6-6-3 6-3z" fill="#2E6BE6"/></g>
<circle cx="262" cy="102" r="5" fill="#E5483B"/><circle cx="22" cy="118" r="4" fill="#1FB3A3"/>
</svg>"""

BOOK_ICON = """<svg viewBox="0 0 30 22"><path d="M15 4C11 1 5 1 1 2v17c4-1 10-1 14 2 4-3 10-3 14-2V2c-4-1-10-1-14 2z" fill="#2E6BE6"/><path d="M15 4v17" stroke="#fff" stroke-width="1.5"/><path d="M1 19c4-1 10-1 14 2 4-3 10-3 14-2v2H1z" fill="#1E4FB5"/></svg>"""


def page(mo):
    md = model(mo)
    size = {9: 48, 8: 52, 7: 58}.get(len(mo["name"]), 66)
    wd = "".join(f'<div class="{"we" if i >= 5 else ""}">{e(x)}</div>' for i, x in enumerate(DATA["weekdays"]))
    cells = []
    for c in md["cells"]:
        if c is None:
            cells.append('<div class="c blank"></div>'); continue
        cls = "c" + (f' {c["kind"]}' if c["kind"] else (" we" if c["we"] else ""))
        lab = {"cuti": "Cuti umum", "m5": "Tiada kelas"}.get(c["kind"], "")
        cells.append(f'<div class="{cls}" {cell_attrs(c)}><span class="n">{c["d"]}</span>'
                     + (f'<span class="lab">{lab}</span>' if lab else "") + "</div>")
    wks = []
    for w in md["weeks"]:
        if w["no"] == 5:
            wks.append(f'<div class="wk w5" data-week="5"><span class="coin">5</span><b>Minggu 5</b><small>{rng(w, mo)}</small><span class="badge">{e(DATA["week5_note"])}</span></div>')
        else:
            bd = f'<span class="badge">{w["cuti"]} hari cuti</span>' if w["cuti"] else ""
            wks.append(f'<div class="wk" data-week="{w["no"]}"><span class="coin">{w["no"]}</span><b>Minggu {w["no"]}</b><small>{rng(w, mo)}</small>{bd}</div>')
    if not md["has_w5"]:
        wks.append(f'<div class="wk none" data-week="none">{e(DATA["no_week5"])}</div>')
    notes = ""
    if md["notes"]:
        its = "".join(f'<div class="it" data-note="{e(h["label"])}|{e(h["desc"])}"><b>{e(h["label"])}</b><span>{e(h["desc"])}</span></div>' for h in md["notes"])
        notes = f'<div class="notes"><div class="t">{e(DATA["holiday_title"])}<span>{e(DATA["holiday_subtitle"])}</span></div>{its}</div>'
    body = f"""<div class="page" data-month="{mo['m']}">
<div class="blob" style="width:340px;height:340px;left:-120px;top:-120px;background:#BFD5FF"></div>
<div class="blob" style="width:300px;height:300px;right:-90px;top:40px;background:#FFE3A1"></div>
<div class="head"><div class="left"><div class="logo"><img src="{LOGO}" alt="Minda Optima"></div><br>
<div class="eyebrow">{e(DATA['eyebrow'])}</div>
<h1>{e(mo['name'])}<span class="yr">{YEAR}</span></h1><div class="tag">{e(mo['tagline'])}</div></div>{ILLO}</div>
<div class="cal"><div class="wd">{wd}</div><div class="grid" style="grid-template-rows:repeat({md['rows']},1fr)">{''.join(cells)}</div></div>
<div class="sec">{BOOK_ICON}{e(DATA['section_weeks'])}</div><div class="weeks">{''.join(wks)}</div>{notes}
<div class="foot"><span><i style="background:linear-gradient(180deg,#FFE58F,#FFC83A)"></i>{e(DATA['legend_holiday'])}</span><span><i style="background:linear-gradient(180deg,#F57A6E,#E5483B)"></i>{e(DATA['legend_week5'])}</span></div>
</div>"""
    return doc(f"{mo['name']} {YEAR}", FONTS, CSS.replace("SIZE", str(size)), body)
