#!/usr/bin/env python3
"""Prepare the photos supplied by the user (img1-img9) (no other images are allowed in this film).

Put the originals in source/ as img1.jpg … img8.jpg (.jpeg / .png / .webp also work), then:

  python3 tools/images.py

Writes, for each N:
  assets/images/imgN.jpg      the card photo (long side 1800 px)
  assets/images/imgN-bg.jpg   1080x1920 cover crop, blurred (radius 38) and darkened to 42 %:
                              the background copy behind the card (baked here, not a CSS filter)

A missing original gets a clearly labelled grey PLACEHOLDER slot (no generated imagery), so the
film can be built and reviewed before the photos arrive.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "source", ROOT / "assets/images"
OUT.mkdir(parents=True, exist_ok=True)

DESC = {
    1: "Wydad players on the pitch at Rades, 2019",
    2: "Esperance players celebrating with the Champions League trophy",
    3: "Senegal coach Pape Thiaw with his players",
    4: "TV frame of the walk-off in the Rabat final",
    5: "Sadio Mane with staff on the pitch",
    6: "Brahim Diaz's penalty saved by Mendy",
    7: "The CAS sign in Lausanne",
    8: "Senegal celebrating with the AFCON trophy",
    9: "Wydad president speaking to the press after the match",
}
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def find_source(n):
    for ext in (".jpg", ".jpeg", ".png", ".webp", ".JPG", ".JPEG", ".PNG", ".WEBP"):
        p = SRC / f"img{n}{ext}"
        if p.exists():
            return p
    return None


def placeholder(n):
    w, h = 1800, 1100
    im = Image.new("RGB", (w, h), (38, 46, 64))
    d = ImageDraw.Draw(im)
    for x in range(-h, w, 46):  # diagonal hatch so it can never pass for a photo
        d.line([(x, h), (x + h, 0)], fill=(44, 53, 73), width=14)
    for i in range(0, w, 60):
        d.line([(i, 24), (i + 30, 24)], fill=(120, 132, 156), width=6)
        d.line([(i, h - 24), (i + 30, h - 24)], fill=(120, 132, 156), width=6)
    for j in range(0, h, 60):
        d.line([(24, j), (24, j + 30)], fill=(120, 132, 156), width=6)
        d.line([(w - 24, j), (w - 24, j + 30)], fill=(120, 132, 156), width=6)
    big, small = ImageFont.truetype(FONT_B, 190), ImageFont.truetype(FONT_R, 62)
    d.text((w / 2, h / 2 - 90), f"IMAGE {n}", font=big, fill=(200, 208, 222), anchor="mm")
    d.text((w / 2, h / 2 + 90), DESC[n], font=small, fill=(160, 170, 190), anchor="mm")
    d.text((w / 2, h / 2 + 175), "placeholder - drop your photo in source/", font=small, fill=(120, 130, 150), anchor="mm")
    return im


def background(im):
    bg = ImageOps.fit(im, (1080, 1920), Image.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(38))
    return ImageEnhance.Brightness(bg).enhance(0.42)


for n in range(1, 10):
    src = find_source(n)
    if src:
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        w0 = im.width
        if im.width < 1400:  # small web photo: Lanczos up to 1400 px wide + light sharpening (the browser would upscale bilinear)
            im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
            im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=55, threshold=2))
        im.thumbnail((1800, 1800), Image.LANCZOS)
        kind = f"photo {src.name}" + (f" (upscaled from {w0} px: soft)" if w0 < 900 else "")
    else:
        im = placeholder(n)
        kind = "PLACEHOLDER"
    im.save(OUT / f"img{n}.jpg", quality=90)
    background(im).save(OUT / f"img{n}-bg.jpg", quality=82)
    print(f"img{n}: {kind} ({im.width}x{im.height})")
