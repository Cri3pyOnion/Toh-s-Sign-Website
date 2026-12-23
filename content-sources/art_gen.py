"""Builds the moving drawings for the compliance guides (art-g-*), the promises and the office map (art-w-*).
Same hand as the five service drawings. Run from redesign/: python -I ../content-sources/art_gen.py ."""
import math, sys
from pathlib import Path
OUT = Path(sys.argv[1]) / "assets/images"
N, D, A, P, W, C = "#00265c", "#00357a", "#ffbd59", "#9cc4f5", "#fff", "#fff6e2"


def gear(cx, cy, r, teeth, fill, hole, cls):
    pts = []
    for i in range(teeth):
        for f, k in ((0, 1), (.28, 1), (.36, 1.2), (.64, 1.2), (.72, 1)):
            a = 2 * math.pi * (i + f) / teeth
            pts.append(f"{cx + r * k * math.cos(a):.1f} {cy + r * k * math.sin(a):.1f}")
    return f'<g class="{cls}" style="transform-origin:{cx}px {cy}px"><path d="M{"L".join(pts)}Z" fill="{fill}"/><circle cx="{cx}" cy="{cy}" r="{r * .42:.0f}" fill="{hole}"/></g>'


ART = {}
ART["factory"] = (
 ".s{animation:s 4s ease-out infinite}@keyframes s{from{transform:translate(0,10px) scale(.5);opacity:0}30%{opacity:1}to{transform:translate(34px,-62px) scale(1.5);opacity:0}}.b{animation:b 5s linear infinite}@keyframes b{from{transform:translateX(0)}to{transform:translateX(104px)}}",
 "".join(f'<circle class="s" style="transform-origin:112px 78px;animation-delay:-{i * 1.33:.2f}s" cx="112" cy="78" r="18" fill="{W}"/>' for i in range(3))
 + f'<path d="M92 230V92h40v138z" fill="{D}"/><path d="M92 116h40" stroke="{W}" stroke-width="10"/><path d="M52 316V206l76-52v52l76-52v52l76-52v52h72v110z" fill="{N}"/>'
 + "".join(f'<rect x="{78 + i * 66}" y="232" width="42" height="36" rx="5" fill="{A if i % 2 else P}"/>' for i in range(4))
 + f'<clipPath id="k"><path d="M20 270h360v58H20z"/></clipPath><g clip-path="url(#k)"><g class="b">' + "".join(f'<path d="M{-96 + i * 104} 290h44v36h-44z" fill="{W}" stroke="{N}" stroke-width="6"/><path d="M{-74 + i * 104} 290v14" stroke="{N}" stroke-width="6"/>' for i in range(5))
 + f'</g></g><rect x="20" y="326" width="360" height="20" rx="10" fill="{D}"/>' + "".join(f'<circle cx="{44 + i * 52}" cy="336" r="5" fill="{W}"/>' for i in range(7)))
ART["machinery"] = (
 ".r{animation:r 9s linear infinite}.q{animation:r 6s linear infinite reverse}@keyframes r{to{transform:rotate(360deg)}}.p{animation:p 1.8s cubic-bezier(.6,0,.3,1) infinite alternate}@keyframes p{to{transform:translateY(34px)}}",
 f'<path d="M40 332h320" stroke="{A}" stroke-width="10"/><path d="M62 326V110a20 20 0 0 1 20-20h236a20 20 0 0 1 20 20v216h-56V150H118v176z" fill="{W}"/><g class="p"><path d="M186 120h28v70h-28z" fill="{P}"/><path d="M152 190h96v28h-96z" fill="{A}"/></g><path d="M146 296h108v30H146z" fill="{P}"/>'
 + gear(98, 92, 40, 10, A, W, "r") + gear(166, 66, 25, 7, P, W, "q") + f'<circle cx="310" cy="126" r="9" fill="{A}"/><circle cx="310" cy="156" r="9" fill="{P}"/><path d="M300 196h20M300 214h20M300 232h20" stroke="{P}" stroke-width="7"/>')
