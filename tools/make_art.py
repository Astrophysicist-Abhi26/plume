"""Redraws the icon, a curling scent plume that ends in a butterfly's wing colours: docs/icon.svg, the PNGs and the Android launcher layers.
Needs: pip install resvg-py     Run from the repository root: python tools/make_art.py     (The avatar is in make_avatar.py.)"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT, RES = os.path.join(ROOT, "docs"), os.path.join(ROOT, "android", "app", "src", "main", "res", "drawable")
INK, BG, TIGER, POLLEN, LEAF, AIR = "#0C2B33", "#17505A", "#FF8A2E", "#FFCF52", "#6FDC98", "#8FD6FF"


def curl(cx, cy, r, turns, start, tail, flip=1, n=30):
    """A stem that rises from `tail` and winds into a spiral around (cx, cy)."""
    pts = []
    for k in range(n + 1):
        t = k / n
        a, q = start + flip * turns * 2 * math.pi * t, r * (1 - 0.82 * t)
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    x0, y0 = pts[0]
    x1, y1 = tail
    return f"M{x1:.1f},{y1:.1f}C{x1:.1f},{(y1 * .45 + y0 * .55):.1f} {x0:.1f},{(y0 + (y1 - y0) * .42):.1f} {x0:.2f},{y0:.2f}" + "".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])


A = curl(60, 41, 13.5, 1.25, math.pi, (54, 78), 1)
B = curl(40, 49, 9.5, 1.1, 0, (51, 78), -1)
C = curl(66.5, 62, 6.8, 1.0, math.pi, (57, 78), 1)
LINES = [(B, AIR), (C, LEAF), (A, TIGER)]
DOTS = [(54, 79, 5.4, POLLEN)]


def layers(mono=False):
    if mono:
        return [(d, "#FFFFFF", 5.4) for d, _ in LINES], [(x, y, r, "#FFFFFF") for x, y, r, _ in DOTS]
    return [(d, INK, 10) for d, _ in LINES] + [(d, c, 5.4) for d, c in LINES], [(x, y, r + 2.4, INK) for x, y, r, _ in DOTS] + DOTS


def svg(rounded=True, zoom=1.5):
    s, c = layers()
    body = "".join(f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for d, k, w in s) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{k}"/>' for x, y, r, k in c)
    rings = "".join(f'<circle cx="54" cy="96" r="{r}" fill="none" stroke="#1F6470" stroke-width="7"/>' for r in range(22, 120, 18))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><defs><clipPath id="c"><rect width="108" height="108" rx="{24 if rounded else 0}"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="108" height="108" fill="{BG}"/>{rings}<g transform="translate(54 54) scale({zoom}) translate(-53.5 -55)">{body}</g></g></svg>')


def vector(mono=False):
    s, c = layers(mono)
    o = ['<?xml version="1.0" encoding="utf-8"?>', '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">']
    o += [f'  <path android:strokeColor="{k}" android:strokeWidth="{w}" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="{d}"/>' for d, k, w in s]
    o += [f'  <path android:fillColor="{k}" android:pathData="M{x - r},{y}a{r},{r} 0 1,0 {2 * r},0a{r},{r} 0 1,0 {-2 * r},0"/>' for x, y, r, k in c]
    return "\n".join(o + ["</vector>", ""])


if __name__ == "__main__":
    import resvg_py
    with open(os.path.join(OUT, "icon.svg"), "w") as f:
        f.write(svg())
    for name, size, s in (("icon-192.png", 192, svg()), ("icon-512.png", 512, svg()), ("icon-maskable-512.png", 512, svg(False, 1.1)), ("apple-touch-icon.png", 180, svg(False, 1.38))):
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(bytes(resvg_py.svg_to_bytes(svg_string=s, width=size, height=size)))
    for name, text in (("ic_launcher_foreground.xml", vector()), ("ic_launcher_monochrome.xml", vector(True))):
        with open(os.path.join(RES, name), "w") as f:
            f.write(text)
