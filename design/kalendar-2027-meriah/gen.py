#!/usr/bin/env python3
"""Jana 12 halaman HTML takwim 2027 Minda Optima (versi meriah)."""
import calendar
import random
from pathlib import Path

OUT = Path(__file__).parent / "html"
OUT.mkdir(exist_ok=True)
YEAR = 2027
HARI = ["I", "S", "R", "K", "J", "S", "A"]
HARI_PENUH = ["Isn", "Sel", "Rab", "Kha", "Jum", "Sab", "Ahd"]

# nama, singkatan, tagline, warna (gelap, cerah, lembut), sticker emoji
BULAN = [
    ("JANUARI", "Jan", "Jom mulakan pengembaraan membaca!", ("#1D4ED8", "#60A5FA", "#DBEAFE"), ["🎒", "📚", "✏️"]),
    ("FEBRUARI", "Feb", "Setiap huruf, satu langkah baharu.", ("#BE123C", "#FB7185", "#FFE4E6"), ["🏮", "🍊", "🧧"]),
    ("MAC", "Mac", "Baca sikit setiap hari, jauh perjalanan kita!", ("#047857", "#34D399", "#D1FAE5"), ["🌙", "🕌", "✨"]),
    ("APRIL", "Apr", "Buku ialah tiket ke dunia baharu.", ("#C2410C", "#FB923C", "#FFEDD5"), ["🚀", "📖", "🎈"]),
    ("MEI", "Mei", "Suku kata bersambung, cerita pun bermula!", ("#6D28D9", "#C084FC", "#EDE9FE"), ["🌼", "🕌", "🧩"]),
    ("JUN", "Jun", "Separuh perjalanan, semangat terus membara!", ("#0F766E", "#2DD4BF", "#CCFBF1"), ["👑", "🔥", "⭐"]),
    ("JULAI", "Jul", "Makin lancar, makin seronok membaca!", ("#BE185D", "#F472B6", "#FCE7F3"), ["🌈", "🦋", "📚"]),
    ("OGOS", "Ogos", "Membaca dengan bangga, merdekakan minda!", ("#1E3A8A", "#3B82F6", "#DBEAFE"), ["🇲🇾", "🎆", "⭐"]),
    ("SEPTEMBER", "Sep", "Setiap halaman, satu penemuan baharu.", ("#0369A1", "#38BDF8", "#E0F2FE"), ["🇲🇾", "🔍", "🌏"]),
    ("OKTOBER", "Okt", "Yakin membaca, berani bercerita!", ("#A21CAF", "#F59E0B", "#FAE8FF"), ["🪔", "🌺", "✨"]),
    ("NOVEMBER", "Nov", "Sikit lagi, destinasi makin dekat!", ("#4338CA", "#818CF8", "#E0E7FF"), ["🎯", "🏁", "💪"]),
    ("DISEMBER", "Dis", "Tahniah, pengembara cilik! Jom raikan!", ("#15803D", "#FACC15", "#DCFCE7"), ["🎉", "🏆", "🎊"]),
]

# cuti umum (cuti berganti): bulan -> list (hari_mula, hari_akhir, nama)
CUTI = {
    2: [(6, 7, "Tahun Baharu Cina")],
    3: [(9, 11, "Hari Raya Aidilfitri"), (13, 14, "Hari Raya Aidilfitri")],
    5: [(1, 1, "Hari Pekerja"), (15, 17, "Hari Raya Haji")],
    6: [(7, 7, "Hari Keputeraan YDP Agong")],
    9: [(16, 16, "Hari Malaysia")],
    10: [(28, 28, "Hari Deepavali")],
}

CONFETTI_COLS = ["#FFD23F", "#FF5D8F", "#3BCEAC", "#4D96FF", "#FF8C42", "#B983FF", "#FFFFFF"]
FLAG_COLS = ["#FF5D8F", "#FFD23F", "#3BCEAC", "#4D96FF", "#FF8C42", "#B983FF"]