ART["origin"] = (
 ".h{transform-origin:200px 290px;animation:h 4s ease-in-out infinite alternate}@keyframes h{from{transform:rotate(-2.4deg) translateY(4px)}to{transform:rotate(2deg) translateY(-6px)}}.w{animation:w 3.4s linear infinite}.z{animation:w 5s linear infinite reverse}@keyframes w{to{transform:translateX(-80px)}}",
 f'<circle cx="318" cy="76" r="30" fill="{A}"/><g class="h">'
 + "".join(f'<path d="M{x} {y}h58v36H{x}z" fill="{c}"/><path d="M{x + 14} {y + 8}v20M{x + 29} {y + 8}v20M{x + 44} {y + 8}v20" stroke="{W}" stroke-opacity=".55" stroke-width="4"/>' for x, y, c in [(80, 208, D), (142, 208, "#e8901a"), (204, 208, N), (80, 168, "#e8901a"), (142, 168, N), (204, 168, "#5f9be0"), (142, 128, D)])
 + f'<path d="M276 244v-96h50v96z" fill="{W}"/><path d="M284 162h34v16h-34z" fill="{D}"/><path d="M40 244h320l-34 78H84z" fill="{N}"/><path d="M58 266h292" stroke="{W}" stroke-width="7"/></g>'
 + f'<path class="z" d="M-80 316' + "q20-20 40 0t40 0" * 8 + f'v64H-80z" fill="#5f9be0"/><path class="w" d="M0 336' + "q20-18 40 0t40 0" * 7 + f'v44H0z" fill="{D}"/>')
ART["workplace"] = (
 ".t path{stroke-dasharray:1;animation:t 6s ease infinite}.t path:nth-child(2){animation-delay:.35s}.t path:nth-child(3){animation-delay:.7s}@keyframes t{0%{stroke-dashoffset:1}12%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}.c{transform-origin:150px 250px;animation:c 3.6s ease-in-out infinite alternate}@keyframes c{from{transform:rotate(-5deg)}to{transform:rotate(3deg) translateY(-6px)}}",
 f'<g transform="rotate(6 270 200)"><rect x="180" y="58" width="180" height="250" rx="16" fill="{W}"/><rect x="232" y="42" width="76" height="34" rx="10" fill="{P}"/><path d="M252 122h78M252 170h78M252 218h56" stroke="#b9c6da" stroke-width="10"/><g class="t" stroke="#17865a" stroke-width="10"><path pathLength="1" d="M204 122l10 11 18-21"/><path pathLength="1" d="M204 170l10 11 18-21"/><path pathLength="1" d="M204 218l10 11 18-21"/></g></g>'
 + f'<g class="c"><path d="M52 290a98 98 0 0 1 196 0z" fill="{A}"/><path d="M128 290v-94a22 22 0 0 1 44 0v94" fill="#ffd894"/><path d="M92 276a62 62 0 0 1 20-48M208 276a62 62 0 0 0-20-48" stroke="#d98a1c" stroke-width="8"/><rect x="28" y="284" width="244" height="26" rx="13" fill="#e8901a"/></g>')
ART["pressure"] = (
 ".n{transform-origin:200px 206px;animation:n 3s ease-in-out infinite alternate}@keyframes n{from{transform:rotate(-70deg)}to{transform:rotate(48deg)}}.s{animation:s 2.6s ease-out infinite}@keyframes s{from{transform:translateY(14px) scale(.6);opacity:0}35%{opacity:.9}to{transform:translateY(-46px) scale(1.35);opacity:0}}",
 "".join(f'<circle class="s" style="transform-origin:{x}px 74px;animation-delay:-{d}s" cx="{x}" cy="74" r="15" fill="{W}"/>' for x, d in ((284, 0), (298, .9), (272, 1.7)))
 + f'<path d="M272 130V96h26v34M96 140V84h60v56" fill="{P}"/><path d="M84 84h84" stroke="{W}" stroke-width="12"/><rect x="34" y="124" width="332" height="166" rx="83" fill="{W}"/><path d="M104 124v166M296 124v166" stroke="{P}" stroke-width="12"/><path d="M104 290v46M296 290v46" stroke="{A}" stroke-width="22"/><path d="M52 340h296" stroke="{A}" stroke-width="12"/>'
 + f'<circle cx="200" cy="206" r="58" fill="{N}"/><path d="M160 228a46 46 0 1 1 80 0" stroke="{P}" stroke-width="7"/><path d="M233 176a46 46 0 0 1 7 52" stroke="{A}" stroke-width="9"/><path class="n" d="M200 206v-34" stroke="{W}" stroke-width="7"/><circle cx="200" cy="206" r="8" fill="{W}"/>')
