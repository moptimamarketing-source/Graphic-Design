import calendar, sys
Y=2027
H_SM={(1,1):'h',(2,8):'h',(3,9):'t',(3,10):'h',(3,11):'h',(3,12):'h',(5,1):'h',(5,17):'h',(6,7):'h',(8,31):'h',(9,16):'h',(10,28):'h',(12,10):'h',(12,25):'h'}
SEN_SM=[(1,"1","Jum","Tahun Baru"),(2,"8","Isn","Tahun Baru Cina"),(3,"9","Sel","Cuti Tambahan Aidilfitri"),(3,"10–11","Rab–Kha","Hari Raya Aidilfitri"),(3,"12","Jum","Hari Raya Aidilfitri"),(5,"1","Sab","Hari Pekerja"),(5,"17","Isn","Hari Raya Aidiladha"),(6,"7","Isn","Keputeraan Agong"),(8,"31","Sel","Hari Kebangsaan"),(9,"16","Kha","Hari Malaysia"),(10,"28","Kha","Deepavali"),(12,"10","Jum","Keputeraan Sultan Selangor"),(12,"25","Sab","Krismas")]
BLN=["Januari","Februari","Mac","April","Mei","Jun","Julai","Ogos","September","Oktober","November","Disember"]
BS=["Jan","Feb","Mac","Apr","Mei","Jun","Jul","Ogos","Sep","Okt","Nov","Dis"]
THEMES={"biru":dict(dark="#0F2A5C",acc="#E11D2E",tam="#1E63E9",soft="#EEF3FB",wk="#8A96AD"),
        "ungu":dict(dark="#3B1A6E",acc="#D6246E",tam="#0E9384",soft="#F4F0FB",wk="#9A8DB3"),
        "hijau":dict(dark="#0B4A3F",acc="#E4572E",tam="#2B7FD4",soft="#EEF6F2",wk="#8AA39B")}
cal=calendar.Calendar(0)
def month(m,H,W=lambda k,v:.5 if v=="s" else 1):
    hd="".join(f'<b class="{"we" if i>=5 else ""}">{x}</b>' for i,x in enumerate("ISRKJSA"))
    cells="";weeks=cal.monthdayscalendar(Y,m)
    while len(weeks)<6: weeks.append([0]*7)
    for w in weeks:
        for i,d in enumerate(w):
            if not d: cells+="<i></i>";continue
            c=H.get((m,d)); cls={"t":"t","h":"h","s":"s"}.get(c) or ("we" if i>=5 else "")
            cells+=f'<i class="{cls}"><span>{d}</span></i>'
    n=sum(W(k,v) for k,v in H.items() if k[0]==m)
    badge=f'<em>{fmt(n)} hari</em>' if n else ''
    return f'<div class="m"><h3>{BLN[m-1]}{badge}</h3><div class="g">{hd}{cells}</div></div>'
