#!/usr/bin/env python3
"""Build the 12 month pages for the printer template calendar_blank_typeA.ai
(trim 155 x 212 mm = 439.37 x 600.945 pt; wire-o holes in the top 12 mm; safe area 5 mm sides/bottom).

Layout is the chosen v6 design, re-flowed (not just scaled) for the new page:
  page = 794 x 1086 CSS px  (794 px == 155 mm, so 1 px = 0.553 pt)
  top padding clears the hole zone; small type is enlarged for the smaller trim.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import common
PT = 439.37 / 794                       # pt per CSS px
H = round(600.945 / PT)                 # 1086
common.PAGE.update(w=794, h=H, page_css="size:155mm 212mm;margin:0", extra_css="""
.page{padding:76px 40px 38px}
.eyebrow{font-size:13px}.tag{font-size:19px}
.wd div{font-size:13px}.c .n{font-size:25px}.c .lab{font-size:11px;letter-spacing:.3px}
.sec{font-size:13px}.wk b{font-size:15px}.wk small{font-size:14px}.wk .badge{font-size:11.5px;white-space:nowrap;padding:2px 8px}
.notes .t{font-size:13px}.notes .t span{font-size:13px}.notes b{font-size:15px}.notes .it span{font-size:14px}
.foot{font-size:13px}.wk.none{font-size:14px}
""")
import v6_modern_edukasi as v6
v6.DY = 76 - 56
out = common.ROOT / "typeA" / "html"; out.mkdir(parents=True, exist_ok=True)
for mo in common.DATA["months"]:
    f = out / f"{mo['m']:02d}-{mo['name'].lower()}.html"
    f.write_text(v6.page(mo).replace('src="../assets/', 'src="../../assets/'), encoding="utf-8")
    print("built", f.name)
