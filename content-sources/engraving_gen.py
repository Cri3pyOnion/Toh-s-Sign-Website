# The woven border of the certificates, matching the 3D licence:
#   paper-map.svg, paper-doc.svg  the papers a client sends
#   cert-frame.svg  a border image: gold rules either side of a woven blue band
# Run from redesign/:  python -I ../content-sources/engraving_gen.py .
import math, sys
from pathlib import Path
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "assets/images"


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

# Two small papers for the "you send, we do" band: a street map with a pin, and a form. Plain shapes, which draw faster than CSS gradients.
paper_map = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400" preserveAspectRatio="none"><path fill="#c9daee" d="M0 0h300v400H0z"/>'
             '<g stroke="#fff" fill="none"><path stroke-width="24" d="M52-10 268 410"/><path stroke-width="22" d="M-10 262 310 96"/><path stroke-width="13" d="M232-10 206 410"/></g>'
             '<circle cx="150" cy="168" r="25" fill="#ffbd59"/><circle cx="150" cy="168" r="9" fill="#fff"/></svg>\n')
rows = "".join(f'<path d="M42 {y}h{216 if k % 4 != 3 else 150}"/>' for k, y in enumerate(range(116, 292, 22)))
paper_doc = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400" preserveAspectRatio="none"><path fill="#fff" d="M0 0h300v400H0z"/><path fill="#00357a" d="M42 52h132v13H42z"/>'
             f'<g stroke="#b7c1d1" stroke-width="3.4">{rows}</g><path fill="#c08a35" d="M42 334h102v3.4H42z"/></svg>\n')
(OUT / "paper-map.svg").write_text(paper_map, encoding="utf-8", newline="\n")
(OUT / "paper-doc.svg").write_text(paper_doc, encoding="utf-8", newline="\n")
print("ok", len(frame))