def confetti(seed):
    rnd = random.Random(seed)
    out = []
    for _ in range(70):
        x, y = rnd.uniform(0, 794), rnd.uniform(0, 1123)
        c = rnd.choice(CONFETTI_COLS)
        r = rnd.uniform(0, 360)
        o = rnd.uniform(.55, .95)
        k = rnd.random()
        if k < .3:
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2.5,5.5):.1f}" fill="{c}" opacity="{o:.2f}"/>')
        elif k < .6:
            out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rnd.uniform(5,9):.0f}" height="{rnd.uniform(10,16):.0f}" rx="2" fill="{c}" opacity="{o:.2f}" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>')
        elif k < .8:
            out.append(f'<path d="M{x:.0f} {y:.0f} q5 -8 10 0 t10 0 t10 0" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="{o:.2f}" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>')
        else:
            s = rnd.uniform(5, 9)
            pts = " ".join(f"{x + s*(1 if i%2==0 else .42)*__import__('math').cos(__import__('math').pi*i/5 - 1.5708):.1f},{y + s*(1 if i%2==0 else .42)*__import__('math').sin(__import__('math').pi*i/5 - 1.5708):.1f}" for i in range(10))
            out.append(f'<polygon points="{pts}" fill="{c}" opacity="{o:.2f}"/>')
    return "\n".join(out)


