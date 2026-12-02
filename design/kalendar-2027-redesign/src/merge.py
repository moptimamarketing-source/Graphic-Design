#!/usr/bin/env python3
"""Merge pdf/01..12 into the final 12-page PDF (January -> December)."""
from pathlib import Path
from pypdf import PdfWriter, PdfReader
ROOT = Path(__file__).resolve().parent.parent
parts = sorted((ROOT / "pdf").glob("[01][0-9]-*.pdf"))
assert len(parts) == 12, f"expected 12 month PDFs, found {len(parts)}"
w = PdfWriter()
for p in parts:
    r = PdfReader(str(p)); assert len(r.pages) == 1, f"{p.name}: {len(r.pages)} pages"
    w.add_page(r.pages[0])
w.add_metadata({"/Title": "Minda Optima - Kalendar 2027", "/Author": "Minda Optima"})
out = ROOT / "Minda_Optima_Kalendar_2027_Redesign.pdf"
with open(out, "wb") as fh: w.write(fh)
print("merged", out.name, len(parts), "pages")
