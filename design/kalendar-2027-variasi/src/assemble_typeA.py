#!/usr/bin/env python3
"""Place every page into the slots of the printer template calendar_blank_typeA.ai.

Template: 16 pages, trim 155 x 212 mm (439.37 x 600.945 pt), wire-o hole zone = top 12 mm,
safe area = 5 mm from left/right/bottom edges and 12 mm from the top.

Slot order (template page labels):
 1 Front Cover        -> cover (white margin)           9 Page 4 Front -> April
 2 Inside Front Cover -> ucapan          10 Page 4 Back  -> September
 3 Page 1 Front -> Januari               11 Page 5 Front -> Mei
 4 Page 1 Back  -> Disember              12 Page 5 Back  -> Ogos
 5 Page 2 Front -> Februari              13 Page 6 Front -> Jun
 6 Page 2 Back  -> November              14 Page 6 Back  -> Julai
 7 Page 3 Front -> Mac                   15 Inside Back Cover -> Catatan Penting
 8 Page 3 Back  -> Oktober               16 Back Cover   -> Catatan Penting (again)
"""
import io
from pathlib import Path
from PIL import Image, ImageFilter
from pypdf import PdfReader, PdfWriter, PageObject, Transformation

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "typeA"
W, H = 439.37, 600.945
MM = 300 / 25.4                     # px per mm at 300 dpi
PW, PH = round(155 * MM), round(212 * MM)

def fit_onto_blank(src_page):
    sw, sh = float(src_page.mediabox.width), float(src_page.mediabox.height)
    s = min(W / sw, H / sh)
    pg = PageObject.create_blank_page(width=W, height=H)
    pg.merge_transformed_page(src_page, Transformation().scale(s).translate((W - sw * s) / 2, (H - sh * s) / 2))
    return pg

def raster_page(png, blur_fill=False, white=False):
    """Fit the artwork inside the safe area below the hole zone (x 5-150 mm, y 12-207 mm)."""
    im = Image.open(png).convert("RGB")
    bx, by, bw, bh = 5 * MM, 12 * MM, 145 * MM, 195 * MM
    s = min(bw / im.width, bh / im.height)
    art = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if blur_fill:   # full-bleed artwork: fill the margin with a soft, blurred extension of itself
        k = max(PW / im.width, PH / im.height)
        bg = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        bg = bg.crop(((bg.width - PW) // 2, (bg.height - PH) // 2, (bg.width - PW) // 2 + PW, (bg.height - PH) // 2 + PH))
        canvas = bg.filter(ImageFilter.GaussianBlur(40))
        canvas = Image.blend(canvas, Image.new("RGB", canvas.size, "white"), .35)
    else:
        canvas = Image.new("RGB", (PW, PH), "white" if white else im.getpixel((3, 3)))
    canvas.paste(art, (round(bx + (bw - art.width) / 2), round(by + (bh - art.height) / 2)))
    canvas.save(T / "png" / ("slot-" + Path(png).name))
    buf = io.BytesIO(); canvas.save(buf, "PDF", resolution=300)
    return fit_onto_blank(PdfReader(buf).pages[0])

E = ROOT / "final" / "extra"
month_pdf = {int(p.name[:2]): PdfReader(str(p)).pages[0] for p in sorted((T / "pdf").glob("[01][0-9]-*.pdf"))}
assert len(month_pdf) == 12
slots = ([raster_page(E / "00-cover.png", white=True), raster_page(E / "00b-ucapan.png")]
         + [fit_onto_blank(month_pdf[m]) for m in [1, 12, 2, 11, 3, 10, 4, 9, 5, 8, 6, 7]]
         + [raster_page(E / "13-catatan.png"), raster_page(E / "13-catatan.png")])
w = PdfWriter()
for pg in slots: w.add_page(pg)
w.add_metadata({"/Title": "Minda Optima - Kalendar 2027 (calendar_blank_typeA)", "/Author": "Minda Optima"})
out = T / "Minda_Optima_Kalendar_2027_TypeA_Cetak.pdf"
with open(out, "wb") as fh: w.write(fh)
print(out.name, len(slots), "pages")

# proof copy: same pages with the template's guide layer drawn on top (NOT for printing)
tpl = PdfReader(str(ROOT / "assets" / "calendar_blank_typeA.ai"))
pr = PdfWriter()
for i, pg in enumerate(PdfReader(str(out)).pages):
    pg.merge_page(tpl.pages[i]); pr.add_page(pg)
with open(T / "PROOF_dengan_garis_panduan.pdf", "wb") as fh: pr.write(fh)
print("proof written")
