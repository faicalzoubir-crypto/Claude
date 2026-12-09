#!/usr/bin/env python3
"""Put the @font-face block at the top of every composition template (the linter and the renderer
read fonts per composition)."""
from pathlib import Path
FF = """  <style>
    @font-face { font-family: "Plex Arabic"; src: url("assets/fonts/IBMPlexSansArabic-Regular.ttf"); font-weight: 400; }
    @font-face { font-family: "Plex Arabic"; src: url("assets/fonts/IBMPlexSansArabic-SemiBold.ttf"); font-weight: 600; }
    @font-face { font-family: "Plex Arabic"; src: url("assets/fonts/IBMPlexSansArabic-Bold.ttf"); font-weight: 700; }
    @font-face { font-family: "Space Grotesk"; src: url("assets/fonts/space-grotesk-latin-500-normal.woff2"); font-weight: 500; }
    @font-face { font-family: "Space Grotesk"; src: url("assets/fonts/space-grotesk-latin-700-normal.woff2"); font-weight: 700; }
  </style>
"""
for p in sorted(Path(__file__).resolve().parent.parent.glob("compositions/*.html")):
    s = p.read_text()
    if "@font-face" in s:
        continue
    p.write_text(s.replace("<template>\n", "<template>\n" + FF, 1))
    print("font-face ->", p.name)
