#!/usr/bin/env python3
"""Put the finished pages INTO the printer's Illustrator file calendar_blank_typeA.ai.

For each of the 16 artboards:
  * the finished page (typeA/Minda_Optima_Kalendar_2027_TypeA_Cetak.pdf, same size) is placed as a
    vector Form XObject inside the template's own "artwork" layer (OCG MC0);
  * the template's "guideline" layer (MC1: trim, safe area, hole marks, slot labels) is kept untouched
    and flagged NOT to print;
  * Illustrator's private data (/PieceInfo) is removed, otherwise Illustrator would re-open the old
    blank template and ignore the new artwork.
Output: typeA/calendar_blank_typeA_MindaOptima2027.ai
"""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject,
                           NameObject)

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "assets" / "calendar_blank_typeA.ai"
ART = ROOT / "typeA" / "Minda_Optima_Kalendar_2027_TypeA_Cetak.pdf"
OUT = ROOT / "typeA" / "calendar_blank_typeA_MindaOptima2027.ai"

w = PdfWriter(clone_from=str(TPL))
art = PdfReader(str(ART))
assert len(art.pages) == len(w.pages) == 16
HEAD = b"/OC /MC0 BDC \nEMC \n"

for i, (tp, ap) in enumerate(zip(w.pages, art.pages)):
    W, H = float(tp.mediabox.width), float(tp.mediabox.height)
    assert abs(float(ap.mediabox.width) - W) < .01 and abs(float(ap.mediabox.height) - H) < .01
    form = DecodedStreamObject()
    form.set_data(ap.get_contents().get_data())
    form.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                 NameObject("/BBox"): ArrayObject([FloatObject(0), FloatObject(0), FloatObject(W), FloatObject(H)]),
                 NameObject("/Resources"): ap["/Resources"].clone(w)})
    ref = w._add_object(form.flate_encode())
    res = tp["/Resources"]
    xo = res.get("/XObject")
    if xo is None:
        xo = DictionaryObject(); res[NameObject("/XObject")] = xo
    else:
        xo = xo.get_object()
    xo[NameObject("/MOArt")] = ref
    old = tp.get_contents().get_data()
    assert old.startswith(HEAD), f"artboard {i+1}: unexpected layer structure"
    new = DecodedStreamObject()
    new.set_data(b"/OC /MC0 BDC \nq /MOArt Do Q\nEMC \n" + old[len(HEAD):])
    tp[NameObject("/Contents")] = w._add_object(new.flate_encode())
    for k in ("/PieceInfo", "/LastModified"):
        if k in tp: del tp[k]

# guideline layer: visible on screen, never printed
ocp = w._root_object["/OCProperties"]
guide = [g for g in ocp["/OCGs"] if g.get_object()["/Name"] == "guideline"][0]
g = guide.get_object()
g[NameObject("/Usage")] = DictionaryObject({
    NameObject("/Print"): DictionaryObject({NameObject("/PrintState"): NameObject("/OFF")}),
    NameObject("/View"): DictionaryObject({NameObject("/ViewState"): NameObject("/ON")})})
d = ocp["/D"]
d[NameObject("/AS")] = ArrayObject([DictionaryObject({
    NameObject("/Event"): NameObject("/Print"),
    NameObject("/OCGs"): ArrayObject(list(ocp["/OCGs"])),
    NameObject("/Category"): ArrayObject([NameObject("/Print")])})])
w.add_metadata({"/Title": "calendar_blank_typeA - Minda Optima Kalendar 2027"})
# drop Illustrator's old private-data objects (they describe the BLANK template)
from pypdf.generic import NullObject, IndirectObject
for idx, obj in enumerate(w._objects):
    if isinstance(obj, DictionaryObject) and any(str(k).startswith(("/AIPrivateData", "/AIMetaData")) for k in obj):
        for k, v in list(obj.items()):
            if isinstance(v, IndirectObject):
                w._objects[v.idnum - 1] = NullObject()
        w._objects[idx] = NullObject()
with open(OUT, "wb") as fh:
    w.write(fh)
print(OUT.name, len(w.pages), "artboards")
