"""Pack the header pictures into an animated WebP. Every frame is stored whole, so nothing smears in the dark parts.

Usage: python scripts/hero_encode.py folder-with-pictures
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

files = sorted(Path(sys.argv[1]).glob("*.png"))
w, h = Image.open(files[0]).size
mask = Image.new("L", (w * 4, h * 4))
ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), round(w * 0.086), fill=255)
mask = mask.resize((w, h), Image.LANCZOS)
frames, waits = [], []
for k, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.putalpha(mask)
    wait = round((k + 1) * 1000 / 24) - round(k * 1000 / 24)
    if frames and im.tobytes() == frames[-1].tobytes():
        waits[-1] += wait
    else:
        frames.append(im)
        waits.append(wait)
out = Path(__file__).resolve().parent.parent / "assets" / "hero.webp"
frames[0].save(out, save_all=True, append_images=frames[1:], duration=waits, loop=0, quality=62, method=4, kmin=0, kmax=1, alpha_quality=80)
print(out.stat().st_size // 1024, "KB")
