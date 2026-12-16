"""Build every logo and icon size the site uses from the two masters in tools/brand/.

logo.png is the full Creative Mode Counseling logo (footer, link preview).
icon.png is the block brain (header, favicon, home screen icon).

Needs Pillow:  python tools/make_brand_images.py
Then run:      python tools/make_og_image.py
After changing the art, raise the ?v= number on the image links in templates/base.html,
because browsers hold on to old favicons.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets/img"


def master(name):
    """Load a master, clean up near-0 and near-255 alpha, and trim the empty edge."""
    im = Image.open(ROOT / "tools/brand" / name).convert("RGBA")
    im.putalpha(im.getchannel("A").point(lambda a: 0 if a < 8 else 255 if a > 247 else a))
    return im.crop(im.getchannel("A").getbbox())


def square(im, size, pad=0.0, bg=(0, 0, 0, 0)):
    inner = size * (1 - 2 * pad)
    k = inner / max(im.size)
    s = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), bg)
    out.alpha_composite(s, ((size - s.width) // 2, (size - s.height) // 2))
    return out


logo, icon = master("logo.png"), master("icon.png")
for w in (240, 480):
    logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS).save(
        IMG / f"creative-mode-{w}.webp", quality=88, method=6)
for s in (48, 96, 144):
    square(icon, s).save(IMG / f"logo-{s}.png", optimize=True)
for s in (32, 192):
    square(icon, s).save(IMG / f"favicon-{s}.png", optimize=True)
square(icon, 180, 0.08, "#FFF8E7").convert("RGB").save(IMG / "apple-touch-icon.png", optimize=True)
square(icon, 48).save(IMG / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)],
                      append_images=[square(icon, 16), square(icon, 32)])
for f in sorted(IMG.iterdir()):
    print(f.name, Image.open(f).size, f.stat().st_size)
