#!/usr/bin/env python3
"""Assemble the full calendar: cover + ucapan + 12 months (vector) + catatan penting.
Outputs two files in final/:
  Minda_Optima_Kalendar_2027_Lengkap.pdf          (cover, ucapan, Jan..Dis, catatan)
  Minda_Optima_Kalendar_2027_Cetak_Selang-Seli.pdf (cover, ucapan, Jan, Dis, Feb, Nov, ... Jun, Jul, catatan)
"""
import io
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter
ROOT = Path(__file__).resolve().parent.parent
F = ROOT / "final"

def img_page(png):
    im = Image.open(png).convert("RGB")
    buf = io.BytesIO(); im.save(buf, "PDF", resolution=im.width / (595.28 / 72))  # exactly A4 width
    return PdfReader(buf).pages[0]

months = {int(p.name.split("_")[1][:2]): PdfReader(str(p)).pages[0] for p in sorted((ROOT / "pdf").glob("v6-*.pdf"))}
assert len(months) == 12
cover, ucapan, catatan = (img_page(F / "extra" / n) for n in ["00-cover.png", "00b-ucapan.png", "13-catatan.png"])

def write(name, order):
    w = PdfWriter()
    for pg in [cover, ucapan] + [months[m] for m in order] + [catatan]:
        w.add_page(pg)
    w.add_metadata({"/Title": "Minda Optima - Kalendar 2027", "/Author": "Minda Optima"})
    with open(F / name, "wb") as fh: w.write(fh)
    print(name, len(w.pages), "pages")

write("Minda_Optima_Kalendar_2027_Lengkap.pdf", list(range(1, 13)))
write("Minda_Optima_Kalendar_2027_Cetak_Selang-Seli.pdf", [1, 12, 2, 11, 3, 10, 4, 9, 5, 8, 6, 7])
