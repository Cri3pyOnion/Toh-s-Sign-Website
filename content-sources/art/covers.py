"""Not used on the site at present: the homepage covers show the flat drawings (art-*.svg). Kept so this set can be made again.
The cover pictures on the homepage license list and its license check card, drawn with light and depth to match the 3D license at the top of the page.
Run from this folder: python -X utf8 covers.py  (writes redesign/assets/images/cover-*.svg). Light comes from the top left in every picture."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "redesign" / "assets" / "images"

def grad(i, stops, v="x1='0' y1='0' x2='1' y2='1'"):
    return f"<linearGradient id='{i}' {v}>" + "".join(f"<stop offset='{o}' stop-color='{c}'/>" for o, c in stops) + "</linearGradient>"

DEFS = {
    "nv": grad("nv", [(0, "#2d63c2"), (.5, "#003784"), (1, "#001d52")]),                      # navy enamel, lit
    "nd": grad("nd", [(0, "#002a6b"), (1, "#00113a")]),                                       # navy in shade
    "gd": grad("gd", [(0, "#ffe9b5"), (.5, "#fbb648"), (1, "#d7861a")]),                      # gold foil, lit
    "gk": grad("gk", [(0, "#d98a1c"), (1, "#9c5c08")]),                                       # gold in shade
    "pp": grad("pp", [(0, "#fffefa"), (.6, "#fbf4e2"), (1, "#e9dfc6")], "x1='0' y1='0' x2='.7' y2='1'"),  # paper
    "pk": grad("pk", [(0, "#ddd0b0"), (1, "#bcab85")]),                                       # paper in shade
    "gl": grad("gl", [(0, "#f2f8ff"), (.5, "#b4d3f8"), (1, "#76a7e7")]),                      # glass
    "wh": grad("wh", [(0, "#ffffff"), (1, "#dbe5f5")]),
    "co": grad("co", [(0, "#ffa27a"), (.5, "#ea5a30"), (1, "#b73c18")]),
    "gr": grad("gr", [(0, "#4dd197"), (.5, "#17935c"), (1, "#0b6a40")]),
    "mt": grad("mt", [(0, "#00143c"), (.32, "#3b73d2"), (.6, "#003784"), (1, "#00123a")], "x1='0' y1='0' x2='1' y2='0'"),  # an upright navy tube
    "mh": grad("mh", [(0, "#3b73d2"), (.45, "#003784"), (1, "#00123a")], "x1='0' y1='0' x2='0' y2='1'"),                  # a level navy tube
    "aw": grad("aw", [(0, "#001233"), (1, "#001233")], "x1='0' y1='0' x2='0' y2='1'").replace("stop-color='#001233'/>", "stop-color='#001233' stop-opacity='.3'/>", 1).replace("stop-color='#001233'/>", "stop-color='#001233' stop-opacity='0'/>", 1),
    "sh": "<radialGradient id='sh'><stop offset='0' stop-color='#001233' stop-opacity='.36'/><stop offset='.6' stop-color='#001233' stop-opacity='.13'/><stop offset='1' stop-color='#001233' stop-opacity='0'/></radialGradient>",
    "hl": "<radialGradient id='hl' cx='.35' cy='.3' r='.75'><stop offset='0' stop-color='#fff' stop-opacity='.95'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></radialGradient>",
    "ds": "<linearGradient id='ds' x1='0' y1='0' x2='1' y2='.4'><stop offset='.35' stop-color='#00265c' stop-opacity='0'/><stop offset='1' stop-color='#00265c' stop-opacity='.42'/></linearGradient>",
}

def svg(name, motion, body):
    used = "".join(d for k, d in DEFS.items() if f"url(#{k})" in body)
    style = f"<style>@media (prefers-reduced-motion:no-preference){{{motion}}}</style>" if motion else ""
    text = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 380" width="800" height="760">{style}<defs>{used}</defs><g stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>'
    text = " ".join(text.split()).replace("> <", "><").replace("'", '"')
    (OUT / f"cover-{name}.svg").write_text(text, encoding="utf-8", newline="\n")
    print(name, len(text))

# ---------- Business premises: a shopfront ----------
stripes = ""
for i in range(7):
    a, b, c, d = 54 + 38.857 * i, 54 + 38.857 * (i + 1), 66 + 35.43 * (i + 1), 66 + 35.43 * i
    top, drop = ("url(#nv)", "#00265c") if i % 2 == 0 else ("url(#wh)", "#cbd8ec")
    stripes += f"<path d='M{a:.1f} 150H{b:.1f}L{c:.1f} 118H{d:.1f}z' fill='{top}'/><path d='M{a:.1f} 150H{b:.1f}v14a{(b - a) / 2:.2f} {(b - a) / 2:.2f} 0 0 1-{b - a:.2f} 0z' fill='{drop}'/>"
svg("premises", ".w{transform-origin:150px 204px;animation:w 4.6s ease-in-out}@keyframes w{28%{transform:rotate(-8deg)}72%{transform:rotate(5deg)}}", f"""
<ellipse cx='206' cy='344' rx='182' ry='15' fill='url(#sh)'/>
<path d='M40 330h326l12-8H54z' fill='#d5e0f1'/><rect x='40' y='330' width='326' height='8' rx='2' fill='#a9b9d4'/>
<path d='M310 60l24-13v270l-24 13z' fill='url(#pk)'/><rect x='70' y='60' width='240' height='270' fill='url(#pp)'/>
<path d='M62 48h256l24-13H86z' fill='#3b73d2'/><rect x='62' y='48' width='256' height='14' fill='url(#nv)'/><path d='M318 48l24-13v14l-24 13z' fill='url(#nd)'/>
<rect x='98' y='72' width='188' height='32' rx='7' fill='#001233' opacity='.18'/><rect x='96' y='69' width='188' height='32' rx='7' fill='url(#nv)'/><circle cx='117' cy='85' r='8' fill='url(#gd)'/><path d='M136 85h86' stroke='#fff' stroke-width='6' opacity='.94'/><path d='M236 85h30' stroke='#8fb9ee' stroke-width='6'/>
<rect x='70' y='150' width='240' height='54' fill='url(#aw)'/>
<rect x='90' y='200' width='120' height='96' rx='6' fill='url(#nd)'/><rect x='96' y='206' width='108' height='84' rx='3' fill='url(#gl)'/><path d='M110 290l40-84h20l-40 84zM152 290l40-84h9l-40 84z' fill='#fff' opacity='.5'/>
<rect x='84' y='294' width='132' height='9' rx='3' fill='url(#wh)'/><rect x='88' y='303' width='124' height='4' fill='#001233' opacity='.12'/>
<g class='w'><path d='M150 206v16' stroke='#00265c' stroke-width='3'/><rect x='115' y='225' width='78' height='38' rx='7' fill='#001233' opacity='.22'/><rect x='111' y='221' width='78' height='38' rx='7' fill='url(#nv)'/><circle cx='130' cy='240' r='7' fill='url(#gd)'/><path d='M146 240h30' stroke='#fff' stroke-width='6'/></g>
<rect x='232' y='198' width='64' height='132' rx='5' fill='url(#nd)'/><rect x='237' y='203' width='54' height='127' rx='3' fill='url(#nv)'/><rect x='245' y='212' width='36' height='44' rx='3' fill='url(#gl)'/><path d='M251 256l19-44h8l-19 44z' fill='#fff' opacity='.5'/>
<rect x='245' y='266' width='36' height='52' rx='3' fill='none' stroke='#6d9be6' stroke-opacity='.55' stroke-width='2'/><circle cx='286' cy='262' r='4' fill='url(#gd)'/><rect x='226' y='326' width='76' height='6' rx='2' fill='url(#wh)'/>
<path d='M54 150H326L314 118H66z' fill='#001233' opacity='.2' transform='translate(3 5)'/>{stripes}<path d='M66 118h248' stroke='#001d52' stroke-width='5'/><path d='M54 150h272' stroke='#fff' stroke-width='2' opacity='.5'/>""")

# ---------- Signboards and advertising: a hanging sign ----------
svg("signs", ".s{transform-origin:236px 90px;animation:s 4.8s ease-in-out}@keyframes s{28%{transform:rotate(-5deg)}72%{transform:rotate(4deg)}}.g{animation:g 4.8s ease-in-out}@keyframes g{0%,20%{transform:translateX(-150px)}70%,100%{transform:translateX(230px)}}", """
<ellipse cx='196' cy='346' rx='150' ry='13' fill='url(#sh)'/>
<ellipse cx='112' cy='339' rx='48' ry='10' fill='url(#nd)'/><ellipse cx='112' cy='334' rx='48' ry='10' fill='url(#nv)'/>
<rect x='102' y='44' width='20' height='290' fill='url(#mt)'/><ellipse cx='112' cy='44' rx='14' ry='5' fill='#3b73d2'/><circle cx='112' cy='31' r='12' fill='url(#gd)'/><circle cx='108' cy='27' r='4' fill='#fff' opacity='.7'/>
<path d='M120 150l66-58' fill='none' stroke='#00265c' stroke-width='8'/><path d='M120 146l62-55' fill='none' stroke='#3b73d2' stroke-width='2' opacity='.7'/>
<rect x='112' y='84' width='226' height='12' rx='6' fill='url(#mh)'/><circle cx='340' cy='90' r='9' fill='url(#gd)'/>
<g class='s'><path d='M186 96v34M286 96v34' stroke='#00265c' stroke-width='4'/>
<rect x='154' y='134' width='176' height='110' rx='12' fill='url(#nd)'/><rect x='148' y='126' width='176' height='110' rx='12' fill='url(#nv)'/><rect x='158' y='136' width='156' height='90' rx='7' fill='url(#pp)'/>
<circle cx='197' cy='183' r='23' fill='url(#gk)'/><circle cx='196' cy='181' r='22' fill='url(#gd)'/><circle cx='189' cy='173' r='7' fill='#fff' opacity='.55'/>
<path d='M234 170h62' stroke='#00357a' stroke-width='9'/><path d='M234 194h40' stroke='#8fb9ee' stroke-width='9'/>
<clipPath id='b'><rect x='148' y='126' width='176' height='110' rx='12'/></clipPath><g clip-path='url(#b)'><path class='g' d='M140 240l54-120h26l-54 120z' fill='#fff' opacity='.3'/></g></g>""")

# ---------- Building and road works: a plan, a pair of compasses and a rolled drawing ----------
svg("works", ".d path{stroke-dasharray:1;animation:d 2.6s ease-out both}@keyframes d{from{stroke-dashoffset:1}}.c{transform-origin:226px 58px;animation:c 4.6s ease-in-out}@keyframes c{28%{transform:rotate(-9deg)}72%{transform:rotate(7deg)}}", """
<ellipse cx='204' cy='344' rx='168' ry='13' fill='url(#sh)'/>
<ellipse cx='196' cy='286' rx='150' ry='12' fill='url(#sh)'/><path d='M70 71h250v186l-26 26H70z' fill='#001233' opacity='.12'/><path d='M66 66h250v188l-28 28H66z' fill='url(#pp)'/><path d='M316 254l-28 28v-18a10 10 0 0 1 10-10z' fill='url(#pk)'/>
<path d='M96 86h152M96 80v12M248 80v12M274 104v146M268 104h12M268 250h12' fill='none' stroke='#eaa138' stroke-width='3'/>
<rect x='110' y='118' width='42' height='24' rx='2' fill='#dcebfd' stroke='#00357a' stroke-width='3'/><rect x='198' y='118' width='34' height='22' rx='2' fill='#dcebfd' stroke='#00357a' stroke-width='3'/><rect x='112' y='208' width='28' height='28' rx='2' fill='#dcebfd' stroke='#00357a' stroke-width='3'/>
<g class='d' fill='none' stroke='#00357a' stroke-width='6'><path pathLength='1' d='M248 164V104H96v146h152v-54'/><path pathLength='1' d='M176 104v52h-30M96 186h56M176 250v-34'/></g><path d='M248 164a32 32 0 0 0-32 32' fill='none' stroke='#8fb9ee' stroke-width='3'/>
<g class='c'><rect x='221' y='30' width='10' height='20' rx='4' fill='url(#nv)'/><path d='M219 60l-34 172 6 12 40-180z' fill='url(#nv)'/><path d='M233 60l36 168-4 12-44-176z' fill='url(#nd)'/><path d='M185 232l6 12-9 14z' fill='#8fa0bd'/><path d='M269 228l-4 12 10 12z' fill='url(#gk)'/><circle cx='226' cy='60' r='13' fill='url(#gk)'/><circle cx='225' cy='58' r='12' fill='url(#gd)'/><circle cx='221' cy='54' r='4' fill='#fff' opacity='.65'/></g>
<rect x='92' y='298' width='236' height='34' rx='17' fill='url(#tb)'/><linearGradient id='tb' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f2f8ff'/><stop offset='.45' stop-color='#a9cbf5'/><stop offset='1' stop-color='#5f92dc'/></linearGradient>
<rect x='150' y='298' width='14' height='34' fill='url(#gd)'/><ellipse cx='320' cy='315' rx='8' ry='17' fill='#eaf3fe'/><ellipse cx='320' cy='315' rx='4' ry='9' fill='none' stroke='#5f92dc' stroke-width='2'/>""")

# ---------- Food, drink and entertainment: a glass and sound levels ----------
bars = ""
for x, h, fill, cap, delay in ((236, 104, "url(#mt)", "#3b73d2", 0), (266, 196, "url(#gb)", "#ffe9b5", .25), (296, 150, "url(#mt)", "#3b73d2", .5), (326, 86, "url(#bb)", "#f2f8ff", .75)):
    bars += f"<g class='b' style='animation-delay:{delay}s'><rect x='{x}' y='{326 - h}' width='22' height='{h}' rx='11' fill='{fill}'/><ellipse cx='{x + 11}' cy='{326 - h + 9}' rx='8' ry='4' fill='{cap}' opacity='.55'/></g>"
svg("fnb", ".b{transform-origin:0 326px;animation:b 2.2s ease-in-out 2}@keyframes b{50%{transform:scaleY(.5)}}.u{animation:u 2.6s ease-in 2 both}@keyframes u{to{transform:translateY(-46px);opacity:0}}", f"""
<linearGradient id='gb' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#d7861a'/><stop offset='.32' stop-color='#ffe9b5'/><stop offset='.62' stop-color='#fbb648'/><stop offset='1' stop-color='#b96f10'/></linearGradient>
<linearGradient id='bb' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#76a7e7'/><stop offset='.32' stop-color='#f2f8ff'/><stop offset='.62' stop-color='#a9cbf5'/><stop offset='1' stop-color='#5f92dc'/></linearGradient>
<ellipse cx='150' cy='338' rx='78' ry='11' fill='url(#sh)'/><ellipse cx='292' cy='336' rx='80' ry='10' fill='url(#sh)'/>
<path d='M96 70h108l-10 92a44 44 0 0 1-88 0z' fill='url(#gl)' opacity='.6'/>
<path d='M101 120h98l-5 42a44 44 0 0 1-88 0z' fill='url(#gd)'/><ellipse cx='150' cy='120' rx='49' ry='7' fill='#ffe9b5'/>
<circle class='u' cx='132' cy='176' r='5' fill='#fff' opacity='.85'/><circle class='u' cx='160' cy='186' r='4' fill='#fff' opacity='.85' style='animation-delay:.5s'/><circle class='u' cx='172' cy='166' r='3.5' fill='#fff' opacity='.85' style='animation-delay:1s'/>
<path d='M96 70h108l-10 92a44 44 0 0 1-88 0z' fill='none' stroke='#00357a' stroke-width='5'/><ellipse cx='150' cy='70' rx='54' ry='8' fill='#f2f8ff' stroke='#00357a' stroke-width='5'/>
<path d='M113 90c-2 34 2 64 14 82' fill='none' stroke='#fff' stroke-width='6' opacity='.75'/>
<rect x='145' y='204' width='10' height='114' fill='url(#mt)'/><ellipse cx='150' cy='323' rx='46' ry='9' fill='url(#nd)'/><ellipse cx='150' cy='318' rx='46' ry='9' fill='url(#nv)'/><ellipse cx='140' cy='316' rx='20' ry='3' fill='#fff' opacity='.3'/>
{bars}""")

# ---------- Food and other safety, first picture: a covered dish ----------
svg("food", ".l{transform-origin:312px 284px;animation:l 4.6s cubic-bezier(.6,0,.3,1)}@keyframes l{0%,15%,100%{transform:none}42%,78%{transform:rotate(15deg) translateY(-24px)}}.k{stroke-dasharray:1;animation:k 4.6s ease both}@keyframes k{0%,42%{stroke-dashoffset:1}60%,100%{stroke-dashoffset:0}}", """
<ellipse cx='200' cy='330' rx='176' ry='16' fill='url(#sh)'/>
<rect x='136' y='304' width='128' height='12' rx='6' fill='url(#gd)'/>
<ellipse cx='200' cy='299' rx='154' ry='19' fill='url(#nd)'/><ellipse cx='200' cy='291' rx='154' ry='19' fill='url(#nv)'/><ellipse cx='200' cy='289' rx='134' ry='13' fill='#001d52' opacity='.45'/>
<circle cx='200' cy='248' r='34' fill='url(#gr)'/><path class='k' pathLength='1' d='M184 249l11 11 21-23' fill='none' stroke='#fff' stroke-width='9'/>
<g class='l'><path d='M88 284a112 112 0 0 1 224 0z' fill='url(#dm)'/><linearGradient id='dm' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#e6f0ff'/><stop offset='.5' stop-color='#9dc0f2'/><stop offset='1' stop-color='#4f83d6'/></linearGradient><path d='M88 284a112 112 0 0 1 224 0z' fill='url(#ds)'/>
<path d='M122 250a84 84 0 0 1 50-68' fill='none' stroke='#fff' stroke-width='11' opacity='.9'/><path d='M132 266a70 70 0 0 1 6-26' fill='none' stroke='#fff' stroke-width='6' opacity='.6'/>
<rect x='78' y='278' width='244' height='14' rx='7' fill='url(#wh)'/><rect x='82' y='288' width='236' height='4' rx='2' fill='#76a7e7' opacity='.55'/>
<rect x='194' y='166' width='12' height='10' fill='url(#gk)'/><circle cx='200' cy='158' r='16' fill='url(#gd)'/><circle cx='194' cy='152' r='5' fill='#fff' opacity='.7'/></g>""")

# ---------- Food and other safety, second picture: a trolley of goods and the world ----------
svg("trade", ".c{animation:c 2.4s ease-in-out 2}@keyframes c{50%{transform:translateX(10px)}}.o{transform-origin:316px 78px;animation:o 4.8s ease-in-out}@keyframes o{28%{transform:rotate(-8deg)}72%{transform:rotate(8deg)}}", """
<radialGradient id='rg' cx='.36' cy='.3' r='.8'><stop offset='0' stop-color='#f2f8ff'/><stop offset='.5' stop-color='#a9cbf5'/><stop offset='1' stop-color='#5f92dc'/></radialGradient>
<ellipse cx='214' cy='340' rx='160' ry='13' fill='url(#sh)'/>
<g class='o'><circle cx='316' cy='78' r='46' fill='url(#rg)'/><g fill='none' stroke='#fff' stroke-width='4' opacity='.9'><ellipse cx='316' cy='78' rx='19' ry='46'/><path d='M270 78h92M279 52q37 14 74 0M279 104q37-14 74 0'/></g><circle cx='298' cy='58' r='16' fill='url(#hl)' opacity='.8'/></g>
<g class='c'><path d='M166 70h70l-16 12h-70z' fill='#ffe9b5'/><rect x='150' y='82' width='70' height='78' fill='url(#gd)'/><path d='M220 82l16-12v76l-16 14z' fill='url(#gk)'/><rect x='179' y='82' width='12' height='40' fill='#fff' opacity='.55'/>
<path d='M240 96h62l-14 10h-62z' fill='#ffb696'/><rect x='226' y='106' width='62' height='54' fill='url(#co)'/><path d='M288 106l14-10v52l-14 12z' fill='#a93513'/>
<path d='M52 98h38l22 60' fill='none' stroke='#00357a' stroke-width='14'/><path d='M54 94h34' fill='none' stroke='#6d9be6' stroke-width='3' opacity='.8'/>
<path d='M104 152h232l-26 112H132z' fill='url(#nv)'/><path d='M104 152h62l-18 112h-16z' fill='#fff' opacity='.1'/>
<path d='M152 176l8 68M198 176l3 68M244 176l-3 68M290 176l-9 68' fill='none' stroke='#8fb9ee' stroke-width='7'/>
<rect x='96' y='140' width='250' height='18' rx='9' fill='url(#mh)'/><path d='M106 145h230' stroke='#8fb9ee' stroke-width='2' opacity='.7'/>
<path d='M132 264l-14 40h196' fill='none' stroke='#00357a' stroke-width='12'/>
<circle cx='140' cy='318' r='21' fill='#00143c'/><circle cx='140' cy='318' r='10' fill='url(#gd)'/><circle cx='300' cy='318' r='21' fill='#00143c'/><circle cx='300' cy='318' r='10' fill='url(#gd)'/><path d='M126 308a18 18 0 0 1 14-9M286 308a18 18 0 0 1 14-9' fill='none' stroke='#3b73d2' stroke-width='3'/></g>""")

# ---------- Industry compliance: a factory with its line running ----------
win = "".join(f"<rect x='{x}' y='222' width='38' height='32' rx='5' fill='url(#{f})'/><path d='M{x + 6} 254l14-32h8l-14 32z' fill='#fff' opacity='.45'/>" for x, f in ((82, "gl"), (138, "gd"), (194, "gl"), (250, "gd")))
teeth = "".join(f"<path d='M{x} 190l70-40 22-12-70 40z' fill='#3b73d2'/><path d='M{x + 70} 150l22-12v40l-22 12z' fill='url(#nd)'/>" for x in (60, 130, 200))
boxes = "".join(f"<g><rect x='{x}' y='276' width='28' height='24' rx='3' fill='url(#pp)'/><path d='M{x + 11} 276h6v10h-6z' fill='#00357a'/><rect x='{x}' y='296' width='28' height='4' fill='#bcab85' opacity='.6'/></g>" for x in (60, 164, 268))
svg("industry", ".s{animation:s 4s ease-out both}@keyframes s{from{transform:translate(0,10px) scale(.5);opacity:0}30%{opacity:1}to{transform:translate(30px,-56px) scale(1.5);opacity:0}}.b{animation:b 1.6s linear,b 3.2s cubic-bezier(.25,.5,.5,1) 1.6s}@keyframes b{from{transform:translateX(0)}to{transform:translateX(104px)}}", f"""
<ellipse cx='204' cy='346' rx='182' ry='14' fill='url(#sh)'/>
<radialGradient id='sm' cx='.4' cy='.35' r='.7'><stop offset='0' stop-color='#fff'/><stop offset='1' stop-color='#bdd2f1'/></radialGradient><g fill='url(#sm)'><circle cx='158' cy='50' r='14'/><circle cx='178' cy='30' r='10'/><circle class='s' cx='150' cy='60' r='15' style='transform-origin:150px 60px'/><circle class='s' cx='150' cy='60' r='11' style='transform-origin:150px 60px;animation-delay:1.3s'/><circle class='s' cx='150' cy='60' r='8' style='transform-origin:150px 60px;animation-delay:2.6s'/></g>
<rect x='130' y='84' width='36' height='100' fill='url(#mt)'/><rect x='130' y='106' width='36' height='11' fill='url(#gd)'/><rect x='123' y='74' width='50' height='15' rx='4' fill='url(#nv)'/><ellipse cx='148' cy='76' rx='20' ry='4' fill='#00123a'/>
{teeth}<path d='M270 190h60l22-12h-60z' fill='#3b73d2'/><path d='M330 190l22-12v140l-22 12z' fill='url(#nd)'/>
<path d='M60 330V190l70-40v40l70-40v40l70-40v40h60v140z' fill='url(#nv)'/><path d='M60 330V190l70-40v40l-30 140z' fill='#fff' opacity='.07'/>
{win}
<rect x='42' y='300' width='316' height='18' rx='9' fill='#00143c'/><path d='M52 304h296' stroke='#3b73d2' stroke-width='2' opacity='.8'/>
<clipPath id='v'><rect x='42' y='260' width='316' height='44'/></clipPath><g clip-path='url(#v)'><g class='b'><g transform='translate(-104 0)'>{boxes}</g>{boxes}</g></g>
{"".join(f"<circle cx='{x}' cy='309' r='5' fill='url(#gd)'/>" for x in range(58, 350, 36))}
<path d='M70 318v14M330 318v14' stroke='#00143c' stroke-width='8'/>""")

# ---------- The license check card: a checklist under a magnifying glass ----------
svg("check", ".k{stroke-dasharray:1;animation:k 1s ease both}@keyframes k{from{stroke-dashoffset:1}}.m{animation:m 4.6s ease-in-out}@keyframes m{30%{transform:translate(-12px,-10px)}70%{transform:translate(6px,4px)}}", """
<ellipse cx='204' cy='350' rx='160' ry='13' fill='url(#sh)'/>
<rect x='98' y='68' width='216' height='276' rx='18' fill='url(#nd)'/><rect x='92' y='62' width='216' height='276' rx='18' fill='url(#nv)'/><path d='M110 62h60l-46 276h-14a18 18 0 0 1-18-18V80a18 18 0 0 1 18-18z' fill='#fff' opacity='.07'/>
<rect x='112' y='90' width='180' height='232' rx='6' fill='#001233' opacity='.2'/><rect x='108' y='86' width='180' height='232' rx='6' fill='url(#pp)'/>
<rect x='150' y='68' width='100' height='22' rx='7' fill='url(#gk)'/><rect x='160' y='40' width='80' height='42' rx='12' fill='url(#gd)'/><circle cx='200' cy='58' r='8' fill='#001d52'/><path d='M168 50a8 8 0 0 1 8-6h20' fill='none' stroke='#fff' stroke-width='3' opacity='.6'/>
<circle cx='142' cy='138' r='17' fill='url(#gr)'/><path class='k' pathLength='1' d='M134 138l6 6 11-12' fill='none' stroke='#fff' stroke-width='5' style='animation-delay:0.5s'/><path d='M174 131h88' stroke='#00357a' stroke-width='8'/><path d='M174 147h54' stroke='#8fb9ee' stroke-width='7'/><circle cx='142' cy='196' r='17' fill='url(#gr)'/><path class='k' pathLength='1' d='M134 196l6 6 11-12' fill='none' stroke='#fff' stroke-width='5' style='animation-delay:1.0s'/><path d='M174 189h70' stroke='#00357a' stroke-width='8'/><path d='M174 205h62' stroke='#8fb9ee' stroke-width='7'/><circle cx='142' cy='254' r='17' fill='url(#gd)'/><path d='M136 249a6 6 0 1 1 9 5.2q-3 1.8-3 4.8' fill='none' stroke='#fff' stroke-width='4'/><circle cx='142' cy='264.5' r='2.4' fill='#fff'/><path d='M174 247h80' stroke='#00357a' stroke-width='8'/><path d='M174 263h44' stroke='#8fb9ee' stroke-width='7'/>
<g class='m'><path d='M318 306l34 34' stroke='#00143c' stroke-width='18'/><path d='M316 302l32 32' stroke='#2d63c2' stroke-width='5' opacity='.8'/>
<circle cx='292' cy='280' r='37' fill='url(#gl)' opacity='.5'/><circle cx='292' cy='280' r='37' fill='none' stroke='url(#gk)' stroke-width='12'/><circle cx='291' cy='278' r='37' fill='none' stroke='url(#gd)' stroke-width='8'/><path d='M270 268a26 26 0 0 1 20-14' fill='none' stroke='#fff' stroke-width='6' opacity='.85'/></g>""")

# ---------- Industry compliance, second picture: a gear, a hard hat and a pass mark ----------
svg("safety", ".g{transform-origin:150px 176px;animation:g 4.6s ease-in-out}@keyframes g{to{transform:rotate(90deg)}}.k{stroke-dasharray:1;animation:k 1s ease .8s both}@keyframes k{from{stroke-dashoffset:1}}", """
<ellipse cx='214' cy='340' rx='170' ry='14' fill='url(#sh)'/>
<g class='g'><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(0 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(45 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(90 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(135 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(180 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(225 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(270 150 176)'/><rect x='137' y='78' width='26' height='30' rx='5' fill='url(#nv)' transform='rotate(315 150 176)'/><path fill-rule='evenodd' d='M150 100a76 76 0 1 0 .1 0zM150 142a34 34 0 1 1-.1 0z' fill='url(#nv)'/><path d='M150 142a34 34 0 1 0 .1 0' fill='none' stroke='#00143c' stroke-width='5' opacity='.5'/><path d='M98 150a58 58 0 0 1 40-36' fill='none' stroke='#6d9be6' stroke-width='5' opacity='.6'/></g>
<rect x='150' y='296' width='212' height='26' rx='13' fill='url(#gk)'/>
<path d='M168 300a88 96 0 0 1 176 0z' fill='url(#gd)'/><path d='M168 300a88 96 0 0 1 176 0z' fill='url(#ds)' opacity='.35'/>
<path d='M240 206h32v94h-32z' fill='#ffe9b5' opacity='.75'/><path d='M236 300v-92a16 16 0 0 1 4-2v94zM272 206a16 16 0 0 1 4 2v92h-4z' fill='#d7861a' opacity='.6'/>
<path d='M190 268a66 70 0 0 1 34-50' fill='none' stroke='#fff' stroke-width='9' opacity='.8'/>
<rect x='144' y='290' width='224' height='24' rx='12' fill='url(#gd)'/><path d='M158 296h196' stroke='#fff' stroke-width='3' opacity='.6'/>
<circle cx='330' cy='250' r='36' fill='#fff'/><circle cx='330' cy='250' r='30' fill='url(#gr)'/><path class='k' pathLength='1' d='M316 251l10 10 19-21' fill='none' stroke='#fff' stroke-width='8'/>""")
