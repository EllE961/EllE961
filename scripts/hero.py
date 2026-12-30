"""Draw the header.

The name comes out of noise along a straight flow-matching path, x_t = (1 - t) noise + t name.
Below it is a loss landscape, and the points rolling down it follow real gradient descent with momentum.

Usage: python scripts/hero.py path/to/HankenGrotesk.woff2
"""
import base64
import io
import sys
from pathlib import Path

import numpy as np
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H = 840, 456
CELL, NAME, SIZE, BASE = 5, "Yahya Al Salmi", 112, 128
LINE = "I take things apart, then build them again from zero."
FRAMES, STEP, START = 24, 0.09, 0.4
HUES = ["#ff7a45", "#5aa2ff", "#33c48d", "#a79dff"]
INK, SOFT, BG = "#f4eee5", "#b9b1a7", "#0b0b0f"


# the name -------------------------------------------------------------------
def pil_font(weight):
    f = TTFont(sys.argv[1])
    f.flavor = None
    raw = io.BytesIO()
    f.save(raw)
    raw.seek(0)
    font = ImageFont.truetype(raw, SIZE)
    font.set_variation_by_axes([weight])
    return font


def web_font(text):
    f = TTFont(sys.argv[1])
    s = subset.Subsetter(subset.Options(layout_features=["kern"]))
    s.populate(text=text)
    s.subset(f)
    f.flavor = "woff2"
    raw = io.BytesIO()
    f.save(raw)
    return base64.b64encode(raw.getvalue()).decode()


def runs(mask):
    d = []
    for y, row in enumerate(mask):
        x = 0
        while x < len(row):
            n = 0
            while x + n < len(row) and row[x + n]:
                n += 1
            if n:
                d.append(f"M{x * CELL} {y * CELL}h{n * CELL}v{CELL}h-{n * CELL}z")
            x += n + 1
    return "".join(d)


def name_frames():
    h = 200 // CELL
    im = Image.new("L", (W, h * CELL))
    ImageDraw.Draw(im).text((W / 2, BASE), NAME, font=pil_font(800), fill=255, anchor="ms")
    x1 = np.asarray(im, float).reshape(h, CELL, W // CELL, CELL).mean((1, 3)) / 255
    rng = np.random.default_rng(961)
    noise, hue, turn = rng.normal(0, 1, x1.shape), rng.integers(0, 4, x1.shape), rng.random(x1.shape)
    yy, xx = np.mgrid[0:h, 0 : W // CELL]
    edge = np.clip(1.2 - np.hypot((xx / (W / CELL) - 0.5) / 0.52, (yy / h - 0.46) / 0.52) ** 3, 0, 1)
    out = []
    for i in range(FRAMES):
        t = i / (FRAMES - 1)
        u = t**1.5
        on = (1 - u) * noise * edge + u * (x1 * 2 - 0.5) > 0.6
        done = turn < t**2.2
        g = f'<path fill="{INK}" d="{runs(on & done)}"/>'
        g += "".join(f'<path fill="{c}" d="{runs(on & ~done & (hue == k))}"/>' for k, c in enumerate(HUES))
        begin, dur = (0, START) if i == 0 else (START + (i - 1) * STEP, STEP)
        if i == FRAMES - 1:
            dur = 0.35
        out.append(f'<g class="f" style="animation:f {dur}s {begin:.2f}s step-end backwards">{g}</g>')
    return "".join(out), START + (FRAMES - 1) * STEP


# the landscape --------------------------------------------------------------
BUMPS = [  # x, y, height, width
    (-2.7, 3.0, 2.5, 0.85), (2.6, 3.3, 2.9, 0.95), (0.1, 4.4, 1.7, 1.0), (-4.3, 0.9, 1.9, 0.95), (4.4, 0.8, 2.0, 1.0),
    (-1.7, 1.3, 0.9, 0.55), (1.7, 1.2, 0.8, 0.5), (0.2, -0.2, -1.5, 1.05), (-2.6, -2.4, 0.3, 0.9), (2.8, -2.5, 0.35, 0.9),
    (-6.2, 3.2, 1.7, 1.1), (6.3, 3.0, 1.8, 1.1),
]


def loss(x, y):
    z = 0.035 * (x**2 * 0.6 + (y + 0.2) ** 2)
    for a, b, h, w in BUMPS:
        z = z + h * np.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * w * w))
    return z + 0.05 * np.sin(2.3 * x + 0.7 * y) * np.cos(1.9 * y)


def project(x, y, z):
    depth = 9.2 + y
    return W / 2 + x * 1010 / depth, 198 + (3.5 - z) * 408 / depth


def descend(x, y, rate=0.05, keep=0.86, steps=240):
    p, v, path, e = np.array([x, y], float), np.zeros(2), [], 1e-3
    for _ in range(steps):
        path.append(p.copy())
        g = np.array([loss(p[0] + e, p[1]) - loss(p[0] - e, p[1]), loss(p[0], p[1] + e) - loss(p[0], p[1] - e)]) / (2 * e)
        v = keep * v - rate * g * 0.35
        p = p + v
    return np.array(path)