def fmt(n): return str(int(n)) if n==int(n) else (f"{int(n)}½" if n>=1 else "½")
def build(t,out,H,SEN,jab,wkhalf=False,note=''):
    import datetime as _d
    W=lambda k,v: .5 if (v=='s' or (wkhalf and _d.date(Y,k[0],k[1]).weekday()>=5)) else 1
    T=THEMES[t]
    rows="".join(f'<li class="{"t" if "Tambahan" in n else ("s" if "Half" in n or "Separuh" in n else "")}"><span class="dt"><strong>{d}</strong> {BS[m-1]}</span><span class="nm">{n}<small>{h}</small></span></li>' for m,d,h,n in SEN)
    html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>:root{{--dark:{T["dark"]};--acc:{T["acc"]};--tam:{T["tam"]};--soft:{T["soft"]};--wk:{T["wk"]}}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:297mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:Poppins,Arial,sans-serif;color:#1b2333;background:#fff}}
body{{padding:22px 26px;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:12px;border-bottom:3px solid var(--dark);margin-bottom:14px}}
.tt small{{display:block;font-size:12px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:var(--acc)}}
.tt h1{{font-size:34px;line-height:1;font-weight:800;color:var(--dark)}}.tt h1 span{{color:var(--acc)}}
.leg{{display:flex;gap:18px;font-size:12px;font-weight:600;align-items:center}}.leg span{{display:flex;align-items:center;gap:7px}}
.dot{{width:18px;height:18px;border-radius:50%;background:var(--acc)}}.dot.t{{background:var(--tam)}}.dot.s{{background:#fff;box-shadow:inset 0 0 0 2.5px var(--acc)}}.dot.w{{background:var(--soft);border:1.5px solid var(--wk)}}
main{{flex:1;display:grid;grid-template-columns:1fr 238px;gap:18px;min-height:0}}
.cals{{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:10px 12px}}
.m{{border:1.5px solid #dfe5ef;border-radius:10px;overflow:hidden;display:flex;flex-direction:column}}
.m h3{{background:var(--dark);color:#fff;font-size:13.5px;font-weight:700;padding:5px 10px;display:flex;justify-content:space-between;align-items:center;letter-spacing:.3px}}
.m h3 em{{font-style:normal;font-size:9.5px;font-weight:700;background:var(--acc);border-radius:20px;padding:1px 8px}}
.g{{flex:1;display:grid;grid-template-columns:repeat(7,1fr);grid-auto-rows:1fr;padding:4px 5px 5px;text-align:center}}
.g b{{font-size:9.5px;font-weight:700;color:#5b6780;align-self:center}}.g b.we{{color:var(--acc)}}
.g i{{font-style:normal;font-size:11.5px;font-weight:500;display:flex;align-items:center;justify-content:center}}
.g i span{{width:21px;height:21px;display:flex;align-items:center;justify-content:center;border-radius:50%}}
.g i.we span{{color:var(--wk);background:var(--soft)}}
.g i.h span{{background:var(--acc);color:#fff;font-weight:700}}.g i.t span{{background:var(--tam);color:#fff;font-weight:700}}.g i.s span{{background:#fff;color:var(--acc);font-weight:700;box-shadow:inset 0 0 0 2px var(--acc)}}
aside{{background:var(--soft);border-radius:12px;padding:14px 14px 12px;display:flex;flex-direction:column}}
aside h2{{font-size:13px;font-weight:800;color:var(--dark);text-transform:uppercase;letter-spacing:1px}}
aside .tot{{font-size:11px;color:#5b6780;margin:2px 0 8px}}aside .tot i{{display:block;font-style:normal;font-size:9.5px;color:var(--dark);background:#fff;border-radius:6px;padding:4px 7px;margin-top:5px;line-height:1.35}}aside .tot b{{color:var(--acc);font-size:15px}}
ul{{list-style:none;display:flex;flex-direction:column;justify-content:space-between;flex:1}}
li{{display:flex;gap:9px;align-items:center;background:#fff;border-radius:8px;padding:5px 8px;border-left:4px solid var(--acc)}}li.t{{border-left-color:var(--tam)}}li.s{{border-left-style:dashed}}
.dt{{width:58px;flex:none;font-size:10px;color:#5b6780;line-height:1.1}}.dt strong{{display:block;font-size:14px;color:var(--dark);font-weight:800}}
li.t .dt strong{{color:var(--tam)}}
.nm{{font-size:11px;font-weight:600;line-height:1.2}}.nm small{{display:block;font-size:9px;font-weight:500;color:#8590a6}}
footer{{font-size:9.5px;color:#8590a6;margin-top:8px;display:flex;justify-content:space-between}}
</style></head><body>
<header><div class="tt"><small>Jabatan {jab} · Minda Optima</small><h1>Takwim Cuti <span>{Y}</span></h1></div>
<div class="leg"><span><i class="dot"></i>Cuti {jab}</span><span><i class="dot t"></i>Cuti Tambahan</span>{'<span><i class="dot s"></i>Separuh Hari</span>' if "s" in H.values() else ""}<span><i class="dot w"></i>Sabtu / Ahad</span></div></header>
<main><div class="cals">{"".join(month(m,H,W) for m in range(1,13))}</div>
<aside><h2>Senarai Cuti {Y}</h2><div class="tot"><b>{fmt(sum(W(k,v) for k,v in H.items()))}</b> hari cuti setahun{note}</div><ul>{rows}</ul></aside></main>
</body></html>'''
    open(out,"w").write(html)
H_AO={(1,30):'h',(1,31):'h',(2,6):'h',(2,7):'h',(3,9):'t',(3,10):'h',(3,11):'h',(3,13):'t',(3,14):'t',(5,1):'h',(5,30):'h',(5,17):'h',(6,7):'h',(8,31):'h',(9,16):'h',(10,28):'h',(12,30):'h',(12,31):'h'}
SEN_AO=[(1,"30–31","Sab–Ahd · 1 hari","Cuti Ganti Tahun Baru"),(2,"6–7","Sab–Ahd · 1 hari","Tahun Baru Cina"),(3,"9","Sel","Cuti Tambahan Aidilfitri"),(3,"10–11","Rab–Kha","Hari Raya Aidilfitri"),(3,"13–14","Sab–Ahd · 1 hari","Cuti Tambahan Aidilfitri"),(5,"1","Sab · ½ hari","Hari Pekerja"),(5,"17","Isn","Hari Raya Aidiladha"),(5,"30","Ahd · ½ hari","Hari Pekerja"),(6,"7","Isn","Keputeraan Agong"),(8,"31","Sel","Hari Kebangsaan"),(9,"16","Kha","Hari Malaysia"),(10,"28","Kha","Deepavali"),(12,"30–31","Kha–Jum","Krismas")]
build("biru","v2-biru.html",H_SM,SEN_SM,"Sales &amp; Marketing");build("hijau","v2-hijau.html",H_SM,SEN_SM,"Sales &amp; Marketing")
build("ungu","admin-ops-2027.html",H_AO,SEN_AO,"Admin Operation",True,"<i>Sabtu &amp; Ahad kerja separuh hari — cuti pada Sab/Ahd dikira ½ hari.</i>")
