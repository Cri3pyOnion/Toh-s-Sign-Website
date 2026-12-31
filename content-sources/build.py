"""Builds the whole website: every page in English and Chinese, plus robots.txt and sitemap.xml.
Run from the project folder: python -X utf8 content-sources/build.py
Wording lives in the *_content.py files, site_text.py, about_text.json and parts/. This file holds only the layout."""
import json, re, sys, time
from html import escape
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse
HERE = Path(__file__).parent
OUT = HERE.parent / "redesign"
sys.path.insert(0, str(HERE))
import license_pages
from check_content import ALSO, KINDS, WHERE, T as CHECK
from directory import SEARCH, directory, labels
from site_text import *

# The address the site is published at, ending in a slash. The sharing tags, robots.txt and sitemap.xml use it. Change it when the site moves.
SITE = "https://cri3pyonion.github.io/Toh-s-Sign-Website/try/6th-design/"
# Raise the number whenever a style or script file changes, so returning visitors get the new one.
VERSION = 3

ARROW = '<svg class="ar" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4"/></svg>'
STARS = '<span class="stars" aria-hidden="true">' + '<svg viewBox="0 0 20 20"><path d="M10 1.500l2.600 5.500 6 .8-4.400 4.200 1.100 6L10 15.100 4.700 18l1.100-6L1.400 7.800l6-.8z"/></svg>' * 5 + "</span>"
LENS = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="M11 11l4 4"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'

# Agencies named by their initials: the full name shows on hover and is read out by some screen readers. Only names the site spells out in its own text.
FULL = {
    "": {"DOSH": "Department of Occupational Safety and Health", "DOE": "Department of Environment", "CIDB": "Construction Industry Development Board", "MOTAC": "Ministry of Tourism, Arts and Culture", "MIDA": "Malaysian Investment Development Authority", "MITI": "Ministry of Investment, Trade and Industry"},
    "-zh": {"DOSH": "职业安全与卫生局", "DOE": "环境局", "CIDB": "建筑工业发展局", "MOTAC": "旅游、艺术及文化部", "MIDA": "马来西亚投资发展局"},
}
LIMIT = {"": 170, "-zh": 85}  # about the longest description a search result shows in full


def abbr(label, z):
    if z:
        label = re.sub(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])(?=[\u4e00-\u9fff])", " ", label)
    return re.sub(rf"\b({'|'.join(FULL[z])})\b", lambda m: f'<abbr title="{FULL[z][m[1]]}">{m[1]}</abbr>', label)


def short(text, z):
    """The description, cut back to whole sentences that fit a search result. The first sentence always stays."""
    parts = [x for x in re.split(r"(?<=。)" if z else r"(?<=[.?!])\s+", text) if x]
    out = parts[0]
    for x in parts[1:]:
        if len(out) + len(x) + (0 if z else 1) > LIMIT[z]:
            break
        out += ("" if z else " ") + x
    return out


SKIP = re.compile(r'(<(?:script|style|title|textarea|option)\b.*?</(?:script|style|title|textarea|option)>|<!--.*?-->|<span class="nb">.*?</span>|<[^>]+>)', re.S)
WORD = re.compile(r"(?<![\w@./-])[A-Za-z]{2,9}(?:-[A-Za-z]{2,9}){1,2}(?![\w@/-]|\.\w)")
GAP = re.compile(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9%+])(?=[\u4e00-\u9fff])")


def keep_words(body, z):
    """Hyphenated words stay on one line; Chinese pages get a space between Chinese and Latin words or numbers."""
    parts = SKIP.split(body)
    if z:
        parts = [x if k % 2 else GAP.sub(" ", x) for k, x in enumerate(parts)]
    out = "".join(x if k % 2 else WORD.sub(r'<span class="nb">\g<0></span>', x) for k, x in enumerate(parts))
    return re.sub(r'([(“‘（「]*)<span class="nb">([^<]*)</span>([,.;:!?)”’，。、；：！？）」]*)', r'<span class="nb">\1\2\3</span>', out)


def wa(text):
    return f"{WA}?text={quote(text, safe='')}"


def ext(href, words, cls=""):
    return f'<a{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} href="{href}" rel="noopener" target="_blank">{words}</a>'


def write(p, s):
    for _ in range(6):  # Windows now and then refuses a write for a moment
        try:
            return p.write_text(s, encoding="utf-8", newline="\n")
        except OSError:
            time.sleep(0.5)
    raise OSError(p)


home_of = lambda z: "zh.html" if z else "./"
listed = []