def landscape():
    rows, defs, n = [], [], 44
    ys = np.linspace(4.6, -3.7, n)
    for i, y in enumerate(ys):
        half = (9.2 + y) * 0.46
        x = np.linspace(-half, half, 121)
        z = loss(x, y)
        px, py = project(x, y, z)
        pts = " ".join(f"{a:.1f} {b:.1f}" for a, b in zip(px, py))
        lo, hi = project(0, y, -1.0)[1], project(0, y, 2.4)[1]
        near = i / (n - 1)
        defs.append(f'<linearGradient id="g{i}" href="#h" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{lo:.0f}" y2="{hi:.0f}"/>')
        rows.append(f'<path d="M{pts}V{H + 9}H{px[0]:.0f}z" fill="{BG}"/>'
                    f'<path d="M{pts}" fill="none" stroke="url(#g{i})" stroke-width="{0.7 + 0.9 * near:.2f}" opacity="{0.35 + 0.65 * near ** 0.6:.2f}"/>')
    return "".join(rows), "".join(defs)


def balls():
    out = []
    starts = [(-2.35, 2.5, "#ff7a45", 0), (2.2, 2.7, "#ffd166", 1.1), (3.75, 0.7, "#5aa2ff", 2.3), (-3.7, 0.6, "#a79dff", 3.2), (0.15, 3.6, "#33c48d", 4.2)]
    loop, run = 9, 0.62  # seconds, and the part of them spent rolling
    for k, (x, y, c, wait) in enumerate(starts):
        p = descend(x, y)
        px, py = project(p[:, 0], p[:, 1], loss(p[:, 0], p[:, 1]) + 0.03)
        s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(py)))])
        s /= s[-1]
        pick = np.linspace(0, len(p) - 1, 34).astype(int)
        times = ";".join(f"{v:.3f}" for v in np.linspace(0, run, 34)) + ";1"
        points = ";".join(f"{v:.3f}" for v in s[pick]) + ";1"
        dash = ";".join(f"{1 - v:.3f}" for v in s[pick]) + ";0"
        d = "M" + " ".join(f"{a:.1f} {b:.1f}" for a, b in zip(px[::3], py[::3]))
        t = f'dur="{loop}s" begin="{2.2 + wait}s" repeatCount="indefinite"'
        show = f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.03;0.8;0.92;1" {t}/>'
        out.append(
            f'<g opacity="0">{show}'
            f'<path id="p{k}" d="{d}" pathLength="1" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity=".85">'
            f'<animate attributeName="stroke-dashoffset" values="{dash}" keyTimes="{times}" {t}/></path>'
            f'<g><circle r="17" fill="url(#glow{k})"/><circle r="5" fill="#fff"/><circle r="5" fill="{c}" opacity=".45"/>'
            f'<animateMotion calcMode="linear" keyPoints="{points}" keyTimes="{times}" {t}><mpath href="#p{k}"/></animateMotion></g></g>'
        )
        out.append(f'<radialGradient id="glow{k}"><stop stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    return "".join(out)


def stars():
    rng = np.random.default_rng(7)
    out = []
    for _ in range(70):
        x, y, r = rng.uniform(10, W - 10), rng.uniform(8, 250), rng.uniform(0.4, 1.25)
        out.append(f'<circle class="s" cx="{x:.0f}" cy="{y:.0f}" r="{r:.2f}" style="animation-delay:-{rng.uniform(0, 5):.1f}s"/>')
    return "".join(out)


frames, end = name_frames()
rows, defs = landscape()
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{NAME}. {LINE}">
<style>
@font-face{{font-family:H;src:url(data:font/woff2;base64,{web_font(NAME + LINE)}) format("woff2");font-weight:100 900}}
text{{font-family:H,"Segoe UI",system-ui,sans-serif;text-anchor:middle}}
.name{{font-size:{SIZE}px;font-weight:800;fill:{INK};animation:in .4s {end:.2f}s both}}
.line{{font-size:25px;font-weight:500;fill:{SOFT};animation:in .8s {end + .3:.2f}s both}}
.f{{visibility:hidden}}
.s{{fill:#fff;opacity:.5;animation:tw 5s ease-in-out infinite}}
@keyframes f{{0%{{visibility:visible}}100%{{visibility:hidden}}}}
@keyframes in{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes tw{{50%{{opacity:.12}}}}
@media (prefers-reduced-motion:reduce){{.f{{display:none}}.name,.line,.s{{animation:none}}}}
</style>
<defs>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<linearGradient id="h"><stop stop-color="#2f6fe0"/><stop offset=".3" stop-color="#7a6ff0"/><stop offset=".55" stop-color="#d95926"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient>
<radialGradient id="sky" cx=".5" cy=".62" r=".62"><stop stop-color="#4a2216"/><stop offset=".45" stop-color="#1c1220"/><stop offset="1" stop-color="{BG}"/></radialGradient>
{defs}
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars()}
{rows}
{balls()}
{frames}
<text class="name" x="{W / 2}" y="{BASE}">{NAME}</text>
<text class="line" x="{W / 2}" y="174">{LINE}</text>
</g>
</svg>
"""
OUT.mkdir(exist_ok=True)
(OUT / "hero.svg").write_text(svg, encoding="utf-8")
print("hero.svg", len(svg) // 1024, "KB")
