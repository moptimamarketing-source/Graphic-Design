#!/usr/bin/env python3
"""Build HTML for the variations.

    python3 src/build.py                 # January, all 5 variations (selection stage)
    python3 src/build.py --var 3 --all   # chosen variation, all 12 months
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import v1_modern_premium, v2_cheerful, v3_floral, v4_3d_educational, v5_editorial, v6_modern_edukasi  # noqa: E402
from common import ROOT, DATA, month  # noqa: E402

VARS = {1: ("modern-premium", v1_modern_premium), 2: ("cheerful-colorful", v2_cheerful),
        3: ("elegant-floral", v3_floral), 4: ("3d-educational", v4_3d_educational),
        5: ("creative-editorial", v5_editorial), 6: ("modern-edukasi", v6_modern_edukasi)}

ap = argparse.ArgumentParser()
ap.add_argument("--var", type=int, nargs="*", default=list(VARS))
ap.add_argument("--all", action="store_true", help="all 12 months instead of January only")
a = ap.parse_args()
out = ROOT / "html"; out.mkdir(exist_ok=True)
months = [m["m"] for m in DATA["months"]] if a.all else [1]
for v in a.var:
    slug, mod = VARS[v]
    for m in months:
        mo = month(m)
        f = out / f"v{v}-{slug}_{m:02d}-{mo['name'].lower()}.html"
        f.write_text(mod.page(mo), encoding="utf-8")
        print("built", f.name)
