"""Make the project cards from the recordings in each repository.

Usage: python scripts/cards.py path/to/HankenGrotesk.woff2 folder-with-recordings [name ...]
"""
import io
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageColor, ImageDraw, ImageFile, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets"
SRC = Path(sys.argv[2])
INK, SOFT, BG = "#f4eee5", "#b9b1a7", "#111116"
BIG, SMALL = (800, 460, 170), (520, 300, 186)
EMBER, BLUE, GREEN, PURPLE = "#ff7a45", "#5aa2ff", "#33c48d", "#a79dff"

# name: size, colour, headline, text, source, (x, y, w, h) to keep, parts in seconds, speed, frames a second, colours
CARDS = {
    "kneepoint": (BIG, EMBER, "kneepoint", "Draw a web system, send it traffic, then break it and see what really caused the failure.",
                  "kneepoint-trailer.gif", (10, 0, 939, 540), [(0.6, 9.6), (13.4, 16.4)], 1.7, 12, 128),
    "netloom": (BIG, GREEN, "netloom", "An airport network in 3D. Follow a packet through it, then take any part away.",
                "netloom-airport.gif", (206, 98, 640, 368), [(2.0, 14.0)], 1.7, 12, 128),
    "notewitness": (BIG, BLUE, "notewitness", "Names a song from a few seconds of it, even in a noisy room, and shows its evidence.",
                    "notewitness-listen.gif", (12, 40, 696, 400), [(0.2, 8.6)], 1.3, 12, 128),
    "keywarren": (BIG, EMBER, "keywarren", "A company network as an island. See who could take it over, and repair it with server consoles.",
                  "keywarren-week.gif", (322, 58, 678, 390), [(0, 16)], 1.7, 12, 128),
    "bushra": (BIG, PURPLE, "bushra", "Certificates for Quran students in 14 designs, every one of them drawn in code.",
               "bushra-hero.png", None, None, 1, 10, 128),
    "forge-llm": (SMALL, EMBER, "590 tokens a second", "forge-llm, a language model written from the tokenizer up",
                  "forge-llm-race.gif", (0, 88, 780, 450), [(0, 8.7)], 1.2, 8, 64),
    "zero-four": (SMALL, BLUE, "98.1% perfect moves", "zero-four, Connect Four learned only by playing itself",
                  "zero-four-play.gif", (105, 92, 624, 360), [(2, 66)], 8, 10, 96),
    "lumen-diffusion": (SMALL, PURPLE, "Pictures out of noise", "lumen-diffusion, an image model trained from nothing",
                        "lumen-diffusion-hero.gif", (0, 0, 693, 400), [(0, 5.3)], 1, 8, 160),
    "sift-rag": (SMALL, GREEN, "Answers with sources", "sift-rag, a search engine that points at the exact words",
                 "sift-rag-tour.gif", (60, 70, 790, 456), [(18.4, 21.9)], 0.6, 8, 96),
    "compass-recsys": (SMALL, EMBER, "3,706 films, 10.6 ms", "compass-recsys, film picks that explain themselves",
                       "compass-recsys-tour.gif", (110, 70, 710, 410), [(17.6, 20.5)], 0.5, 8, 96),
    "council": (SMALL, BLUE, "Three agents", "council, where a verifier sends weak answers back",
                "council-scaling.png", (10, 0, 1140, 658), None, 1, 10, 64),
    "hexis": (BIG, EMBER, "Hexis", "A code editor that draws your repository as a honeycomb. Every file is a cell.",
              "Hexis-tour.gif", (0, 0, 1200, 690), [(0, 9.8)], 1.3, 8, 128),
    "ghidra": (BIG, GREEN, "ghidra-decompile-all", "Turns a whole program back into one searchable C file.",
               "ghidra-decompile-all-demo.png", (0, 20, 1500, 862), None, 1, 10, 64),
}


def font(size, weight):
    f = TTFont(sys.argv[1])
    f.flavor = None
    raw = io.BytesIO()
    f.save(raw)
    raw.seek(0)
    out = ImageFont.truetype(raw, size)
    out.set_variation_by_axes([weight])
    return out