ART["lifting"] = (
 ".l{transform-origin:292px 92px;animation:l 3.2s ease-in-out infinite alternate}@keyframes l{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}",
 f'<path d="M104 92v248M148 92v248M104 132l44 40-44 40 44 40-44 40 44 40" stroke="{N}" stroke-width="9"/><path d="M34 92h336M126 40v52M126 40l226 52M126 40L48 92" stroke="{N}" stroke-width="9"/><rect x="34" y="92" width="48" height="40" rx="5" fill="{D}"/><rect x="104" y="92" width="44" height="42" rx="6" fill="{W}"/><path d="M58 340h136" stroke="{N}" stroke-width="16"/>'
 + f'<g class="l"><path d="M292 92v100M292 192l-42 34M292 192l42 34" stroke="{N}" stroke-width="6"/><g><rect x="240" y="226" width="104" height="66" rx="8" fill="{W}"/><path d="M262 226v66M292 226v66M322 226v66" stroke="{P}" stroke-width="7"/></g></g><path d="M206 340h170" stroke="{D}" stroke-width="10"/>')
ART["environment"] = (
 ".f{transform-origin:216px 330px;animation:f 4s ease-in-out infinite alternate}@keyframes f{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}.d{animation:d 3s ease-in infinite}@keyframes d{0%{transform:translateY(-16px) scale(.4);opacity:0}25%{transform:none;opacity:1}80%{opacity:1}100%{transform:translateY(60px);opacity:0}}.o{animation:o 9s ease-in-out infinite alternate}@keyframes o{to{transform:translateX(42px)}}",
 f'<circle cx="310" cy="88" r="38" fill="{A}"/><g class="o" fill="{W}"><circle cx="82" cy="98" r="24"/><circle cx="114" cy="84" r="32"/><circle cx="148" cy="98" r="24"/><rect x="60" y="96" width="112" height="28" rx="14"/></g>'
 + f'<path d="M40 338h320" stroke="{W}" stroke-width="10"/><path d="M50 334v-86h34v-30h28v30h42v86z" fill="#0b3b2d"/><path d="M68 268h22v22H68zM110 268h22v22h-22z" fill="{A}"/>'
 + f'<g class="f"><path d="M216 334c4-64 22-106 58-146" stroke="{W}" stroke-width="9"/><path d="M232 268c-10-74 44-122 118-122 8 80-40 134-118 122z" fill="#9fe0b8"/><path d="M240 262c26-44 54-72 92-98M262 230l-4-34M286 206l34 4" stroke="#2c8a5c" stroke-width="7"/><path d="M220 306c-38 6-66-12-72-48 38-8 68 10 72 48z" fill="#6cc793"/></g><path class="d" d="M196 176c12 16 18 26 18 36a18 18 0 0 1-36 0c0-10 6-20 18-36z" fill="{P}"/>')

# ---------- Why us: one drawing per promise (art-w-*), and the office map (art-w-map) ----------
WHY = {}
WHY["talk"] = (
 ".a{transform-origin:70px 210px;animation:a 4s ease-in-out infinite}.b{transform-origin:330px 320px;animation:a 4s ease-in-out 1.1s infinite both}@keyframes a{0%{transform:scale(0) rotate(-12deg)}12%,88%{transform:none}100%{transform:scale(0)}}",
 f'<g class="a"><path d="M70 60h190a34 34 0 0 1 34 34v62a34 34 0 0 1-34 34H112l-52 34 10-40a34 34 0 0 1-34-34V94a34 34 0 0 1 34-34z" fill="{W}"/><path d="M84 106h154M84 142h98" stroke="{P}" stroke-width="13"/></g><g class="b"><path d="M150 214h170a34 34 0 0 1 34 34v36a34 34 0 0 1-30 34l12 34-48-32H150a34 34 0 0 1-34-34v-38a34 34 0 0 1 34-34z" fill="{A}"/><path d="M168 268l22 22 40-46" stroke="{D}" stroke-width="15"/><path d="M256 268h50" stroke="{D}" stroke-width="13"/></g>')