def page(z, name, title, desc, main, css="page", js=(), body="", dock="", whole_title=False):
    """One finished page: head, menu, the given content, footer."""
    c, home, o = CHROME[z], home_of(z), "" if z else "-zh"
    file = {"": "index.html", "-zh": "zh.html"}[z] if name == "index" else f"{name}{z}.html"
    en, zh = ("./", "zh.html") if name == "index" else (f"{name}.html", f"{name}-zh.html")
    other, olang = (en, "en") if z else (zh, "zh-Hans")
    desc, full = escape(short(re.sub(r"<[^>]+>", "", desc), z)), title if whole_title else f"{title} · Toh’s Sign"
    url = "" if file == "index.html" else file
    share = "" if name == "404" else f'''
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Toh’s Sign">
  <meta property="og:locale" content="{"zh_CN" if z else "en_US"}">
  <meta property="og:title" content="{full}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}{url}">
  <meta property="og:image" content="{SITE}assets/images/share-{"zh" if z else "en"}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{"Toh’s Sign：执照一站式咨询" if z else "Toh’s Sign: licensing one-stop consultancy"}">
  <meta name="twitter:card" content="summary_large_image">'''
    cur = lambda f: ' aria-current="page"' if f == file else ""
    groups = "".join(f'<details class="mg" open><summary>{t}</summary><ul>' + "".join(f'<li><a href="{f}"{cur(f)}>{abbr(l, z)}</a></li>' for f, l in items) + "</ul></details>" for _k, t, items in directory(z))
    inside = name.startswith(("service-", "guide-", "license-", "check"))
    head = f'''<!doctype html>
<html lang="{c["html"]}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title>
  <meta name="description" content="{desc}">{share}
  <!-- Security: only this site may load anything. -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; media-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="theme-color" content="#04041c">
  <meta name="color-scheme" content="dark">
  <!-- Temporary preview: keep search engines away. Remove when this goes live on tohssign.com. -->
  <meta name="robots" content="noindex, nofollow">
  <link rel="alternate" hreflang="en" href="{en}">
  <link rel="alternate" hreflang="zh-Hans" href="{zh}">
  <script src="head.js?v={VERSION}"></script>
  <link rel="preload" href="assets/fonts/sora.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="icon" type="image/png" href="assets/images/mark-informatic.png">
  <link rel="stylesheet" href="site.css?v={VERSION}">
  <link rel="stylesheet" href="{css}.css?v={VERSION}">
</head>
'''
    lang = f'<a class="lang" href="{other}" hreflang="{olang}" lang="{olang}" aria-label="{"English" if z else "中文"}"><span{"" if z else " class=on"}>EN</span> | <span{" class=on" if z else ""}>中文</span></a>'
    s = f'''<body class="{body or name}">
<a class="skip" href="#main">{c["skip"]}</a>
<canvas id="bg" width="320" height="200" aria-hidden="true"></canvas><div id="grain"></div>
<header class="bar" id="bar"><a class="logo" href="{home}" aria-label="{c["home"]}"><img src="assets/images/logo-light.png" alt=""></a>
<button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="panel" data-open="{c["menu"]}" data-close="{c["close"]}">{c["menu"]}</button>
<nav class="nav" aria-label="{c["menu"]}"><div class="mid"><button type="button" id="services-btn"{' class="on"' if inside else ""} aria-expanded="false" aria-controls="panel">{c["services"]}</button><a href="about{z}.html"{cur(f"about{z}.html")}>{c["about"]}</a><a href="contact{z}.html"{cur(f"contact{z}.html")}>{c["contact"]}</a></div>{lang}{ext(wa(c["wa_text"]), c["wa"], "btn gold wa")}</nav></header>
<div class="panel" id="panel"><div class="panel-in"><p class="panel-links"><a href="about{z}.html">{c["about"]}</a><a href="contact{z}.html">{c["contact"]}</a>{lang}</p>
<div class="mgs">{groups}</div>
<p class="panel-end"><a href="{home}#search">{LENS}{c["find_all"]}</a><a href="check{z}.html">{c["check"]} {ARROW}</a>{ext(wa(c["wa_text"]), c["wa"], "btn gold")}</p></div></div>
{main}
<footer class="foot"><img class="foot-city" src="assets/city/city.webp" width="1920" height="540" alt="" loading="lazy">
<div class="w foot-in"><div class="foot-brand"><img src="assets/images/logo-light.png" alt="Toh’s Sign" loading="lazy"><p>{c["f_line"]}</p>{ext(wa(c["wa_text"]), "016-439 7178", "foot-big")}</div>
<nav aria-labelledby="f1"><h2 id="f1">{c["services"]}</h2><ul>{"".join(f'<li><a href="{home}#dir-{k}">{t}</a></li>' for k, t, _i in directory(z))}</ul></nav>
<nav aria-labelledby="f2"><h2 id="f2">{c["f_company"]}</h2><ul>{"".join(f'<li><a href="{f}{z}.html{h}">{t}</a></li>' for f, h, t in c["f_links"][:4])}<li>{ext("https://www.facebook.com/tohssignlicense.my", "Facebook")}</li>{"".join(f'<li><a href="{f}{z}.html{h}">{t}</a></li>' for f, h, t in c["f_links"][4:])}</ul></nav>
<div><h2>{c["f_contact"]}</h2><ul><li>{ext(wa(c["wa_text"]), "WhatsApp 016-439 7178")}</li><li><a href="tel:+60391082871">{c["call"]} 03-9108 2871</a></li><li><a href="mailto:info@tohssign.my">info@tohssign.my</a></li></ul>
<address lang="en">{ADDRESS}</address>{hours(c)}</div></div>
<div class="w legal"><p>{LEGAL}</p>{hold(c)}</div></footer>
{dock or ext(wa(c["wa_text"]), WA_ICON + f'<span>{c["chat"]}</span>', "float")}
'''
    s = keep_words(s, z)
    s = re.sub(r"<h[12][ >].*?</h[12]>", lambda m: m[0].replace("Toh’s Sign", "Toh’s\u00a0Sign"), s, flags=re.S)  # the name stays on one line in a heading
    if name == "404":  # shown at any address, so its links start from the folder the site is published in
        head, s = (re.sub(r'\b(href|src|srcset)="(?!#|/|https?:|mailto:|tel:|data:)([^"]*)"', lambda m: f'{m[1]}="{urljoin(urlparse(SITE).path, m[2])}"', x) for x in (head, s))
    scripts = "".join(f'<script src="{urlparse(SITE).path if name == "404" else ""}{x}.js?v={VERSION}" defer></script>\n' for x in ("site", *js))
    write(OUT / file, head + s + scripts + "</body>\n</html>\n")
    if name != "404":
        listed.append((url, z))


