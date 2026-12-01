import calendar, datetime as dt
Y=2027
H={ # tarikh: jenis  (h=cuti biasa, t=cuti tambahan)
(1,1):'h',(2,8):'h',(3,9):'t',(3,10):'h',(3,11):'h',(3,12):'h',(5,1):'h',(5,17):'h',(6,7):'h',(8,31):'h',(9,16):'h',(10,28):'h',(12,25):'h'}
SENARAI=[("1 Jan","Tahun Baru"),("8 Feb","Tahun Baru Cina"),("9 Mac","Cuti Tambahan Hari Raya Aidilfitri"),("10–11 Mac","Hari Raya Aidilfitri (2 hari)"),("12 Mac","Hari Raya Aidilfitri"),("1 Mei","Hari Pekerja"),("17 Mei","Hari Raya Aidiladha"),("7 Jun","Keputeraan Yang di-Pertuan Agong"),("31 Ogos","Hari Kebangsaan"),("16 Sep","Hari Malaysia"),("28 Okt","Deepavali"),("25 Dis","Krismas")]
BLN=["JANUARI","FEBRUARI","MAC","APRIL","MEI","JUN","JULAI","OGOS","SEPTEMBER","OKTOBER","NOVEMBER","DISEMBER"]
cal=calendar.Calendar(0)
def month(m):
    h="".join(f"<b>{x}</b>" for x in "ISRKJSA")
    cells=""
    for w in cal.monthdayscalendar(Y,m):
        for i,d in enumerate(w):
            if not d: cells+="<i></i>";continue
            c=H.get((m,d)); cls="t" if c=="t" else ("h" if c else ("w" if i>=5 else ""))
            cells+=f'<i class="{cls}">{d}</i>'
    return f'<div class="m"><h3>{BLN[m-1]}</h3><div class="g">{h}{cells}</div></div>'
css='''@import url("https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;700;800&display=swap");
*{box-sizing:border-box;margin:0}html,body{width:100vw;height:100vh;overflow:hidden;font-family:Montserrat,Arial,sans-serif;color:#111;background:#fff}
body{padding:3.2vh 3.4vw}.top{display:flex;align-items:flex-start;padding-top:1.5vh;height:9vh;position:relative}
.leg{display:flex;align-items:center;gap:.7vw;font-size:1.3vw;font-weight:500}.pill{width:2.2vw;height:1.5vw;border-radius:.9vw;background:#e60000}.pill.b{background:#1a2bd6}
.yr{position:absolute;left:50%;transform:translateX(-50%);font-size:5.6vw;font-weight:800;letter-spacing:-.2vw;top:-.6vw}
.cals{display:grid;grid-template-columns:repeat(4,1fr);gap:1.6vh 2.2vw;margin-top:1vh}
.m h3{text-align:center;font-size:1.35vw;font-weight:800;margin-bottom:.8vh}
.g{display:grid;grid-template-columns:repeat(7,1fr);row-gap:.5vh;text-align:center;font-size:1.2vw}
.g b{font-size:.9vw;font-weight:700;margin-bottom:.4vh}.g b:nth-child(n+6){color:#e60000}
.g i{font-style:normal;font-weight:500}.g i.w{color:#e60000}.g i.h{color:#e60000;font-weight:800}.g i.t{color:#1a2bd6;font-weight:800}
.list{padding:7vh 6vw;font-size:2.4vw;line-height:1.55;color:#e60000;font-weight:500}.list h2{font-size:3vw;color:#111;margin-bottom:2.5vh}.list .t{color:#1a2bd6}
'''
cal_html=f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="top"><div><div class="leg"><span class="pill"></span>:Cuti Sales &amp; Marketing </div><div class="leg" style="margin-top:1vh"><span class="pill b"></span>:Cuti Tambahan</div></div><div class="yr">{Y}</div></div><div class="cals">{"".join(month(m) for m in range(1,13))}</div></body></html>'
rows="".join(f'<div class="{"t" if "Tambahan" in n else ""}">{d} {n}</div>' for d,n in SENARAI)
list_html=f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="list"><h2>Cuti Sales &amp; Marketing {Y}</h2>{rows}</div></body></html>'
open("kalendar-2027.html","w").write(cal_html);open("senarai-2027.html","w").write(list_html)