def wrap(draw, text, face, width):
    lines, line = [], ""
    for word in text.split():
        if draw.textlength(f"{line} {word}".strip(), font=face) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line]


def clip(src, box, parts, speed, fps, w, h, light=""):
    """Frames of a recording, cropped, cut together and sped up."""
    x, y, cw, ch = box
    cuts = "+".join(f"between(t,{a},{b})" for a, b in parts)
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-threads", "2", "-i", str(src), "-vf",
         f"fps=25,select='{cuts}',setpts=N/25/{speed}/TB,fps={fps},crop={cw}:{ch}:{x}:{y},scale={w}:{h}:flags=lanczos{light}",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3))


def wall(src, w, h):
    """Four certificates at a time, one of them changing every half second."""
    im = Image.open(src).convert("RGB")
    tw, th = im.width / 7, im.height / 2
    tiles = [im.crop((round(c * tw) + 14, round(r * th) + 12, round((c + 1) * tw) - 14, round((r + 1) * th) - 12)).resize((w // 2 - 15, h // 2 - 15), Image.LANCZOS)
             for r in range(2) for c in range(7)]
    show, frames, page = [0, 8, 3, 12], [], Image.new("RGB", (w, h), "#0b0b0f")
    spot = lambda k: (10 + (k % 2) * (w // 2 - 5), 10 + (k // 2) * (h // 2 - 5))
    for k in range(4):
        page.paste(tiles[show[k]], spot(k))
    order = [(0, 5), (3, 1), (1, 10), (2, 13), (0, 7), (3, 4), (1, 2), (2, 9), (0, 0), (3, 12), (1, 8), (2, 3)]
    for k, new in order:
        frames += [np.asarray(page)] * 4
        old = page.crop((*spot(k), spot(k)[0] + w // 2 - 15, spot(k)[1] + h // 2 - 15))
        for a in (0.35, 0.7, 1):
            page.paste(Image.blend(old, tiles[new], a), spot(k))
            frames.append(np.asarray(page))
    return frames


def reveal(src, box, w, h, down):
    """A still picture that is written out line by line, or drawn from left to right."""
    x, y, cw, ch = box
    im = np.asarray(Image.open(src).convert("RGB").crop((x, y, x + cw, y + ch)).resize((w, h), Image.LANCZOS))
    frames, n = [], 28
    for i in range(1, n + 1):
        f = im.copy()
        if down:
            f[int(h * i / n):, 16:-16] = im[h // 2, w - 24]
        else:
            f[8 : int(h * 0.86), int(w * (0.12 + 0.88 * i / n)) :] = im[h // 2, w - 6]
        frames.append(f)
    return [im] * 30 + frames


def save(out, frames, mask, fps, colors):
    """A GIF that only stores what changed. Colours that drift a little are left alone until they matter."""
    look = np.concatenate([f[::3, ::3].reshape(-1, 3) for f in frames[:: max(1, len(frames) // 12)]] + [frames[0][-150:].reshape(-1, 3)])
    side = int(len(look) ** 0.5)
    pal = Image.fromarray(look[: side * side].reshape(side, side, 3)).quantize(colors, Image.MEDIANCUT, kmeans=1)
    table = np.array(pal.getpalette()[: colors * 3], np.uint8).reshape(-1, 3)
    clear = len(table)
    shown, pages, waits = None, [], []
    for f in frames:
        new = np.asarray(Image.fromarray(f).quantize(palette=pal, dither=Image.Dither.NONE))
        if shown is None:
            shown = new.copy()
            page = np.where(mask, new, clear)
        else:
            off = np.abs(f.astype(np.int16) - table[shown]).max(2)
            near = np.abs(f.astype(np.int16) - table[new]).max(2)
            change = mask & (new != shown) & (off > near + 2)
            if not change.any():
                waits[-1] += 1
                continue
            shown[change] = new[change]
            page = np.where(change, new, clear)
        pages.append(page.astype(np.uint8))
        waits.append(1)
    flat = table.tobytes() + b"\0\0\0"
    bits = max(1, int(np.ceil(np.log2(clear + 1))) - 1)
    flat += bytes(3 * 2 ** (bits + 1) - len(flat))
    hh, ww = mask.shape
    le = lambda v: int(v).to_bytes(2, "little")
    data = b"GIF89a" + le(ww) + le(hh) + bytes([0xF0 | bits, 0, 0]) + flat + b"\x21\xff\x0bNETSCAPE2.0\x03\x01\0\0\0"
    for page, wait in zip(pages, waits):
        ys, xs = np.where((page != clear).any(1))[0], np.where((page != clear).any(0))[0]
        part = page[ys[0] : ys[-1] + 1, xs[0] : xs[-1] + 1]
        data += b"\x21\xf9\x04\x05" + le(round(100 * wait / fps)) + bytes([clear, 0])
        data += b"\x2c" + le(xs[0]) + le(ys[0]) + le(part.shape[1]) + le(part.shape[0]) + b"\0" + pack(part, bits + 1)
    out.write_bytes(data + b"\x3b")


def pack(part, bits):
    """GIF's LZW, done by Pillow on one picture and lifted out of its file."""
    im = Image.fromarray(part, "P")
    im.putpalette(bytes(3 * 2**bits))
    raw = io.BytesIO()
    im.encoderinfo = {}
    raw.write(bytes([max(bits, 2)]))
    im.encoderconfig = (max(bits, 2), False)
    ImageFile._save(im, raw, [ImageFile._Tile("gif", (0, 0) + im.size, 0, "P")])
    raw.write(b"\0")
    return raw.getvalue()


def make(name):
    (w, h, foot), color, head, text, src, box, parts, speed, fps, colors = CARDS[name]
    if name == "bushra":
        frames = wall(SRC / src, w, h)
    elif parts:
        # the two star maps are too dim at this size
        light = ",colorlevels=rimin=0.05:gimin=0.05:bimin=0.05:rimax=0.5:gimax=0.5:bimax=0.5" if name in ("sift-rag", "compass-recsys") else ""
        frames = clip(SRC / src, box, parts, speed, fps, w, h, light)
        frames += [frames[-1]] * fps
    else:
        frames = reveal(SRC / src, box, w, h, name == "ghidra")
    big = w == 800
    full = h + foot
    card = Image.new("RGBA", (w, full), BG)
    d = ImageDraw.Draw(card)
    d.rectangle((0, h, w, h + 5), fill=color)
    pad = 32 if big else 26
    d.text((pad, h + (26 if big else 24)), head, font=font(44 if big else 42, 800), fill=INK)
    body = font(29 if big else 28, 500)
    for i, line in enumerate(wrap(d, text, body, w - 2 * pad)):
        d.text((pad, h + (86 if big else 86) + i * 36), line, font=body, fill=SOFT)
    mask = Image.new("L", (w * 4, full * 4))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 4 - 1, full * 4 - 1), 28 * 4, fill=255)
    mask = np.asarray(mask.resize((w, full), Image.LANCZOS)) > 127
    inner = Image.new("L", (w * 4, full * 4))
    ImageDraw.Draw(inner).rounded_rectangle((8, 8, w * 4 - 9, full * 4 - 9), 26 * 4, fill=255)
    ring = mask & (np.asarray(inner.resize((w, full), Image.LANCZOS)) < 128)
    base = np.asarray(card.convert("RGB")).copy()
    whole = []
    for f in frames:
        base[:h] = f
        base[h : h + 5] = ImageColor.getrgb(color)
        base[ring] = (52, 50, 58)
        whole.append(base.copy())
    out = OUT / f"card-{name}.gif"
    save(out, whole, mask, fps, colors)
    return f"{out.name}: {len(frames) / fps:.1f} s, {out.stat().st_size // 1024} KB"


with ThreadPoolExecutor(3) as pool:
    for line in pool.map(make, sys.argv[3:] or CARDS):
        print(line, flush=True)
