"""Builds assets/images/engraving.svg: a guilloche rosette, the fine line pattern printed on certificates and licences.
Run from redesign/: python -I ../content-sources/engraving_gen.py ."""
import math, os, sys

def ring(R, A, m, n=720):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = R + A * math.cos(m * t)
        pts.append(f"{r * math.cos(t):.1f} {r * math.sin(t):.1f}")
    return "M" + "L".join(pts) + "Z"

RINGS = [  # radius, amplitude, petals, copies, colour, opacity, width
    (415, 62, 18, 10, "#ffbd59", .62, .9),
    (285, 88, 12, 14, "#9cc4f5", .55, .8),
    (130, 72, 8, 12, "#ffbd59", .7, .8),
]
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-500 -500 1000 1000" fill="none"><defs>']
for k, (R, A, m, *_rest) in enumerate(RINGS):
    out.append(f'<path id="r{k}" d="{ring(R, A, m)}"/>')
out.append("</defs>")
for k, (R, A, m, c, col, op, w) in enumerate(RINGS):
    out.append(f'<g stroke="{col}" stroke-opacity="{op}" stroke-width="{w}">')
    out += [f'<use href="#r{k}" transform="rotate({i * 360 / m / c:.3f})"/>' for i in range(c)]
    out.append("</g>")
out.append('<g stroke="#ffbd59" stroke-opacity=".7"><circle r="488"/><circle r="482" stroke-width=".6"/></g></svg>')
open(os.path.join(sys.argv[1], "assets/images/engraving.svg"), "w", encoding="utf-8", newline="\n").write("".join(out))
