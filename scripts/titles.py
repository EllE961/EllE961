"""Draw the section titles, one per theme, each with a point settling along a loss curve.

Usage: python scripts/titles.py path/to/HankenGrotesk.woff2
"""
import base64
import io
import sys
from pathlib import Path

import numpy as np
from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent.parent / "assets"
TITLES = {"open": ("Open one in your browser", "#d95926"), "move": ("Your move", "#3987e5"), "scratch": ("Built from scratch", "#9085e9"),
          "tools": ("Tools", "#199e70"), "rest": ("Everything else", "#d95926")}
W, H = 840, 74

for key, (text, color) in TITLES.items():
    f = TTFont(sys.argv[1])
    s = subset.Subsetter(subset.Options(layout_features=["kern"]))
    s.populate(text=text)
    s.subset(f)
    cmap, hmtx = f.getBestCmap(), f["hmtx"]
    width = sum(hmtx[cmap[ord(c)]][0] for c in text) / f["head"].unitsPerEm * 44 * 1.06
    f.flavor = "woff2"
    raw = io.BytesIO()
    f.save(raw)
    font = base64.b64encode(raw.getvalue()).decode()
    x = np.linspace(width + 26, W - 12, 90)
    t = np.linspace(0, 1, 90)
    y = 56 - 40 * np.exp(-5 * t) - 7 * np.exp(-2.5 * t) * np.sin(38 * t)
    d = "M" + " ".join(f"{a:.1f} {b:.1f}" for a, b in zip(x, y))
    time = 'dur="7s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.6;1" keySplines=".3 0 .3 1;0 0 1 1"'
    for theme, ink in (("dark", "#f0e9df"), ("light", "#1f1d1b")):
        (OUT / f"title-{key}-{theme}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{text}">
<style>@font-face{{font-family:H;src:url(data:font/woff2;base64,{font}) format("woff2");font-weight:100 900}}</style>
<text x="2" y="54" font-family="H,'Segoe UI',system-ui,sans-serif" font-size="44" font-weight="800" fill="{ink}">{text}</text>
<path d="{d}" fill="none" stroke="{color}" stroke-width="2" opacity=".28"/>
<path id="p" d="{d}" pathLength="1" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 1"><animate attributeName="stroke-dashoffset" values="1;0;0" {time}/></path>
<circle r="6" fill="{color}"><animateMotion keyPoints="0;1;1" {time}><mpath href="#p"/></animateMotion></circle>
</svg>
""", encoding="utf-8")
print("titles done")
