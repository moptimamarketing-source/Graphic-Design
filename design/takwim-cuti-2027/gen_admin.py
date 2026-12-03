# Takwim cuti 2027 — Jabatan Admin Operation
import calendar, datetime as dt
Y=2027
# u=cuti umum, g=cuti ganti, t=cuti tambahan, k=cuti umum jatuh hari rehat (Jumaat)
H={(1,1):'xk',(1,30):'xg',(1,31):'xg',(2,6):'xu',(2,7):'xu',(2,8):'xg',(3,9):'xt',(3,10):'xu',(3,11):'xu',(3,13):'xt',(3,14):'xt',
   (5,1):'xu',(5,15):'xt',(5,16):'xt',(5,17):'xu',(5,30):'xg',(6,7):'xu',(8,31):'xu',(9,16):'xu',(10,28):'xu',
   (12,10):'xk',(12,29):'xg',(12,30):'xg'}
SEN=[(1,"1","Jum","Tahun Baru","xk"),(1,"30–31","Sab–Ahd","Cuti Ganti Tahun Baru","xg"),(2,"6–7","Sab–Ahd","Tahun Baru Cina","xu"),(2,"8","Isn","Cuti Ganti Tahun Baru Cina","xg"),
 (3,"9","Sel","Cuti Tambahan Aidilfitri","xt"),(3,"10–11","Rab–Kha","Hari Raya Aidilfitri","xu"),(3,"13–14","Sab–Ahd","Cuti Tambahan Aidilfitri","xt"),
 (5,"1","Sab","Hari Pekerja","xu"),(5,"15–16","Sab–Ahd","Cuti Tambahan Raya Haji","xt"),(5,"17","Isn","Hari Raya Aidiladha","xu"),(5,"30","Ahd","Cuti Ganti Hari Pekerja","xg"),
 (6,"7","Isn","Keputeraan Agong","xu"),(8,"31","Sel","Hari Kebangsaan","xu"),(9,"16","Kha","Hari Malaysia","xu"),(10,"28","Kha","Deepavali","xu"),
 (12,"10","Jum","Keputeraan Sultan Selangor","xk"),(12,"29","Rab","Cuti Ganti Keputeraan Selangor","xg"),(12,"30","Kha","Cuti Ganti Krismas","xg")]
BLN=["Januari","Februari","Mac","April","Mei","Jun","Julai","Ogos","September","Oktober","November","Disember"]
BS=["Jan","Feb","Mac","Apr","Mei","Jun","Jul","Ogos","Sep","Okt","Nov","Dis"]
def W(k,v):  # nilai hari cuti: Sab/Ahd separuh hari kerja -> 1/2; cuti pada Jumaat (k) -> 0
    if v=='xk': return 0
    return .5 if dt.date(Y,*k).weekday()>=5 else 1
def fmt(n): return str(int(n)) if n==int(n) else (f"{int(n)}½" if n>=1 else "½")
cal=calendar.Calendar(0)
def month(m):
    hd="".join(f'<b class="{"fr" if i==4 else ""}">{x}</b>' for i,x in enumerate("ISRKJSA"))
    cells="";weeks=cal.monthdayscalendar(Y,m)
    while len(weeks)<6: weeks.append([0]*7)
    for w in weeks:
        for i,d in enumerate(w):
            if not d: cells+="<i></i>";continue
            c=H.get((m,d)) or ("fr" if i==4 else "")
            cells+=f'<i class="{c}"><span>{d}</span></i>'
    n=sum(W(k,v) for k,v in H.items() if k[0]==m)
    return f'<div class="m"><h3>{BLN[m-1]}{f"<em>{fmt(n)} hari</em>" if n else ""}</h3><div class="g">{hd}{cells}</div></div>'