WHY["check"] = (
 ".m{animation:m 6s ease-in-out infinite}@keyframes m{0%,100%{transform:translate(0,0)}30%{transform:translate(74px,34px)}62%{transform:translate(8px,96px)}}",
 f'<g transform="rotate(-4 190 190)"><rect x="76" y="40" width="226" height="298" rx="16" fill="{W}"/><path d="M112 92h110M112 132h154M112 172h154M112 212h120M112 252h154" stroke="#b9c6da" stroke-width="11"/><circle cx="256" cy="298" r="16" fill="{A}"/></g><g class="m"><circle cx="196" cy="140" r="62" fill="{P}" fill-opacity=".55" stroke="{N}" stroke-width="15"/><path d="M242 186l56 58" stroke="{N}" stroke-width="22"/><path d="M160 126a40 40 0 0 1 26-24" stroke="{W}" stroke-width="9"/></g>')
WHY["one"] = (
 ".d{stroke-dasharray:14 16;animation:d 1.4s linear infinite}@keyframes d{to{stroke-dashoffset:-30}}.p{animation:p 2.6s ease-in-out infinite alternate}@keyframes p{to{transform:translateY(-10px)}}",
 f'<path class="d" d="M54 304c60-10 50-120 116-126M230 178c66 6 56 116 116 126" stroke="{W}" stroke-width="9"/><g class="p"><circle cx="200" cy="112" r="50" fill="#f3c79a"/><path d="M148 106a52 52 0 0 1 104 0c-26 4-46-8-58-24-8 16-24 24-46 24z" fill="{N}"/><path d="M108 262c0-54 40-84 92-84s92 30 92 84z" fill="{A}"/><path d="M176 184l24 32 24-32" fill="{W}"/><path d="M200 216v44" stroke="{D}" stroke-width="12"/></g><circle cx="54" cy="310" r="30" fill="{W}"/><path d="M42 310h24M54 298v24" stroke="{D}" stroke-width="8"/><circle cx="346" cy="310" r="30" fill="{W}"/><path d="M333 310l9 10 17-20" stroke="#17865a" stroke-width="9"/>')
WHY["docs"] = (
 ".x{animation:x 5s ease-in-out infinite}.y{animation:x 5s ease-in-out .3s infinite}.z{animation:x 5s ease-in-out .6s infinite}@keyframes x{0%,100%{transform:translateY(64px)}25%,75%{transform:none}}",
 f'<path d="M60 130h104l22 28h154v140H60z" fill="{D}"/><g class="x"><rect x="92" y="70" width="196" height="190" rx="10" fill="{W}"/><path d="M116 108h90" stroke="{A}" stroke-width="13"/></g><g class="y"><rect x="112" y="98" width="196" height="176" rx="10" fill="{C}"/><path d="M136 134h110" stroke="{P}" stroke-width="13"/></g><g class="z"><rect x="82" y="128" width="206" height="146" rx="10" fill="{W}"/><path d="M108 162h74M108 190h140" stroke="{D}" stroke-width="12"/></g><path d="M40 204h322l-26 138H66z" fill="{N}"/><circle cx="200" cy="274" r="34" fill="{A}"/><path d="M184 274l12 13 22-26" stroke="{N}" stroke-width="10"/>')
WHY["early"] = (
 ".g{transform-origin:86px 236px;animation:g 5s ease-in-out infinite}@keyframes g{0%,25%{transform:none}50%,80%{transform:rotate(-50deg)}100%{transform:none}}.l{animation:l 1s steps(1) infinite}@keyframes l{50%{opacity:.25}}",
 f'<path d="M20 334h360" stroke="{N}" stroke-width="12"/><path d="M58 330V206h56v124z" fill="{D}"/><circle class="l" cx="86" cy="184" r="19" fill="#e8562f"/><path d="M86 203v-6" stroke="{N}" stroke-width="22"/><g class="g"><path d="M70 220h292a16 16 0 0 1 0 34H70z" fill="{W}"/><path d="M128 220l-22 34h40l22-34zM208 220l-22 34h40l22-34zM288 220l-22 34h40l22-34z" fill="#e8562f"/></g><path d="M196 330l26-78h26l26 78z" fill="{W}" fill-opacity="0"/><path d="M300 128V60l58 22-58 24" fill="{A}" stroke="{N}" stroke-width="9"/><path d="M300 60v270" stroke="{N}" stroke-width="9"/>')