def hours(c, cls="hours"):
    return f'<dl class="{cls}" aria-label="{c["hours_h"]}">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["hours"]) + "</dl>"


def cta(z, text=None, link=None):
    c = CHROME[z]
    return f'<section class="cta" aria-label="{c["cta_btn"]}"><div class="w"><p>{text or c["cta"]}</p>{ext(link or wa(c["wa_text"]), c["cta_btn"], "btn gold big")}</div></section>'


def portraits(people):
    """The team as a deck of cards: the founder stays in the middle, the others move round on both sides (site.js)."""
    return ('<ul class="deck faces" id="faces">' + "".join(f'<li data-slot="{(0, 1, 2, *[9] * (len(people) - 5), -2, -1)[i]}"><img src="assets/team/{f}.webp" width="480" height="797" alt="{n}" loading="lazy"><div><b>{n}</b><span>{r}</span></div></li>' for i, (f, n, r) in enumerate(people)) + "</ul>")


def hold(c):
    """Stops and starts everything that moves by itself (site.js)."""
    return f'<button class="pause" type="button" aria-label="{c["pause"]}" data-pause="{c["pause"]}" data-play="{c["play"]}" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 2.5h3v11h-3zM9.500 2.500h3v11h-3z"/></svg></button>'


def flips(c):
    chev = lambda d: f'<svg viewBox="0 0 16 16" aria-hidden="true"><path d="{d}"/></svg>'
    return f'<div class="flip" hidden>{hold(c)}<button type="button" data-to="-1" aria-label="{c["prev"]}">{chev("M10 3L5 8l5 5")}</button><button type="button" data-to="1" aria-label="{c["next"]}">{chev("M6 3l5 5-5 5")}</button><p class="vh" role="status"></p></div>'




PIN3 = '<svg viewBox="0 0 60 78"><defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE8A3"/><stop offset=".45" stop-color="#F2CA63"/><stop offset="1" stop-color="#B98320"/></linearGradient></defs><path fill="url(#pg)" d="M30 2C14.500 2 3 13.500 3 28.500 3 47 24 66 30 76c6-10 27-29 27-47.500C57 13.500 45.500 2 30 2z"/><path fill="#00022E" d="M20 20h20v20H20z" transform="rotate(45 30 30)"/></svg>'


def reach(z):
    """WhatsApp, call and email, on the homepage and the contact page."""
    c = CHROME[z]
    return f'''<a class="touch-wa" href="{wa(c["wa_text"])}" rel="noopener" target="_blank"><span>WhatsApp</span><b>016-439 7178</b>{ARROW}</a>
<a href="tel:+60391082871"><span>{c["call"]}</span><b>03-9108 2871</b>{ARROW}</a>
<a href="mailto:info@tohssign.my"><span>{c["email"]}</span><b>info@tohssign.my</b>{ARROW}</a>'''


