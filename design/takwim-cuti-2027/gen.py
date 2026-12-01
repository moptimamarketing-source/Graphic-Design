M=[("Januari",[("1 Jan (Jum)","Tahun Baru",0),("22 Jan (Jum)","Thaipusam",1)]),
("Februari",[("6–7 Feb (Sab–Ahd)","Tahun Baru Cina",1),("~25 Feb (Kha)","Nuzul Al-Quran (tertakluk)",1)]),
("Mac",[("~10 Mac (Rab)","Hari Raya Aidilfitri (tertakluk)",1)]),
("April",[]),
("Mei",[("1 Mei (Sab)","Hari Pekerja",0),("~17 Mei (Isn)","Hari Raya Aidiladha (tertakluk)",1),("~20 Mei (Kha)","Hari Wesak",1)]),
("Jun",[("7 Jun (Isn)","Keputeraan Yang di-Pertuan Agong",0),("~7 Jun","Awal Muharram (tertakluk)",1)]),
("Julai",[]),
("Ogos",[("~15 Ogos (Ahd)","Maulidur Rasul (tertakluk)",1),("31 Ogos (Sel)","Hari Kebangsaan",0)]),
("September",[("16 Sep (Kha)","Hari Malaysia",0)]),
("Oktober",[("~29 Okt (Jum)","Deepavali (tertakluk)",1)]),
("November",[]),
("Disember",[("11 Dis (Sab)","Hari Keputeraan Sultan Selangor",0),("25 Dis (Sab)","Hari Krismas",0)])]
cards=""
for n,hs in M:
    rows="".join(f'<div class="r"><span class="b"></span><span class="d">{d}</span><span class="n">{t}{" *" if e else ""}</span></div>' for d,t,e in hs)
    if not hs: rows='<div class="r none">Tiada cuti umum</div>'
    rows+='<div class="r"><span class="b"></span><span class="line">Cuti lain / tutup: ______________</span></div>'
    cards+=f'<div class="c"><h3>{n}</h3>{rows}</div>'
open("takwim-cuti-2027.html","w").write(f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>:root{{--b:#1D4ED8;--y:#FFC83D;--bg:#F3F6FF}}
*{{box-sizing:border-box;margin:0}}html,body{{width:100vw;height:100vh;overflow:hidden;font-family:Poppins,Arial,sans-serif;color:#14213d}}
body{{padding:22px 26px;background:#fff}}
header{{background:var(--b);color:#fff;border-radius:12px;padding:14px 20px;display:flex;justify-content:space-between;align-items:center}}
header h1{{font-size:26px;font-weight:800}}header h1 span{{color:var(--y)}}header p{{font-size:11px;opacity:.9;text-align:right;line-height:1.4}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:12px}}
.c{{background:var(--bg);border-radius:10px;padding:8px 12px;min-height:128px}}
h3{{font-size:13px;font-weight:800;color:var(--b);margin-bottom:4px;border-bottom:2px solid var(--y);display:inline-block}}
.r{{display:flex;align-items:center;gap:7px;font-size:10.5px;padding:2.5px 0}}.b{{width:12px;height:12px;border:1.5px solid var(--b);border-radius:3px;background:#fff;flex:none}}
.d{{font-weight:700;width:104px;flex:none}}.none{{color:#7a869f;font-style:italic}}.line{{color:#9aa5bd}}
footer{{font-size:9.5px;color:#55627f;margin-top:8px;line-height:1.5}}</style></head><body>
<header><h1>Takwim Cuti <span>2027</span></h1><p><b>Jabatan Sales &amp; Marketing</b><br>Minda Optima<br>☑ = Minda Optima cuti</p></header>
<div class="g">{cards}</div>
<footer>* Tarikh anggaran / bergantung pengisytiharan rasmi. Sahkan dengan senarai cuti umum &amp; kalendar KPM / kerajaan negeri sebelum guna. Cuti Sabtu/Ahad: semak sama ada ada cuti ganti. Cuti Hari Keputeraan Sultan Selangor untuk Selangor sahaja.</footer></body></html>''')
