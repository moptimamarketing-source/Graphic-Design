#!/usr/bin/env python3
"""Side-by-side comparison sheet of the 5 January variations -> Perbandingan_5_Variasi_Januari.png"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
names = ["1 · Modern Premium", "2 · Cheerful & Colorful", "3 · Elegant Floral", "4 · 3D Educational", "5 · Creative Editorial"]
files = sorted((ROOT / "png").glob("v[1-5]-*_01-januari.png"))
assert len(files) == 5, files
W, H = 700, 989; pad = 50; top = 150
sheet = Image.new("RGB", (pad + 5 * (W + pad), top + H + 120), "#EEF0F4")
d = ImageDraw.Draw(sheet)
def font(sz, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p, sz)
        except OSError: pass
    return ImageFont.load_default()
d.text((pad, 46), "Minda Optima · Kalendar 2027 — 5 variasi reka bentuk (Januari)", fill="#13285C", font=font(44))
for i, (f, n) in enumerate(zip(files, names)):
    x = pad + i * (W + pad)
    im = Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS)
    sheet.paste(Image.new("RGB", (W + 4, H + 4), "#C9CED8"), (x - 2, top - 2)); sheet.paste(im, (x, top))
    d.text((x, top + H + 30), "VARIASI " + n, fill="#13285C", font=font(30))
out = ROOT / "Perbandingan_5_Variasi_Januari.png"; sheet.save(out); print(out.name, sheet.size)