# ---------- Homepage ----------
def home(z):
    h, c, names, other = HOME[z], CHROME[z], labels(z), labels("" if z else "-zh")
    pid = lambda f: f[:-len(z + ".html")]
    groups = directory(z)
    trusted = "".join(f'<li><img class="t-{f}" src="assets/trusted/{f}.webp" width="{w}" height="{hh}" alt="{n}"></li>' for f, n, w, hh in TRUSTED)
    figures = "".join(f"<div><dt>{t}</dt><dd>{n}</dd></div>" for n, t in h["figures"])
    kind = lambda k, t, items: (f'<div class="kind" id="dir-{k}" data-key="{k}"><h3><button type="button" aria-expanded="false" aria-controls="list-{k}">{t}</button></h3><p>{h["n"].format(n=len(items))}</p><svg class="chev" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5"/></svg>'
                                f'<div class="kl" id="list-{k}"><ul class="n{len(items)}">' + "".join(f'<li data-find="{escape(SEARCH[pid(f)])} {escape(other[pid(f)])}"><a href="{f}"><span>{abbr(l, z)}</span></a></li>' for f, l in items) + "</ul></div></div>")
    lists = "".join('<div class="krow">' + "".join(kind(*g) for g in groups[i:i + 3]) + "</div>" for i in (0, 3))
    steps = "".join(f"<li><h3><button type=\"button\">{a}</button></h3><p><span>{b}</span></p></li>" for a, b, _t in h["steps"])
    tags = "".join(f'<span class="tag t{i}">{t}</span>' for i, (_a, _b, t) in enumerate(h["steps"]))
    rows = "".join(f'<div class="rw r{i}"><i></i><i></i><svg viewBox="0 0 16 16"><path d="M2 8.500l4 4 8-9"/></svg></div>' for i in range(7))
    face = ["plum", "ink", "rose", "blue", "slate", "ink", "rose", "violet", "blue", "plum", "slate"]
    revs = "".join(f'<li class="rv"><a href="https://share.google/{link}" rel="noopener" target="_blank"><span class="rv-who"><span class="rv-face {face[i]}" aria-hidden="true">{n[0].upper()}</span><b>{n}</b><small>{(zh if z else en)[0]} · {h["rev_tag"]}</small><img src="assets/images/google-g.svg" width="24" height="24" alt="Google"></span>{STARS}<span class="vh">{h["stars"]}</span><p>{(zh if z else en)[1]}</p><span class="go">{h["rev_read"]}<span class="vh">{h["rev_by"].format(n=n)}</span> {ARROW}</span></a></li>' for i, (n, link, en, zh) in enumerate(REVIEWS))
    said = "".join(f'<li><span>{t}</span><b data-n="{n}">{n}</b><span class="vh"> {h["said_n"].format(n="")}</span><i class="m{n}"></i></li>' for t, n in h["said"])
    main = f'''<main id="main">
<!-- The front page: Kuala Lumpur in 3D (a film joined with its cut-out shape in home.js), the headline and six clients. -->
<section class="hero" aria-labelledby="hero-title">
<div class="city"><picture><source media="(max-width:560px)" srcset="assets/city/city-phone.webp"><img src="assets/city/city.webp" alt="{h["city"]}" fetchpriority="high"></picture><canvas id="film" width="1920" height="540" aria-hidden="true"></canvas></div>
<div class="frame"></div>
{hold(c)}
<div class="intro"><div class="say"><h1 id="hero-title"><span class="big">{h["big"]}</span> <span class="au">{h["gold"]}</span></h1><p>{h["lead"]}</p><a class="btn gold" href="#contact">{h["btn"]}</a></div>
<div class="trust"><h2>{h["trusted"]}</h2><ul class="six">{trusted}</ul></div></div>
</section>
<section class="fig" aria-label="{h["figures_h"]}"><div class="w"><dl>{figures}</dl></div></section>

<!-- Find your license: six cards, each with its own 3D object (shapes.js). A card opens when pointed at, tapped or chosen from the keyboard: its object steps away and the names take the whole card. Without the script it is a plain list. -->
<section class="find" id="services" aria-labelledby="find-title"><div class="w">
<div class="find-top" id="search"><div><h2 id="find-title">{h["find_h"]}</h2><p class="sub">{h["find_p"]}</p><p class="help">{h["help"]} <a href="check{z}.html">{h["help_a"]}</a></p></div>
<div class="q" hidden><label>{LENS}<span class="vh">{h["find"]}</span><input id="q" type="search" placeholder="{h["find_ph"]}" autocomplete="off"></label>
<div class="res" id="res" hidden data-many="{h["many"]}" data-one="{h["one"]}"><p role="status"></p><ul></ul><div class="none" hidden><p>{h["none"]}</p><a class="btn gold" href="{WA}" data-text="{h["none_wa"]}" rel="noopener" target="_blank">{h["none_btn"]}</a><a class="lk" href="check{z}.html">{h["help_a"]} {ARROW}</a></div></div></div></div>
<div class="kinds" id="kinds"><canvas id="shape" aria-hidden="true"></canvas>{lists}</div>
</div></section>

<!-- How a case runs: an application that goes through six steps as you scroll. -->
<section class="prom pin" id="why" aria-labelledby="why-title"><div class="in" id="doc" data-s="0"><div class="w pg-w"><div class="pw"><h2 id="why-title">{h["why_h"]}</h2><p class="sub">{h["why_p"]}</p><ol class="steps" id="steps">{steps}</ol></div>
<div class="desk" aria-hidden="true"><div class="rig"><div class="pg b2"></div><div class="pg b1"></div><div class="pg sh"><b>{h["paper"]}</b>{rows}</div><div class="scan"></div>{tags}<div class="seal">{h["seal"]}</div></div></div></div></div></section>

<!-- Google reviews: the rating counts up beside a moving wall of reviews. The lines are our own summaries; each card opens the client’s own review. -->
<section class="rev" id="reviews" aria-labelledby="rev-title"><div class="w rev-in"><div class="rate"><h2 id="rev-title">{h["rev_h"]}</h2>
<p class="score"><b id="score">4.9</b><span>{h["rev_out"]}</span></p>{STARS}<p class="sub">{h["rev_count"]}</p>
<h3>{h["said_h"]}</h3><ul class="said" id="said">{said}</ul>{ext(ALL_REVIEWS, h["rev_all"], "btn gold big")}<p class="src"><span>{h["rev_asof"]}</span>{hold(c)}</p></div>
<div class="wall" id="wall"><ul class="revs">{revs}</ul></div></div></section>

<section class="team" id="team" aria-labelledby="team-title"><div class="w"><div class="dh"><h2 id="team-title">{h["team_h"]}</h2>{flips(c)}</div>{portraits([(f, n, r) for (f, n), r in zip(TEAM, h["roles"])])}
<div class="team-end"><p>{h["team_p"]}</p><p class="acts"><a class="btn out big" href="about{z}.html">{h["team_a"]}</a><a class="lk" href="about{z}.html#careers">{h["team_b"]} {ARROW}</a></p></div></div></section>

<section class="con" id="contact" aria-labelledby="con-title"><div class="w"><h2 id="con-title">{h["con_h"]}</h2><p class="con-p">{h["con_p"]}</p>
<div class="touch">{reach(z)}
<div><h3>{CONTACT[z]["office"]}</h3><address lang="en">{ADDRESS}</address></div>
<div><h3>{c["hours_h"]}</h3>{hours(c)}</div></div></div></section>
</main>'''
    page(z, "index", h["title"], h["desc"], main, css="home", js=("shapes", "home"), body="home", whole_title=True)