WHY["renew"] = (
 ".r{transform-origin:276px 264px;animation:r 6s cubic-bezier(.6,0,.3,1) infinite}@keyframes r{0%,20%{transform:none}70%,100%{transform:rotate(360deg)}}.k{animation:k 6s steps(1) infinite}@keyframes k{0%{opacity:0}66%{opacity:1}}",
 f'<rect x="54" y="68" width="250" height="250" rx="26" fill="{W}"/><path d="M54 140V94a26 26 0 0 1 26-26h198a26 26 0 0 1 26 26v46z" fill="{A}"/><path d="M116 46v46M242 46v46" stroke="{P}" stroke-width="17"/>'
 + "".join(f'<circle cx="{98 + (i % 4) * 54}" cy="{176 + (i // 4) * 46}" r="11" fill="{P if i != 6 else D}"/>' for i in range(12))
 + f'<circle cx="276" cy="264" r="76" fill="{D}"/><g class="r"><path d="M242 254a36 36 0 0 1 62-14M310 274a36 36 0 0 1-62 14" stroke="{W}" stroke-width="12"/><path d="M308 220v24h-24M244 308v-24h24" stroke="{W}" stroke-width="12"/></g>')
WHY["map"] = (
 ".i{transform-origin:206px 206px;animation:i 2.4s ease-in-out infinite alternate}@keyframes i{to{transform:translateY(-16px)}}.o{transform-origin:206px 214px;animation:o 2.4s ease-out infinite}@keyframes o{from{transform:scale(.3);opacity:.9}to{transform:scale(1.5);opacity:0}}",
 f'<clipPath id="m"><rect x="10" y="20" width="380" height="340" rx="34"/></clipPath><g clip-path="url(#m)"><path d="M10 20h380v340H10z" fill="#e9eef6"/><path d="M10 250q80-30 150 10t240 4v100H10z" fill="#bfe0c4"/><path d="M-10 150l420-70M80 0l70 380M300 0l-40 380M-10 300l420-60" stroke="{W}" stroke-width="24"/><path d="M-10 214q200-60 420 10" stroke="{A}" stroke-width="15"/>'
 + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/>' for x, y, w, h, c in [(24, 36, 48, 62, "#cfdcee"), (128, 40, 70, 40, "#cfdcee"), (214, 34, 58, 38, "#cfdcee"), (318, 120, 60, 56, "#cfdcee"), (30, 172, 52, 34, "#cfdcee"), (160, 296, 80, 44, "#a9d3b0"), (298, 290, 70, 44, "#cfdcee")])
 + f'</g><ellipse class="o" cx="206" cy="214" rx="46" ry="18" fill="{D}"/><g class="i"><path d="M206 212c-44-52-62-78-62-108a62 62 0 0 1 124 0c0 30-18 56-62 108z" fill="{D}"/><circle cx="206" cy="104" r="26" fill="{A}"/></g>')
for k, v in WHY.items():
    ART["w-" + k] = v

# ---------- One drawing per kind of licence (art-l-*): the homepage list and the sheets on the service pages ----------
KIND = {}
R, G, S = "#e8562f", "#17865a", "#f3c79a"
KIND["music"] = (
 ".m{transform-origin:170px 330px;animation:m 3.4s ease-in-out infinite alternate}@keyframes m{from{transform:rotate(-7deg)}to{transform:rotate(6deg)}}.n{animation:n 3s ease-out infinite}.o{animation-delay:-1.5s}@keyframes n{from{transform:translate(0,30px) scale(.6);opacity:0}30%{opacity:1}to{transform:translate(26px,-64px) scale(1.1);opacity:0}}",
 f'<g class="m"><path d="M132 176h76l-16 168h-44z" fill="{D}"/><path d="M138 214h64" stroke="{A}" stroke-width="13"/><circle cx="170" cy="116" r="70" fill="{P}"/><path d="M112 78h116M100 116h140M112 154h116M134 52v128M170 46v140M206 52v128" stroke="{W}" stroke-width="7"/><path d="M96 170h148" stroke="{A}" stroke-width="22"/></g>'
 + f'<g class="n" style="transform-origin:310px 150px"><path d="M296 178V104l52-14v74" stroke="{A}" stroke-width="13"/><ellipse cx="282" cy="180" rx="19" ry="15" fill="{A}"/><ellipse cx="334" cy="166" rx="19" ry="15" fill="{A}"/></g>'
 + f'<g class="n o" style="transform-origin:300px 280px"><path d="M310 306v-70l28 14" stroke="{W}" stroke-width="12"/><ellipse cx="296" cy="308" rx="18" ry="14" fill="{W}"/></g>')