rows="".join(f'<li class="{c}"><span class="dt"><strong>{d}</strong> {BS[m-1]}</span><span class="nm">{n}</span><span class="hr">{h}</span></li>' for m,d,h,n,c in SEN)
tot=sum(W(k,v) for k,v in H.items())
html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>@page{{size:297mm 210mm;margin:0}}
:root{{--dark:#3B1A6E;--cu:#D6246E;--cg:#16A34A;--ct:#2563EB;--ck:#8C93A5;--fr:#F1EEF7;--frt:#A59CBB}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:297mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:Poppins,Arial,sans-serif;color:#1b2333;background:#fff}}
body{{padding:20px 26px;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:10px;border-bottom:3px solid var(--dark);margin-bottom:12px}}
.tt small{{display:block;font-size:11.5px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:var(--cu)}}
.tt h1{{font-size:32px;line-height:1;font-weight:800;color:var(--dark)}}.tt h1 span{{color:var(--cu)}}
.tt p{{font-size:10px;color:#5b6780;margin-top:5px}}.tt p b{{color:var(--dark)}}
.leg{{display:grid;grid-template-columns:auto auto auto;gap:5px 16px;font-size:10.5px;font-weight:600}}.leg span{{display:flex;align-items:center;gap:6px}}
.dot{{width:15px;height:15px;border-radius:50%;flex:none}}.dot.xu{{background:var(--cu)}}.dot.xg{{background:var(--cg)}}.dot.xt{{background:var(--ct)}}.dot.xk{{background:var(--ck)}}.dot.fr{{background:var(--fr);box-shadow:inset 0 0 0 1.5px var(--frt)}}
main{{flex:1;display:grid;grid-template-columns:1fr 250px;gap:16px;min-height:0}}
.cals{{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:9px 11px}}
.m{{border:1.5px solid #e2dcee;border-radius:10px;overflow:hidden;display:flex;flex-direction:column}}
.m h3{{background:var(--dark);color:#fff;font-size:13px;font-weight:700;padding:4px 10px;display:flex;justify-content:space-between;align-items:center}}
.m h3 em{{font-style:normal;font-size:9.5px;font-weight:700;background:#fff;color:var(--dark);border-radius:20px;padding:1px 8px}}
.g{{flex:1;display:grid;grid-template-columns:repeat(7,1fr);grid-auto-rows:1fr;padding:3px 5px 4px;text-align:center}}
.g b{{font-size:9.5px;font-weight:700;color:#5b6780;align-self:center}}.g b.fr{{color:var(--frt)}}
.g i{{font-style:normal;font-size:11.5px;font-weight:500;display:flex;align-items:center;justify-content:center}}
.g i span{{width:21px;height:21px;display:flex;align-items:center;justify-content:center;border-radius:50%}}
.g i.fr span{{color:var(--frt);background:var(--fr)}}
.g i.xu span,.g i.xg span,.g i.xt span,.g i.xk span{{color:#fff;font-weight:700}}
.g i.xu span{{background:var(--cu)}}.g i.xg span{{background:var(--cg)}}.g i.xt span{{background:var(--ct)}}.g i.xk span{{background:var(--ck)}}
aside{{background:#F6F3FB;border-radius:12px;padding:12px 12px 10px;display:flex;flex-direction:column}}
aside h2{{font-size:12.5px;font-weight:800;color:var(--dark);text-transform:uppercase;letter-spacing:1px}}
.tot{{font-size:10.5px;color:#5b6780;margin:1px 0 7px}}.tot b{{color:var(--cu);font-size:14px}}
ul{{list-style:none;display:flex;flex-direction:column;justify-content:space-between;flex:1}}
li{{display:flex;gap:7px;align-items:center;background:#fff;border-radius:6px;padding:3px 7px;border-left:4px solid var(--cu)}}
li.xg{{border-left-color:var(--cg)}}li.xt{{border-left-color:var(--ct)}}li.xk{{border-left-color:var(--ck)}}
.dt{{width:58px;flex:none;font-size:9px;color:#5b6780}}.dt strong{{font-size:12px;color:var(--dark);font-weight:800}}
li.xg .dt strong{{color:var(--cg)}}li.xt .dt strong{{color:var(--ct)}}li.xk .dt strong{{color:var(--ck)}}
.nm{{font-size:10px;font-weight:600;line-height:1.15;flex:1}}.hr{{font-size:8.5px;color:#8590a6;flex:none}}
.note{{font-size:8.5px;color:#5b6780;margin-top:6px;line-height:1.35}}
</style></head><body>
<header><div class="tt"><small>Jabatan Admin Operation · Minda Optima</small><h1>Takwim Cuti <span>{Y}</span></h1>
<p><b>Waktu operasi:</b> Isnin–Khamis 8.30 pg – 1.30 ptg · Sabtu–Ahad 9.00 pg – 12.30 tgh · <b>Jumaat cuti</b></p></div>
<div class="leg"><span><i class="dot xu"></i>Cuti Umum</span><span><i class="dot xg"></i>Cuti Ganti</span><span><i class="dot xt"></i>Cuti Tambahan</span>
<span><i class="dot xk"></i>Cuti Umum jatuh hari Jumaat</span><span><i class="dot fr"></i>Jumaat (cuti mingguan)</span></div></header>
<main><div class="cals">{"".join(month(m) for m in range(1,13))}</div>
<aside><h2>Senarai Cuti {Y}</h2><div class="tot"><b>{fmt(tot)}</b> hari cuti setahun</div><ul>{rows}</ul>
<div class="note">Cuti pada Sabtu/Ahad dikira ½ hari (Sab + Ahd = 1 hari). Cuti umum yang jatuh hari Jumaat tidak dikira kerana diganti.</div></aside></main>
</body></html>'''
open("admin-operation-2027.html","w").write(html)