# ---------- License pages ----------
def block(kind, items, t, name, link, d):
    if kind == "p":
        return "".join(f'<p class="say">{x}</p>' for x in items)
    if kind == "h3":
        return f"<h3>{items}</h3>"
    if kind == "ticks":
        return f'<ul class="ticks{" many" if len(items) > 4 else ""}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
    if kind == "steps":
        return '<ol class="way">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ol>"
    if kind == "rows":
        return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"
    if kind == "faq":
        return '<div class="faq">' + "".join(f"<details><summary><span>{q}</span></summary><p>{a}</p></details>" for q, a in items) + "</div>"
    if kind == "docs":
        k, groups = 0, ""
        for title, docs in items:
            li = ""
            for x in docs:
                k += 1
                li += f'<li><input type="checkbox" id="doc-{k}"><label for="doc-{k}">{x}</label></li>'
            groups += '<div class="dg">' + (f"<h3>{title}</h3>" if title else "") + f"<ul>{li}</ul></div>"
        return (f'<div class="docs" data-docs{" data-pick" if d.get("pick") else ""} data-intro="{escape(t["docs_intro"].format(name))}" data-have="{escape(t["have"])}" data-missing="{escape(t["missing"])}" data-count-text="{escape(t["count"])}" data-group-text="{escape(t["group"])}">'
                f'<div class="docs-side"><p>{d.get("docs_lead") or t["docs_lead"]}</p><div class="docs-foot" hidden><p class="docs-count" data-docs-count></p><i class="docs-bar"></i><a class="btn gold big" data-docs-send href="{link}" rel="noopener" target="_blank">{t["send"]}</a><p class="note">{t["docs_note"]}</p></div></div>'
                f'<div class="sheet"><p class="sheet-h" aria-hidden="true">{name}</p>{groups}</div></div>')
    raise ValueError(kind)


def licenses(z):
    t, c, names, content = license_pages.T[z], CHROME[z], labels(z), license_pages.pages(z)
    link_names = lambda s: re.sub(r"\[\[([\w-]+)\]\]", lambda x: f'<a href="{x[1]}{z}.html">{names[x[1]]}</a>', s)
    for key, title, items in directory(z):
        for i, (file, name) in enumerate(items):
            pid = file[:-len(f"{z}.html")]
            d, link = content[pid], None
            link = wa(d["wa"])
            secs = toc = ""
            for sid, head, blocks in d["sections"]:
                head = head or t["h"][sid]
                html = "".join(block(k, x, t, name, link, d) for k, x in blocks)
                secs += f'<section id="{sid}" class="s-{sid}"><h2>{head}</h2><div class="s-in">{html}</div></section>\n'
                toc += f'<a href="#{sid}">{t["bar"].get(head) or t["bar"].get(sid, head)}</a>'
            near = [items[(i + k) % len(items)] for k in range(1, min(4, len(items)))]
            rel = "".join(f'<li><a href="{p}"><span>{abbr(l, z)}</span> {ARROW}</a></li>' for p, l in near)
            main = f'''<main id="main">
<section class="top" aria-labelledby="title"><div class="w top-in"><div>
<nav class="crumb" aria-label="{t["crumb"]}"><a href="{t["home"]}#services">{t["services"]}</a><span aria-hidden="true">/</span><a href="{t["home"]}#dir-{key}">{title}</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>
<h1 id="title">{name}</h1><p class="lead">{d["lead"]}</p>
<p class="acts">{ext(link, t["ask"], "btn gold big")}<a class="lk" href="check{z}.html">{t["check"]} {ARROW}</a></p></div>
<canvas class="obj" data-shape="{key}" data-hot="{i}" aria-hidden="true"></canvas></div>{hold(c)}</section>
<div class="w body">
{secs}<section id="related" class="s-related"><h2>{t["related"]}</h2><div class="s-in"><ul class="near">{rel}</ul><a class="lk" href="{t["home"]}#services">{t["all"]} {ARROW}</a></div></section>
</div>
{cta(z, d.get("cta", t["cta"]), link)}
</main>'''
            dock = f'''<div class="dock"><nav id="dock" aria-label="{t["toc"]}">{toc}<a href="#related">{t["bar"].get("related", t["related"])}</a></nav>{ext(link, WA_ICON + "<span>WhatsApp</span>", "btn gold")}<a class="btn call" href="tel:+60391082871">{t["call"]}<span class="vh"> 03-9108 2871</span></a></div>'''
            page(z, pid, name, d["lead"], link_names(main), js=("shapes", "page"), body="license", dock=dock)


