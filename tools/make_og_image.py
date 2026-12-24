"""Social preview image (assets/img/og-image.png, 1200x630) used for every page's og:image.

Needs Pillow, fontTools, and brotli (to read the site's woff2 fonts). Uses tools/brand/logo.png
unless another logo PNG is given:  python tools/make_og_image.py [path/to/logo.png]
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TMP = Path("/tmp/og-fonts"); TMP.mkdir(exist_ok=True)
for f in ("bangers-latin-400-normal", "atkinson-hyperlegible-next-latin-700-normal"):
    t = TTFont(ROOT / f"assets/fonts/{f}.woff2"); t.flavor = None; t.save(TMP / f"{f}.ttf")
bang = lambda s: ImageFont.truetype(str(TMP / "bangers-latin-400-normal.ttf"), s)
bold = lambda s: ImageFont.truetype(str(TMP / "atkinson-hyperlegible-next-latin-700-normal.ttf"), s)

W, H = 1200, 630
img = Image.new("RGB", (W, H), "#FF4FA3")
d = ImageDraw.Draw(img)
for y in range(0, H, 14):
    for x in range(0, W, 14):
        d.ellipse([x + 5, y + 5, x + 8, y + 8], fill="#E0408D")
st = Image.new("RGBA", (520, 62), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
sd.rectangle([6, 6, 519, 61], fill="#141414"); sd.rectangle([0, 0, 512, 54], fill="#FFD83B", outline="#141414", width=4)
sd.text((22, 12), "A COURSE FOR THERAPISTS", font=bold(26), fill="#141414")
st = st.rotate(2, expand=True, resample=Image.BICUBIC); img.paste(st, (64, 60), st)
for txt, y in (("BEYOND", 140), ("ACCEPTANCE", 268)):
    d.text((72, y + 8), txt, font=bang(150), fill="#141414")
    d.text((64, y), txt, font=bang(150), fill="#FFF8E7", stroke_width=7, stroke_fill="#141414")
d.text((66, 440), "A clinical guide to affirming care for transgender", font=bold(34), fill="#141414")
d.text((66, 484), "and nonbinary clients, in 22 self-paced modules.", font=bold(34), fill="#141414")
d.text((66, 556), "gender.creativemodecounseling.com", font=bold(26), fill="#141414")
logo = Image.open(sys.argv[1] if len(sys.argv) > 1 else ROOT / "tools/brand/logo.png").convert("RGBA")
lw = 380; logo = logo.resize((lw, round(logo.size[1] * lw / logo.size[0])), Image.LANCZOS)
img.paste(logo, (W - lw - 44, 30), logo)
d.rectangle([0, 0, W - 1, H - 1], outline="#141414", width=10)
img.save(ROOT / "assets/img/og-image.png", optimize=True)
print("wrote assets/img/og-image.png")