def bunting():
    n, w = 15, 794
    parts = ['<path d="M-10 18 Q397 78 804 18" stroke="#1F2350" stroke-width="2.5" fill="none"/>']
    for i in range(n):
        t = (i + .5) / n
        x = -10 + t * 814
        y = (1 - t) ** 2 * 18 + 2 * (1 - t) * t * 78 + t ** 2 * 18
        c = FLAG_COLS[i % len(FLAG_COLS)]
        parts.append(f'<path d="M{x-20:.0f} {y-2:.0f} L{x+20:.0f} {y-2:.0f} L{x:.0f} {y+38:.0f}Z" fill="{c}" stroke="#1F2350" stroke-width="2" stroke-linejoin="round"/>'
                     f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="3.5" fill="#fff" opacity=".85"/>')
    return "\n".join(parts)


def page(m):
    nama, sk, tag, (dk, br, lt), stickers = BULAN[m - 1]
    ndays = calendar.monthrange(YEAR, m)[1]
    first = calendar.weekday(YEAR, m, 1)
    cuti = {d for a, b, _ in CUTI.get(m, []) for d in range(a, b + 1)}
    m5 = set(range(29, ndays + 1))

    cells = ['<div class="cell"></div>'] * first
    for d in range(1, ndays + 1):
        wd = (first + d - 1) % 7
        cls = "cell"
        if d in m5:
            cls += " m5"
        elif d in cuti:
            cls += " cuti"
        elif wd >= 5:
            cls += " we"
        cells.append(f'<div class="{cls}"><span>{d}</span></div>')
    rows = (len(cells) + 6) // 7
    cells += ['<div class="cell"></div>'] * (rows * 7 - len(cells))

    hdr = "".join(f'<div class="hd hd{i}">{h}</div>' for i, h in enumerate(HARI))

    weeks = []
    for w in range(1, 5):
        a, b = 7 * (w - 1) + 1, 7 * w
        n = len([d for d in range(a, b + 1) if d in cuti])
        badge = f'<div class="badge">{n} hari cuti</div>' if n else ""
        weeks.append(f'<div class="wk wk{w}"><div class="num">{w}</div><b>Minggu {w}</b><small>{a} – {b} {sk}</small>{badge}</div>')
    if ndays >= 29:
        weeks.append(f'<div class="wk wk5"><div class="num">5</div><b>Minggu 5</b><small>29 – {ndays} {sk}</small><em>Rehat · tiada kelas</em></div>')
    else:
        weeks.append('<div class="wk none"><span>Bulan ini tiada<br>minggu ke-5 🎈</span></div>')

    cutibox = ""
    if m in CUTI:
        items = []
        for a, b, nm in CUTI[m]:
            ha, hb = HARI_PENUH[calendar.weekday(YEAR, m, a)], HARI_PENUH[calendar.weekday(YEAR, m, b)]
            tarikh = f"{a} {sk} ({ha})" if a == b else f"{a}–{b} {sk} ({ha}–{hb})"
            items.append(f'<div class="ci"><b>{tarikh}</b><span>{nm}</span></div>')
        cutibox = f'<div class="cutibox"><div class="ct">🎉 CUTI UMUM <small>(cuti berganti)</small></div><div class="cis">{"".join(items)}</div></div>'

    st = "".join(f'<div class="st st{i}">{e}</div>' for i, e in enumerate(stickers))
    avail = 1123 - 92 - 320 - 86 - 44 - 165 - (100 if m in CUTI else 0)
    cell_h = min(92, int(avail / rows) - 6)

    return f"""<!doctype html><html lang="ms"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@600;700;800;900&display=swap" rel="stylesheet">
<style>
:root{{--dk:{dk};--br:{br};--lt:{lt};--ink:#1F2350;--u:calc(100vw/794)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100vw;height:100vh;overflow:hidden}}
body{{font-family:'Nunito',sans-serif;color:var(--ink);background:radial-gradient(circle at 20% 15%,var(--br) 0,transparent 55%),radial-gradient(circle at 90% 95%,var(--br) 0,transparent 50%),linear-gradient(160deg,var(--dk),var(--br));position:relative}}
.page{{position:absolute;inset:0;width:794px;height:1123px}}
svg.bg{{position:absolute;inset:0}}
.rays{{position:absolute;left:-200px;top:-260px;width:900px;height:900px;background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.09) 0 8deg,transparent 8deg 16deg);border-radius:50%;-webkit-mask:radial-gradient(circle,#000 30%,transparent 70%)}}
.head{{position:absolute;left:44px;top:92px;right:44px}}
.pill{{display:inline-block;background:#FFD23F;color:var(--ink);font:800 13px 'Nunito';letter-spacing:2px;padding:6px 14px;border-radius:30px;border:2.5px solid var(--ink);box-shadow:3px 3px 0 var(--ink);transform:rotate(-3deg)}}
h1{{font-family:'Fredoka';font-weight:700;font-size:{82 if len(nama) <= 7 else 66}px;line-height:1;color:#fff;margin-top:12px;letter-spacing:1px;text-shadow:4px 4px 0 var(--ink),-1.5px -1.5px 0 var(--ink),1.5px -1.5px 0 var(--ink),-1.5px 1.5px 0 var(--ink),6px 7px 0 rgba(0,0,0,.18)}}
h1 .yr{{display:inline-block;background:#FFD23F;color:var(--ink);text-shadow:none;font-size:.55em;padding:4px 16px 2px;border-radius:18px;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);vertical-align:middle;transform:rotate(4deg);margin-left:6px}}
.tag{{display:inline-block;margin-top:16px;background:#fff;color:var(--dk);font:900 17px 'Nunito';padding:8px 20px;border-radius:12px;border:2.5px solid var(--ink);box-shadow:4px 4px 0 var(--ink)}}
.logo{{position:absolute;right:30px;top:78px;width:170px;height:170px;border-radius:50%;background:#fff;border:4px solid var(--ink);box-shadow:5px 6px 0 var(--ink);display:flex;align-items:center;justify-content:center}}
.logo img{{width:138px}}
.logo:before{{content:'';position:absolute;inset:-14px;border-radius:50%;border:3px dashed rgba(255,255,255,.8)}}
.st{{position:absolute;font-size:44px;filter:drop-shadow(0 0 0 #fff) drop-shadow(2px 3px 0 rgba(0,0,0,.25))}}
.st0{{right:200px;top:110px;transform:rotate(-12deg)}}
.st1{{right:16px;top:240px;transform:rotate(14deg);font-size:40px}}
.st2{{right:205px;top:205px;font-size:30px;transform:rotate(10deg)}}
.cal{{position:absolute;left:36px;right:36px;top:320px;background:#fff;border:4px solid var(--ink);border-radius:30px;box-shadow:8px 9px 0 var(--ink);padding:18px 20px 16px}}
.rings{{position:absolute;top:-22px;left:0;right:0;display:flex;justify-content:space-around;padding:0 70px}}
.rings i{{width:20px;height:40px;border-radius:12px;background:linear-gradient(#fff,#ddd);border:3.5px solid var(--ink)}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}}
.hd{{text-align:center;font:700 20px 'Fredoka';color:#fff;padding:5px 0;border-radius:12px;border:2.5px solid var(--ink)}}
.hd0{{background:#FF5D8F}}.hd1{{background:#FF8C42}}.hd2{{background:#FFC53D;color:var(--ink)}}.hd3{{background:#3BCEAC}}.hd4{{background:#4D96FF}}.hd5{{background:#B983FF}}.hd6{{background:#F15BB5}}
.cell{{height:{cell_h}px;display:flex;align-items:center;justify-content:center;border-radius:14px;background:var(--lt)}}
.cell:empty{{background:transparent;border:2px dashed #E5E7EB}}
.cell span{{font:600 27px 'Fredoka';color:var(--ink)}}
.cell.we span{{color:var(--dk)}}
.cell.cuti{{background:#FFD23F;border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);position:relative}}
.cell.cuti:after{{content:'★';position:absolute;top:1px;right:6px;font-size:14px;color:#E11D48}}
.cell.m5{{background:#FF4D3D;border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);position:relative;background-image:radial-gradient(circle at 20% 25%,#FFD23F 0 3px,transparent 3.5px),radial-gradient(circle at 80% 75%,#fff 0 2.5px,transparent 3px),radial-gradient(circle at 78% 20%,#7CF5D5 0 2.5px,transparent 3px)}}
.cell.m5 span{{color:#fff;font-weight:700}}
.lower{{position:absolute;left:36px;right:36px;top:{320 + 86 + rows*(cell_h+6) + 30}px}}
.lt{{font:700 21px 'Fredoka';color:#fff;text-shadow:2px 2px 0 var(--ink);margin-bottom:26px}}
.weeks{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;position:relative}}
.weeks:before{{content:'';position:absolute;left:30px;right:30px;top:50%;border-top:4px dashed rgba(255,255,255,.7)}}
.wk{{position:relative;background:#fff;border:3px solid var(--ink);border-radius:18px;box-shadow:4px 4px 0 var(--ink);text-align:center;padding:24px 4px 10px;min-height:98px}}
.wk .num{{position:absolute;top:-17px;left:50%;transform:translateX(-50%);width:34px;height:34px;border-radius:50%;border:3px solid var(--ink);font:700 18px/28px 'Fredoka';color:#fff}}
.wk1 .num{{background:#FF5D8F}}.wk2 .num{{background:#FF8C42}}.wk3 .num{{background:#3BCEAC}}.wk4 .num{{background:#4D96FF}}
.wk b{{display:block;font:700 17px 'Fredoka'}}
.wk small{{display:block;font:800 12px 'Nunito';color:#555;margin-top:2px}}
.badge{{display:inline-block;margin-top:6px;background:#FFD23F;border:2px solid var(--ink);border-radius:10px;font:900 10.5px 'Nunito';padding:2px 8px}}
.wk5{{background:#FF4D3D;color:#fff;transform:rotate(2deg)}}
.wk5 .num{{background:#FFD23F;color:var(--ink)}}
.wk5 small{{color:#fff}}
.wk5 em{{display:block;font:900 11px 'Nunito';font-style:normal;margin-top:4px;background:rgba(0,0,0,.18);border-radius:8px;padding:2px 4px}}
.wk.none{{background:var(--dk);border:3px dashed #fff;box-shadow:none;display:flex;align-items:center;justify-content:center;padding:8px;color:#fff;font:900 12px 'Nunito'}}
.cutibox{{margin-top:16px;background:#FFD23F;border:3px solid var(--ink);border-radius:18px;box-shadow:5px 5px 0 var(--ink);padding:10px 18px;position:relative}}
.ct{{font:700 16px 'Fredoka';letter-spacing:.5px}}
.ct small{{font:800 12px 'Nunito'}}
.cis{{display:grid;grid-template-columns:1fr 1fr;gap:2px 20px;margin-top:4px}}
.ci b{{display:block;font:900 14px 'Nunito'}}
.ci span{{font:700 13px 'Nunito'}}
.legend{{position:absolute;left:36px;right:36px;bottom:26px;display:flex;justify-content:center;gap:16px}}
.legend div{{background:#fff;border:2.5px solid var(--ink);border-radius:30px;padding:5px 14px 5px 8px;font:800 13px 'Nunito';display:flex;align-items:center;gap:8px;box-shadow:3px 3px 0 var(--ink)}}
.legend i{{width:18px;height:18px;border-radius:50%;border:2px solid var(--ink);display:inline-block}}
</style></head><body><div class="page">
<div class="rays"></div>
<svg class="bg" viewBox="0 0 794 1123" width="794" height="1123">{confetti(m * 97)}{bunting()}</svg>
<div class="head"><div class="pill">★ TAKWIM KELAS 2027 ★</div>
<h1>{nama} <span class="yr">2027</span></h1>
<div class="tag">{tag}</div></div>
<div class="logo"><img src="../logo.png"></div>{st}
<div class="cal"><div class="rings"><i></i><i></i><i></i><i></i></div>
<div class="grid">{hdr}{''.join(cells)}</div></div>
<div class="lower"><div class="lt">📖 Perjalanan bulan ini</div><div class="weeks">{''.join(weeks)}</div>{cutibox}</div>
<div class="legend"><div><i style="background:#FFD23F"></i>Cuti umum (cuti berganti)</div><div><i style="background:#FF4D3D"></i>Minggu ke-5: tiada kelas</div></div>
</div></body></html>"""


for m in range(1, 13):
    (OUT / f"{m:02d}-{BULAN[m-1][0].lower()}.html").write_text(page(m), encoding="utf-8")
print("ok")