# ---------- License check ----------
def check(z):
    t, names = CHECK["zh" if z else "en"], labels(z)
    qs = ""
    for n, (name, legend, multi, opts) in enumerate(t["q"], 1):
        kind = "checkbox" if multi else "radio"
        boxes = {v: f'<label class="ck-opt"{f" data-for={chr(34)}{only[0]}{chr(34)}" if only and only[0] else ""}><input type="{kind}" name="{name}" value="{v}"><span>{lab}</span></label>' for v, lab, *only in opts}
        if multi:
            assert sorted([v for _, vs in KINDS for v in vs.split()] + ["none"]) == sorted(boxes)
            o = '<div class="ck-opts is-grouped">' + "".join(f'<div class="ck-group" role="group" aria-labelledby="ck-{k}"><p class="ck-kind" id="ck-{k}">{t["kinds"][k]}</p><div class="ck-set">{"".join(boxes[v] for v in vs.split())}</div></div>' for k, vs in KINDS) + f'<div class="ck-group"><div class="ck-set">{boxes["none"]}</div></div></div>'
        else:
            o = f'<div class="ck-opts">{"".join(boxes.values())}</div>'
        role = "" if multi else ' role="radiogroup"'
        qs += (f'<fieldset class="ck-q" data-q="{name}"{role} aria-describedby="ck-hint-{name} ck-need" data-short="{t["short"][name]}" data-need="{t["needm"] if multi else t["need"]}"{"" if n == 1 else " hidden"}>'
               f'<legend tabindex="-1"><span class="ck-step">{t["step"].format(n=n)}</span>{legend}</legend><p class="ck-hint" id="ck-hint-{name}">{t["hint"][name]}</p>{o}</fieldset>\n')
    rs = "".join(f'<li class="ck-r" data-rule="{rule}" hidden><h3><a href="{pg}{z}.html{f"#{a}" if a else ""}">{names[pg]}</a></h3><p>{why}</p><span class="ck-more" aria-hidden="true">{t["read"]} {ARROW}</span></li>\n' for rule, _art, why, pg, a in t["r"])
    st = "".join(f'<p data-stage="{k}" hidden>{x}</p>' for k, x in t["st"])
    wh = "".join(f'<p data-where="{k}" hidden>{x}</p>' for k, x in WHERE["zh" if z else "en"])
    also = "".join(f'<li data-rule="{rule}" hidden><a href="{pg}{z}.html">{names[pg]}</a></li>' for rule, pg in ALSO)
    svc = "".join(f'<li><a href="{p}{z}.html">{n}</a></li>' for p, n in names.items())
    main = f'''<main id="main">
<!-- Four questions, one at a time (check.js). Everything shown is written here; the script only shows and hides. The object beside them comes together with each answer. -->
<section class="top ck" aria-labelledby="ck-title">{hold(CHROME[z])}<div class="w">
<header class="ck-head"><h1 id="ck-title">{t["h1"]}</h1><p class="lead">{t["lead"]}</p><noscript><p class="lead">{t["nojs"]}</p></noscript></header>
<noscript><ul class="near">{svc}</ul></noscript>
<div class="ck-body"><form class="ck-form" data-sep="{"；" if z else "; "}" data-intro="{escape(t["intro"])}" data-answers="{escape(t["a_lab"])}" data-results="{escape(t["r_lab"])}">
{qs}<div class="ck-nav"><p class="ck-need" id="ck-need" role="alert"></p><button class="btn out big ck-back" type="button" data-back="{t["back"]}" data-keep="{t["keep"]}" hidden>{t["back"]}</button><button class="btn gold big ck-next" type="button" data-next="{t["next"]}" data-see="{t["see"]}">{t["next"]}</button></div>
</form><canvas class="obj" data-shape="premises" data-check aria-hidden="true"></canvas></div>
<div class="ck-result" hidden><h2 tabindex="-1">{t["r_h"]}</h2>
<section class="ck-yours" aria-label="{t["yours"]}"><button class="ck-fold" type="button" aria-expanded="false" aria-controls="ck-yours">{t["yours"]}<span>{t["change"]}</span></button><dl id="ck-yours" data-change="{t["change"]}"></dl></section>
<div class="ck-act"><div class="ck-note"><strong>{t["r_stage"]}</strong>{st}</div><div class="ck-note"><strong>{t["w_h"]}</strong>{wh}</div><a class="btn gold big ck-send" href="{WA}" rel="noopener" target="_blank">{t["send"]}</a></div>
<ol class="ck-list">
{rs}</ol>
<div class="ck-also" hidden><h3>{t["also"]}</h3><p>{t["also_p"]}</p><ul>{also}</ul></div>
<div class="ck-end"><a class="btn gold big ck-send" href="{WA}" rel="noopener" target="_blank">{t["send"]}</a><button class="btn out big ck-again" type="button">{t["again"]}</button><p>{t["r_note"]}</p><p><a class="lk" href="{home_of(z)}#services">{t["more"]} {ARROW}</a></p></div></div>
</div></section>
</main>'''
    page(z, "check", t["title"], t["desc"], main, js=("shapes", "page", "check"))


