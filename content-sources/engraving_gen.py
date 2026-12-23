# Security-print line work shared by the subpages, matching the homepage licence:
#   rosette.svg     one closed curve repeated at small turns (used as a mask, so it takes any colour)
#   cert-frame.svg  a border image: gold rules either side of a woven blue band
# Run from redesign/:  python -I ../content-sources/engraving_gen.py .
import math, sys
from pathlib import Path
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "assets/images"


def ring(r, a, n, pts):
    """A circle whose radius swells n times, as a smooth closed path."""
    P = []
    for i in range(pts):
        t = 2 * math.pi * i / pts
        q = r + a * math.cos(n * t)
        dq = -a * n * math.sin(n * t)
        x, y = q * math.cos(t), q * math.sin(t)
        P.append((x, y, dq * math.cos(t) - y, dq * math.sin(t) + x))
    h = 2 * math.pi / pts / 3
    d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    for i in range(pts):
        x0, y0, u0, v0 = P[i]; x1, y1, u1, v1 = P[(i + 1) % pts]
        d += f"C{x0+u0*h:.1f} {y0+v0*h:.1f} {x1-u1*h:.1f} {y1-v1*h:.1f} {x1:.1f} {y1:.1f}"
    return d + "z"


def turns(i, count, n):
    return "".join(f'<use href="#{i}" transform="rotate({360 / n / count * k:.3f})"/>' for k in range(count))


rosette = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-500 -500 1000 1000" fill="none" stroke="#fff" stroke-width="1.3">'
           f'<defs><path id="a" d="{ring(405, 85, 8, 64)}"/><path id="b" d="{ring(250, 78, 6, 48)}"/></defs>'
           f'{turns("a", 18, 8)}{turns("b", 16, 6)}<circle r="496"/><circle r="326"/><circle r="166"/></svg>\n')
(OUT / "rosette.svg").write_text(rosette, encoding="utf-8", newline="\n")


def wave(phase, c, amp=6.5, per=20, lo=12, hi=108):
    """A sine line along x from lo to hi, centred on y=c; per divides 40 so the tile repeats without a seam."""
    k, step = 2 * math.pi / per, per / 8
    xs = [lo + step * i for i in range(int((hi - lo) / step) + 1)]
    f = lambda x: c + amp * math.sin(k * x + phase)
    g = lambda x: amp * k * math.cos(k * x + phase)
    d = f"M{xs[0]:.1f} {f(xs[0]):.2f}"
    for a, b in zip(xs, xs[1:]):
        d += f"C{a+step/3:.2f} {f(a)+g(a)*step/3:.2f} {b-step/3:.2f} {f(b)-g(b)*step/3:.2f} {b:.1f} {f(b):.2f}"
    return d


band = "".join(wave(math.pi / 2 * p, 18.5) for p in range(4))
frame = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" fill="none">'
         '<path d="M4.5 4.5h111v111h-111z" stroke="#c9974a"/>'
         f'<defs><path id="w" d="{band}"/></defs><g stroke="#3f69a8" stroke-width=".7">'
         '<use href="#w"/><use href="#w" transform="rotate(90 60 60)"/><use href="#w" transform="rotate(180 60 60)"/><use href="#w" transform="rotate(270 60 60)"/>'
         '<path d="M11 11h98v98H11zM26 26h68v68H26z"/></g>'
         '<path d="M32 32h56v56H32z" stroke="#c08a35" stroke-width="2"/><path d="M36.5 36.5h47v47h-47z" stroke="#d9b26c" stroke-width=".8"/></svg>\n')
(OUT / "cert-frame.svg").write_text(frame, encoding="utf-8", newline="\n")
print("ok", len(rosette), len(frame))
