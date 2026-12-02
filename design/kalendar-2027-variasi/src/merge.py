#!/usr/bin/env python3
"""Merge the chosen variation's 12 month PDFs -> final/Minda_Optima_Kalendar_2027_Redesign.pdf"""
import sys
from pathlib import Path
from pypdf import PdfWriter, PdfReader
ROOT = Path(__file__).resolve().parent.parent
v = sys.argv[1] if len(sys.argv) > 1 else "v6"
parts = sorted((ROOT / "pdf").glob(f"{v}-*.pdf"))
assert len(parts) == 12, f"expected 12, found {len(parts)}"
w = PdfWriter()
for p in parts:
    r = PdfReader(str(p)); assert len(r.pages) == 1; w.add_page(r.pages[0])
w.add_metadata({"/Title": "Minda Optima - Kalendar 2027", "/Author": "Minda Optima"})
out = ROOT / "final" / "Minda_Optima_Kalendar_2027_Redesign.pdf"; out.parent.mkdir(exist_ok=True)
with open(out, "wb") as fh: w.write(fh)
print(out.relative_to(ROOT), len(parts), "pages")