# ---------- About, contact, legal pages, not found ----------
def about(z):
    a, d, c = ABOUT[z], json.loads((HERE / "about_text.json").read_text(encoding="utf-8"))[z], CHROME[z]
    facts = "".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x, y in d["facts"])
    cos = "".join(f'<article class="co"><img src="{k["img"]}" width="192" height="192" alt="" loading="lazy"><p class="co-kind">{k["kind"]} · {k["est"]}</p><h3>{k["name"]}</h3><p>{k["reg"]} {k["num"]}</p><p class="co-text">{k["text"]}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in k["list"])}</ul></article>' for k in d["cos"])
    people = [(Path(i).stem, n, r) for i, n, r in d["members"]]
    logo = {n: Path(f"{f}").stem for n, f in zip(CLIENTS, CLIENT_FILES)}
    tiles = [f'<li><img src="assets/clients/{f}.webp" width="640" height="320" alt="{n}" loading="lazy"></li>' for n, f in logo.items()]
    main = f'''<main id="main">
<section class="top ab-top" aria-labelledby="title"><div class="w"><h1 id="title">{a["h1"]}</h1><p class="lead">{d["lead"]}</p></div>{hold(c)}</section>
<section class="ab-say"><div class="w">{"".join(f"<p>{x}</p>" for x in d["paras"])}</div></section>
<section class="ab-facts"><div class="w"><dl>{facts}</dl></div></section>
<section class="ab-cos" id="companies" aria-labelledby="cos"><div class="w"><h2 id="cos">{d["cos_title"]}</h2><div class="cos">{cos}</div></div></section>
<section class="ab-team" id="team" aria-labelledby="mem"><div class="w"><div class="dh"><h2 id="mem">{d["mem_title"]}</h2>{flips(c)}</div>{portraits(people)}</div></section>
<section class="ab-cl" id="clients" aria-labelledby="cl"><div class="w"><div class="dh"><h2 id="cl">{a["clients_h"]}</h2>{hold(c)}</div><p>{a["clients_p"]}</p></div><div class="run"><ul>{"".join(tiles[:20])}</ul><ul>{"".join(tiles[20:])}</ul></div></section>
<section class="ab-work" id="careers" aria-labelledby="work"><div class="w"><div><h2 id="work">{d["cr_title"]}</h2><p class="lead">{d["cr_lead"]}</p><p>{d["cr_team"]}</p></div><ul class="roles">{"".join(f"<li>{x}</li>" for x in d["roles"])}</ul>
<div class="apply"><h3>{d["ap_title"]}</h3><p>{d["ap_text"]}</p><a class="btn gold big" {d["ap_btn"][0]}>{d["ap_btn"][1]}</a></div></div></section>
{cta(z)}
</main>'''
    page(z, "about", a["title"], a["desc"], main, js=("page",))


def contact(z):
    """A short form writes the WhatsApp message, and the 3D phone beside it shows it being written (contact.js). Then the direct ways, the map and what to have ready."""
    k, c = CONTACT[z], CHROME[z]
    topics = [t for _k, t, _i in directory(z)] + [k["unsure"]]
    fields = "".join(f'<label class="f-{name}"><span>{q}</span><select name="{name}"><option value="">{k["choose"]}</option>{"".join(f"<option>{o}</option>" for o in (opts or topics))}</select></label>\n' for (name, _q, opts), q in zip(k["q"], k["fields"]))
    now = f'data-open="{k["open"]}" data-closed="{k["closed"]}"'
    main = f'''<main id="main">
<section class="top ct-top" aria-labelledby="title"><div class="w ask-w"><div><h1 id="title">{k["h1"]}</h1><p class="lead">{k["lead"]}</p><noscript><p class="lead">{k["nojs"]}</p></noscript>
<form class="ask">
{fields}<label class="f-more"><span>{k["more"]}</span><textarea name="more" rows="2" maxlength="400" placeholder="{k["more_ph"]}"></textarea></label>
<div class="ask-go"><a class="btn gold big ct-go" href="{WA}" rel="noopener" target="_blank">{WA_ICON}<span>{k["open_wa"]}</span></a><p class="ct-qr"><img src="assets/images/qr-whatsapp.svg" width="64" height="64" alt=""><span>{k["qr"]}</span></p></div>
<p class="ct-said vh" role="status"></p></form></div>
<div class="fone" role="group" aria-label="{k["yours"]}"><div class="fone-in">{"<i></i>" * 12}<div class="screen ct-now" {now}><p class="fone-top"><span class="ct-time">00:00</span><span class="ct-my">{k["my"]}</span></p>
<p class="fone-who"><img src="assets/images/mark-informatic.png" width="36" height="36" alt=""><b>Toh’s Sign</b><small class="ct-line"><i></i><span class="ct-state">{c["hours_h"]}</span></small></p>
<div class="talks"><p class="in">{k["q"][0][1]}</p><p class="out ct-preview" data-parts="{"|".join(k["parts"])}">{k["parts"][0]}</p><p class="in late">{k["after"]}</p></div>
<i class="shine" aria-hidden="true"><b></b></i></div></div></div></div>{hold(c)}</section>
<section class="ct-ways"><div class="w touch three">{reach(z)}</div></section>
<section class="spot" aria-labelledby="office"><div class="plan" aria-hidden="true"><div class="plan-in"><img src="assets/images/map.svg" width="1600" height="900" alt="" loading="lazy"><b class="mrt">{k["mrt"]}</b><i class="pin">{PIN3}</i></div></div>
<div class="w"><div class="spot-card ct-now" {now}><h2 id="office">{k["office"]}</h2><address lang="en">{ADDRESS}</address><p class="ct-line"><i></i><b class="ct-state">{c["hours_h"]}</b><span class="ct-clock"><span class="ct-time">00:00</span> {k["my"]}</span></p>{hours(c)}{ext(MAPS, k["maps"], "btn gold big")}</div>
<p class="osm">{ext("https://www.openstreetmap.org/copyright", "© OpenStreetMap")}</p></div></section>
<section class="prep"><div class="w"><div><h2>{k["ready_h"]}</h2><p>{k["ready_p"]}</p><p class="lists">{"".join(f'<a href="{f}{z}.html#docs">{t}</a>' for f, t in k["lists"])}</p></div><ul>{"".join(f"<li>{x}</li>" for x in k["ready"])}</ul>
<div class="ct-check"><h2>{k["check_p"]}</h2><a class="btn out big" href="check{z}.html">{k["check"]}</a></div></div></section>
</main>'''
    page(z, "contact", k["title"], k["desc"], main, js=("page", "contact"))