KIND["bottle"] = (
 ".b{transform-origin:150px 340px;animation:b 4s ease-in-out infinite alternate}@keyframes b{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}.f{animation:f 2.8s ease-in infinite}@keyframes f{from{transform:translateY(30px);opacity:0}40%{opacity:1}to{transform:translateY(-46px);opacity:0}}",
 f'<path d="M40 342h320" stroke="{A}" stroke-width="12"/><g class="b"><path d="M126 40h48v74c0 22 34 34 34 78v132a14 14 0 0 1-14 14h-88a14 14 0 0 1-14-14V192c0-44 34-56 34-78z" fill="{D}"/><path d="M120 34h60v30h-60z" fill="{A}"/><path d="M92 210h116v82H92z" fill="{W}"/><path d="M112 236h76M112 264h48" stroke="{P}" stroke-width="10"/></g>'
 + f'<path d="M248 178h88l-10 160h-68z" fill="{W}" fill-opacity=".85"/><path d="M253 238h78l-6 94h-66z" fill="{A}"/><circle class="f" cx="280" cy="290" r="8" fill="{W}"/><circle class="f" style="animation-delay:-1.2s" cx="304" cy="304" r="6" fill="{W}"/>')
KIND["sign"] = (
 ".s{transform-origin:232px 104px;animation:s 3.6s ease-in-out infinite alternate}@keyframes s{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}.l{animation:l 2.4s steps(1) infinite}@keyframes l{50%{opacity:.35}}",
 f'<path d="M64 40v304" stroke="{N}" stroke-width="22"/><path d="M64 88h286" stroke="{N}" stroke-width="13"/><path d="M64 158c50 0 70-26 76-66" stroke="{N}" stroke-width="10"/><g class="s"><path d="M152 92v36M312 92v36" stroke="{N}" stroke-width="8"/><rect x="116" y="126" width="232" height="150" rx="16" fill="{D}"/><rect x="134" y="144" width="196" height="114" rx="8" fill="{W}"/><circle class="l" cx="182" cy="201" r="28" fill="{A}"/><path d="M230 184h76M230 218h52" stroke="{D}" stroke-width="13"/></g><path d="M34 344h70" stroke="{N}" stroke-width="16"/>')
KIND["roller"] = (
 ".r{animation:r 4.5s ease-in-out infinite alternate}@keyframes r{from{transform:translateY(-34px)}to{transform:translateY(96px)}}.p{transform-origin:150px 40px;animation:p 4.5s ease-in-out infinite alternate}@keyframes p{from{transform:scaleY(.2)}to{transform:scaleY(1)}}",
 f'<rect x="40" y="40" width="320" height="300" rx="12" fill="{W}"/><path d="M40 190h320M146 40v150M254 190v150" stroke="{P}" stroke-width="7"/><g class="p"><path d="M74 40h152v196H74z" fill="{A}"/></g><g class="r"><rect x="62" y="112" width="176" height="56" rx="14" fill="{D}"/><path d="M238 140h46v56h-88v44" stroke="{N}" stroke-width="12"/><path d="M196 240v76" stroke="{R}" stroke-width="26"/></g>')
KIND["health"] = (
 ".h{transform-origin:264px 246px;animation:h 1.8s ease-in-out infinite}@keyframes h{0%,100%{transform:scale(1)}30%{transform:scale(1.08)}}.l{stroke-dasharray:1;animation:l 3.6s linear infinite}@keyframes l{from{stroke-dashoffset:1}60%,100%{stroke-dashoffset:0}}",
 f'<rect x="66" y="50" width="210" height="280" rx="18" fill="{W}"/><rect x="126" y="32" width="90" height="38" rx="12" fill="{D}"/><path d="M98 112h146M98 146h100" stroke="#b9c6da" stroke-width="11"/><path class="l" pathLength="1" d="M94 214h36l16-36 26 74 18-38h34" stroke="{R}" stroke-width="10"/><g class="h"><circle cx="272" cy="256" r="76" fill="{D}"/><path d="M272 216v80M232 256h80" stroke="{W}" stroke-width="26"/></g>')
