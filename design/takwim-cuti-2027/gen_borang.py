# Muka surat 2: Borang Pengesahan Kalendar Cuti Staff 2027 (satu per jabatan)
import subprocess, os, sys
from pypdf import PdfWriter
HERE=os.path.dirname(os.path.abspath(__file__))
D="/root/.claude/skills/synced/932bcabc-ffbb-435b-af8b-a52962b5298d_f8796818-5002-4aef-80a5-3d885e6f0d2a/design-grafik/scripts/render.py"
SCR="/tmp/claude-0/-home-user-Graphic-Design/87cdb449-f202-554c-9768-f75d0c02bedf/scratchpad"
DEPT=[dict(key="sales-marketing",nama="Sales & Marketing",gen="gen_sales_marketing.py",
           waktu="Isnin–Jumaat, 8.30 pagi – 5.30 petang. Sabtu–Ahad cuti.",dark="#0F2A5C",acc="#E11D2E",soft="#EEF3FB",line="#dfe5ef"),
      dict(key="admin-operation",nama="Admin Operation",gen="gen_admin.py",
           waktu="Isnin–Khamis, 8.30 pagi – 1.30 petang. Sabtu–Ahad, 9.00 pagi – 12.30 tengah hari. Jumaat cuti.",dark="#3B1A6E",acc="#D6246E",soft="#F6F3FB",line="#e2dcee")]
SIGN=[("HOD Operation","Ketua Jabatan Operation"),("HOD Sales & Marketing","Ketua Jabatan Sales & Marketing"),("HR","Pengurusan Sumber Manusia"),("CEO","Ketua Pegawai Eksekutif")]
def stats(d):
    src=open(os.path.join(HERE,d["gen"])).read()
    ns={}; exec(src[:src.index("cal=calendar")],ns)
    H,W,fmt=ns["H"],ns["W"],ns["fmt"]
    cnt={t:fmt(sum(W(k,v) for k,v in H.items() if v==t)) for t in ("xu","xg","xt")}
    return fmt(sum(W(k,v) for k,v in H.items())),cnt
def page(d):
    tot,c=stats(d)
    boxes="".join(f'<div class="sg"><h4>{t}</h4><small>{s}</small><div class="sig"></div><div class="f"><span>Tandatangan</span></div><div class="ln"><b>Nama:</b></div><div class="ln"><b>Tarikh:</b></div></div>' for t,s in SIGN)
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>@page{{size:297mm 210mm;margin:0}}:root{{--dark:{d["dark"]};--acc:{d["acc"]};--soft:{d["soft"]};--line:{d["line"]}}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:297mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:Poppins,Arial,sans-serif;color:#1b2333;background:#fff}}
body{{padding:20px 30px;display:flex;flex-direction:column}}
header{{padding-bottom:10px;border-bottom:3px solid var(--dark);margin-bottom:14px}}
header small{{display:block;font-size:11.5px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:var(--acc)}}
header h1{{font-size:27px;line-height:1.1;font-weight:800;color:var(--dark)}}header h1 span{{color:var(--acc)}}
.info{{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;margin-bottom:14px}}
.card{{background:var(--soft);border-radius:10px;padding:11px 15px}}
.card h3{{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:1px;color:var(--dark);margin-bottom:6px}}
.row{{display:flex;font-size:11.5px;padding:3px 0;border-bottom:1px dashed var(--line)}}.row:last-child{{border:0}}.row b{{width:130px;flex:none;color:var(--dark)}}
.sum{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;text-align:center}}
.sum div{{background:#fff;border-radius:8px;padding:7px 4px}}.sum strong{{display:block;font-size:22px;font-weight:800;color:var(--dark);line-height:1}}.sum span{{font-size:9px;color:#5b6780}}
.sum div.t strong{{color:var(--acc)}}
.pern{{font-size:11.5px;line-height:1.6;margin-bottom:14px;padding:0 4px}}
.sgs{{flex:none;height:255px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}.cat{{flex:1;margin-top:12px;border:1.5px solid var(--line);border-radius:10px;padding:8px 14px;display:flex;flex-direction:column}}.cat h3{{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:1px;color:var(--dark)}}.cat i{{flex:1;border-bottom:1px solid #c9d0de;min-height:18px}}
.sg{{border:1.5px solid var(--line);border-radius:10px;padding:10px 12px;display:flex;flex-direction:column}}
.sg h4{{font-size:13px;font-weight:800;color:var(--dark)}}.sg small{{font-size:9px;color:#5b6780;margin-bottom:6px}}
.sig{{flex:1;border-bottom:1.5px solid #1b2333;min-height:60px}}.f{{font-size:8.5px;color:#8590a6;margin:3px 0 12px}}
.ln{{font-size:10.5px;border-bottom:1px solid #c9d0de;padding:7px 0 2px;display:flex;gap:6px}}.ln b{{color:var(--dark);font-weight:600}}
footer{{font-size:9px;color:#8590a6;margin-top:8px;display:flex;justify-content:space-between}}
</style></head><body>
<header><small>Jabatan {d["nama"].replace("&","&amp;")} · Minda Optima</small><h1>Borang Pengesahan Kalendar Cuti Staff <span>2027</span></h1></header>
<div class="info"><div class="card"><h3>Maklumat Kalendar</h3>
<div class="row"><b>Jabatan</b><span>{d["nama"].replace("&","&amp;")}</span></div>
<div class="row"><b>Tahun</b><span>2027 (1 Januari – 31 Disember 2027)</span></div>
<div class="row"><b>Waktu bekerja</b><span>{d["waktu"]}</span></div>
<div class="row"><b>Rujukan</b><span>Kalendar Cuti Staff 2027 — muka surat 1</span></div></div>
<div class="card"><h3>Ringkasan Cuti</h3><div class="sum">
<div class="t"><strong>{tot}</strong><span>Jumlah hari</span></div><div><strong>{c["xu"]}</strong><span>Cuti umum</span></div>
<div><strong>{c["xg"]}</strong><span>Cuti ganti</span></div><div><strong>{c["xt"]}</strong><span>Cuti tambahan</span></div></div></div></div>
<p class="pern">Dengan tandatangan di bawah, pihak-pihak berikut <b>mengesahkan dan meluluskan</b> Kalendar Cuti Staff 2027 bagi Jabatan {d["nama"].replace("&","&amp;")} seperti yang dinyatakan pada muka surat 1, termasuk cuti umum, cuti ganti dan cuti tambahan.</p>
<div class="sgs">{boxes}</div><div class="cat"><h3>Catatan / Ulasan</h3><i></i><i></i></div>
<footer><span>Minda Optima · Borang Pengesahan Kalendar Cuti Staff 2027</span><span>Muka surat 2 / 2</span></footer>
</body></html>'''
for d in DEPT:
    html=os.path.join(HERE,f"borang-{d['key']}-2027.html"); open(html,"w").write(page(d))
    p1=os.path.join(SCR,f"p1-{d['key']}.pdf"); p2=os.path.join(SCR,f"p2-{d['key']}.pdf")
    for src,out in ((os.path.join(HERE,f"{d['key']}-2027.html"),p1),(html,p2)):
        subprocess.run([sys.executable,D,src,out,"--size","a4-landscape","--engine","browser"],check=True,stdout=subprocess.DEVNULL,timeout=120)
    w=PdfWriter(); w.append(p1); w.append(p2); w.write(os.path.join(HERE,f"takwim-cuti-2027-{d['key']}.pdf"))
    print("OK",d["key"],stats(d))