def legal(z, doc):
    title, desc = LEGAL_PAGES[z][doc]
    src = (HERE / "parts" / f"{doc}{z}.html").read_text(encoding="utf-8")
    lead = re.search(r'<p class="lead">(.*?)</p>', src, re.S)[1].strip()
    secs = re.findall(r'<section id="(p\d+)"[^>]*><h2[^>]*>(.*?)</h2>(.*?)</section>', src, re.S)
    main = f'''<main id="main">
<section class="top law-top" aria-labelledby="title"><div class="w"><h1 id="title">{title}</h1><p class="lead">{lead}</p></div>{hold(CHROME[z])}</section>
<div class="w law"><nav aria-label="{CHROME[z]["toc"]}"><ol>{"".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _b in secs)}</ol></nav>
<div>{"".join(f'<section id="{i}"><h2>{h}</h2>{b.strip()}</section>' for i, h, b in secs)}</div></div>
</main>'''
    page(z, doc, title, desc, main, js=("page",))


def gone(z):
    g, c = GONE[z], CHROME[z]
    href, hl, words = g["other"]
    main = f'''<main id="main">
<section class="top lost" aria-labelledby="title"><div class="w top-in"><div><h1 id="title">{g["h1"]}</h1><p class="lead">{g["p"]}</p>
<p class="acts"><a class="btn gold big" href="{home_of(z)}#services">{g["all"]}</a><a class="lk" href="check{z}.html">{g["check"]} {ARROW}</a>{ext(wa(c["wa_text"]), f'{c["wa"]} {ARROW}', "lk")}<a class="lk" href="{href}" hreflang="{hl}" lang="{hl}">{words} {ARROW}</a></p></div>
<canvas class="obj" data-shape="works" data-hot="4" aria-hidden="true"></canvas></div>{hold(c)}</section>
</main>'''
    page(z, "404", g["title"], g["p"], main, js=("shapes", "page"))


CLIENT_FILES = ["dior", "chow-tai-fook", "hsbc", "ferragamo", "zus-coffee", "new-balance", "muji", "shiseido", "chanel", "skechers", "senheng", "swiss-luxury", "adidas", "smiggle", "alliance-bank", "one-living", "tiffany", "nsk-trade-city", "hm", "beacon-mart",
                "city-chain", "myeureka", "top-glove", "souper-tang", "fendi", "shu-daxia", "li-ning", "kingdom-palace", "carsome", "happy-potato", "haidilao", "65c-ondo", "hugo-boss", "raytech", "toys-r-us", "onedoc", "focus-point", "hair-doc", "jasmine", "slimdoc"]

for z in ("", "-zh"):
    home(z), licenses(z), check(z), about(z), contact(z), legal(z, "privacy"), legal(z, "terms"), gone(z)

# robots.txt and sitemap.xml: every page except the not-found ones, each with its other language.
pair = lambda f, z: ("zh.html" if f == "" else f.replace(".html", "-zh.html")) if not z else ("" if f == "zh.html" else f.replace("-zh.html", ".html"))
assert all((pair(f, z), "" if z else "-zh") in listed for f, z in listed)
urls = "".join(f'  <url><loc>{SITE}{f}</loc><xhtml:link rel="alternate" hreflang="{"zh-Hans" if z else "en"}" href="{SITE}{f}"/><xhtml:link rel="alternate" hreflang="{"en" if z else "zh-Hans"}" href="{SITE}{pair(f, z)}"/></url>\n' for f, z in listed)
write(OUT / "sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
write(OUT / "robots.txt", f"# Every search engine and AI assistant may read the whole site.\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
print("ok", len(listed) + 2, "pages")