KIND["company"] = (
 ".w path{animation:w 5s steps(1) infinite}.w path:nth-child(2n){animation-delay:-2s}.w path:nth-child(3n){animation-delay:-3.4s}@keyframes w{40%{opacity:.35}70%{opacity:1}}.c{transform-origin:296px 286px;animation:c 3.4s ease-in-out infinite alternate}@keyframes c{to{transform:rotate(8deg) scale(1.05)}}",
 f'<path d="M30 342h340" stroke="{N}" stroke-width="13"/><path d="M82 336V70l110-34v300z" fill="{D}"/><path d="M192 336V120h118v216z" fill="{P}"/><g class="w" stroke="{A}" stroke-width="15"><path d="M112 118h18"/><path d="M148 108h18"/><path d="M112 164h18"/><path d="M148 158h18"/><path d="M112 210h18"/><path d="M148 208h18"/></g><path d="M118 336v-66h38v66z" fill="{W}"/><path d="M220 160h20M264 160h20M220 200h20M264 200h20" stroke="{W}" stroke-width="15"/>'
 + f'<g class="c"><circle cx="296" cy="286" r="56" fill="{A}"/><path d="M272 288l17 18 33-38" stroke="{N}" stroke-width="14"/></g>')
KIND["food"] = (
 ".l{transform-origin:330px 250px;animation:l 5s cubic-bezier(.6,0,.3,1) infinite}@keyframes l{0%,20%,100%{transform:none}45%,80%{transform:rotate(16deg) translateY(-26px)}}.k{stroke-dasharray:1;animation:k 5s ease infinite}@keyframes k{0%,45%{stroke-dashoffset:1}60%,100%{stroke-dashoffset:0}}",
 f'<circle cx="190" cy="196" r="46" fill="{G}"/><path class="k" pathLength="1" d="M168 198l16 17 30-36" stroke="{W}" stroke-width="13"/><g class="l"><path d="M60 254a130 130 0 0 1 260 0z" fill="{P}"/><path d="M92 238a98 98 0 0 1 58-72" stroke="{W}" stroke-width="12"/><circle cx="190" cy="112" r="17" fill="{A}"/></g><path d="M36 268h308" stroke="{D}" stroke-width="24"/><path d="M92 300h196" stroke="{A}" stroke-width="16"/>')
KIND["mark"] = (
 ".t{transform-origin:120px 70px;animation:t 3.6s ease-in-out infinite alternate}@keyframes t{from{transform:rotate(-8deg)}to{transform:rotate(7deg)}}.g{transform-origin:290px 284px;animation:g 7s linear infinite}@keyframes g{0%,60%{transform:none}80%,100%{transform:rotate(360deg)}}",
 f'<g class="t"><path d="M120 70c-20-30-50-34-66-18" stroke="{N}" stroke-width="8"/><path d="M96 58h148l98 104-134 134L96 206z" fill="{A}"/><circle cx="132" cy="94" r="15" fill="{W}"/><path d="M166 182l58-58M200 214l40-40" stroke="{N}" stroke-width="14"/></g><g class="g"><circle cx="290" cy="284" r="62" fill="{D}"/><circle cx="290" cy="284" r="46" stroke="{W}" stroke-width="7"/><path d="M276 308v-48h18a14 14 0 0 1 0 28h-18M296 290l12 18" stroke="{W}" stroke-width="9"/></g>')
KIND["truck"] = (
 ".v{animation:v .9s ease-in-out infinite alternate}@keyframes v{to{transform:translateY(-6px)}}.d{animation:d 1.2s linear infinite}@keyframes d{to{transform:translateX(-80px)}}",
 f'<clipPath id="t"><path d="M20 320h360v40H20z"/></clipPath><g clip-path="url(#t)"><path class="d" d="M20 344h36M100 344h36M180 344h36M260 344h36M340 344h36M420 344h36" stroke="{W}" stroke-width="9"/></g><g class="v"><path d="M36 116h206v170H36z" fill="{D}"/><path d="M72 146v110M106 146v110M140 146v110M174 146v110M208 146v110" stroke="{P}" stroke-width="8"/><path d="M252 166h62l50 58v62H252z" fill="{A}"/><path d="M276 188h30l28 36h-58z" fill="{W}"/></g>'
 + "".join(f'<circle cx="{x}" cy="292" r="32" fill="{N}"/><circle cx="{x}" cy="292" r="12" fill="{W}"/>' for x in (96, 306)))
