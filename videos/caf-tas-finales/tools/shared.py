#!/usr/bin/env python3
"""Copy tools/fonts.css + tools/common.css into every scene, between /*@shared*/ and /*@/shared*/.
Scenes must carry their own styles (styles outside <template> are dropped), so the shared block is
inlined rather than linked. Edit the two .css files, then run: python3 tools/shared.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
block = (ROOT / "tools/fonts.css").read_text().rstrip() + "\n" + (ROOT / "tools/common.css").read_text().rstrip()
pat = re.compile(r"/\*@shared\*/.*?/\*@/shared\*/", re.S)
for f in sorted((ROOT / "compositions").glob("s*.html")):
    t = f.read_text()
    if "/*@shared*/" in t:
        f.write_text(pat.sub(lambda m: "/*@shared*/\n" + block + "\n    /*@/shared*/", t))
        print("shared styles ->", f.name)