KIND["land"] = (
 ".p{transform-origin:220px 240px;animation:p 2.6s ease-in-out infinite alternate}@keyframes p{to{transform:translateY(-18px)}}",
 f'<path d="M200 170l170 84-170 88L30 254z" fill="#9fd3a8"/><path d="M200 170l-170 84 85 44 170-86z" fill="#6cb98a"/><path d="M115 211l170 87M285 212L115 298" stroke="{W}" stroke-width="8"/><g class="p"><path d="M200 246c-40-46-56-72-56-100a56 56 0 0 1 112 0c0 28-16 54-56 100z" fill="{R}"/><circle cx="200" cy="146" r="22" fill="{W}"/></g>')
KIND["edit"] = (
 ".e{animation:e 4s ease-in-out infinite}@keyframes e{0%,100%{transform:translate(0,0)}50%{transform:translate(70px,0)}}.i{stroke-dasharray:1;animation:i 4s ease-in-out infinite}@keyframes i{0%,100%{stroke-dashoffset:1}50%{stroke-dashoffset:0}}",
 f'<rect x="60" y="40" width="230" height="300" rx="16" fill="{W}"/><path d="M96 96h120" stroke="{D}" stroke-width="15"/><path d="M96 140h158M96 180h158" stroke="#b9c6da" stroke-width="11"/><path class="i" pathLength="1" d="M96 252h120" stroke="{R}" stroke-width="12"/><g class="e"><path d="M146 246l18-46 122-122 32 32-122 122z" fill="{A}"/><path d="M146 246l18-46 32 32z" fill="{N}"/><path d="M262 102l32 32" stroke="{N}" stroke-width="9"/></g>')
KIND["banner"] = (
 ".a{animation:a 2.4s ease-in-out infinite alternate}@keyframes a{from{transform:skewY(-2deg)}to{transform:skewY(3deg)}}.b{transform-origin:200px 60px}",
 f'<path d="M48 40v304M352 40v304" stroke="{N}" stroke-width="14"/><g class="a b"><path d="M54 76c50 24 96-16 146 6s98-14 146 4v112c-48-18-96 18-146-4s-96 20-146-6z" fill="{R}"/><path d="M96 134c40 12 66-10 104 2s60-8 104 2" stroke="{W}" stroke-width="17"/></g>'
 + "".join(f'<path d="M{68 + i * 56} {262 + (i % 2) * 6}h40l-20 44z" fill="{c}"/>' for i, c in enumerate((A, W, D, A, W))) + f'<path d="M54 258q146 22 292 0" stroke="{N}" stroke-width="7"/>')
KIND["street"] = (
 ".u{transform-origin:150px 330px;animation:u 4s ease-in-out infinite alternate}@keyframes u{from{transform:rotate(-2deg)}to{transform:rotate(2deg)}}",
 f'<path d="M24 340h352" stroke="{N}" stroke-width="13"/><g class="u"><path d="M150 110v226" stroke="{N}" stroke-width="12"/><path d="M30 132a122 100 0 0 1 240 0z" fill="{A}"/><path d="M110 132a62 100 0 0 1 80 0z" fill="{W}"/></g><path d="M84 256h132" stroke="{D}" stroke-width="16"/><path d="M106 262v74M194 262v74" stroke="{D}" stroke-width="10"/>'
 + f'<path d="M296 336l30-96h12l30 96z" fill="{R}"/><path d="M314 282h36M304 312h56" stroke="{W}" stroke-width="13"/>')
for k, v in KIND.items():
    ART["l-" + k] = v

for k, (css, body) in ART.items():
    name = k if k[:2] in ("w-", "l-") else "g-" + k
    (OUT / f"art-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 380" width="800" height="760"><style>@media (prefers-reduced-motion:no-preference){{{css}}}</style><g fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>',
        encoding="utf-8", newline="\n")
print("ok", len(ART))
