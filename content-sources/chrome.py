"""Runs after the page builders: gives every page the same menu, footer links and WhatsApp button, puts the directory
on the homepage, and puts the page groups in the footer. One place to change the site's navigation.
Run from redesign/: python -X utf8 -I ../content-sources/chrome.py . (safe to run again)"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from directory import SEARCH, directory, labels
OUT = Path(sys.argv[1])
# Versions of the shared files, set here on every page. Raise the number whenever one of them changes.
VERSIONS = {"tokens.css": 13, "base.css": 10, "styles.css": 66, "home.css": 41, "pages.css": 17, "contact.css": 7, "check.css": 13, "detail.css": 11, "calm.css": 16,
            "head.js": 7, "main.js": 47, "home.js": 23, "cert.js": 9, "guide.js": 13, "check.js": 9, "contact.js": 9}
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
DOWN = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M5 7.5 10 12.5 15 7.5"/></svg>'
NOTHING = "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%271%27 height=%271%27/%3E"  # an empty picture, for screens that show none
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'
T = {
    "": dict(services="Services", find_all="Search all licenses", check="Not sure which one you need? Take the license check", about="About", contact="Contact",
             f_about="About Toh’s Sign", f_team="Our team", f_careers="Careers", f_contact="Contact", f_privacy="Privacy policy", f_terms="Terms of service", call="Call", hours="Opening hours", toc="On this page",
             dir_h="Find your license", dir_lead="Every license and approval we handle. Choose one to see what it is, what to prepare and how the process works.",
             find="Search licenses", find_ph="Try “liquor” or “signboard”", none="No license matches that. Tell us what you want to do and we’ll point you to the right one.", none_btn="Ask us on WhatsApp", none_wa="Hi Toh’s Sign, I’m looking for a license for: ", cover_n="{n} licenses", count="{n} matches", one="1 match", zero="No matches",
             wa="Chat with us on WhatsApp", wa_short="WhatsApp us", wa_text="Hi Toh’s Sign, I’d like a free licensing consultation."),
    "-zh": dict(services="服务", find_all="搜索所有执照", check="不确定需要哪一种？做个执照测试", about="关于我们", contact="联系我们",
                f_about="关于 Toh’s Sign", f_team="我们的团队", f_careers="加入我们", f_contact="联系我们", f_privacy="隐私政策", f_terms="服务条款", call="致电", hours="营业时间", toc="本页内容",
                dir_h="查找您需要的执照", dir_lead="我们办理的所有执照与审批。选择其中一项，了解它是什么、需要准备什么，以及申请流程。",
                find="搜索执照", find_ph="例如：酒类或招牌", none="没有符合的项目。告诉我们您想做什么，我们会为您找到合适的执照。", none_btn="用 WhatsApp 咨询", none_wa="您好 Toh’s Sign，我想找这类执照：", cover_n="{n} 项执照", count="{n} 项符合", one="1 项符合", zero="没有符合的项目",
                wa="用 WhatsApp 联系我们", wa_short="WhatsApp 咨询", wa_text="您好 Toh’s Sign，我想预约免费的执照咨询。"),
}
from urllib.parse import quote, urljoin, urlparse
# The address the site is published at, ending in a slash. The sharing tags, robots.txt and sitemap.xml are built from it.
# Change it when the site moves, for example to its own domain.
SITE = "https://cri3pyonion.github.io/Toh-s-Sign-Website/try/5th-design-3d/"
LIMIT = {"": 170, "-zh": 85}  # about the longest description a search result shows in full


def short(text, z):
    """The description, cut back to whole sentences that fit a search result. The first sentence always stays."""
    parts = [x for x in re.split(r"(?<=。)" if z else r"(?<=[.?!])\s+", text) if x]
    out = parts[0]
    for x in parts[1:]:
        if len(out) + len(x) + (0 if z else 1) > LIMIT[z]: break
        out += ("" if z else " ") + x
    return out


# Agencies named by their initials in the menu and the directory: the full name shows on hover and is read out by some screen readers.
# Only names this site already spells out in its own text, in the words used there (NPRA, MyKKP and the Chinese name of MITI are not spelled out anywhere, so they stay bare).
FULL = {
    "": {"DOSH": "Department of Occupational Safety and Health", "DOE": "Department of Environment", "CIDB": "Construction Industry Development Board",
         "MOTAC": "Ministry of Tourism, Arts and Culture", "MIDA": "Malaysian Investment Development Authority",
         "MITI": "Ministry of Investment, Trade and Industry"},
    "-zh": {"DOSH": "职业安全与卫生局", "DOE": "环境局", "CIDB": "建筑工业发展局", "MOTAC": "旅游、艺术及文化部", "MIDA": "马来西亚投资发展局"},
}


def abbr(label, z):
    if z:  # the space between Chinese and Latin words, added here because the tag would hide the join from keep_words.py
        label = re.sub(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])(?=[\u4e00-\u9fff])", " ", label)
    return re.sub(rf"\b({'|'.join(FULL[z])})\b", lambda m: f'<abbr title="{FULL[z][m[1]]}">{m[1]}</abbr>', label)


done, listed = 0, []
for p in sorted(OUT.glob("*.html")):
    s = p.read_text(encoding="utf-8")
    z = "-zh" if 'lang="zh-Hans"' in s[:300] else ""
    t, name, groups = T[z], p.stem, directory(z)
    inside = name.startswith(("service-", "guide-", "license-", "check"))
    cur = lambda f: ' aria-current="page"' if p.name == f else ""
    whole = lambda x: f"<span>{x}</span>" if "<abbr" in x else x  # a menu link lays out its parts in a row, so a name with a tag in it is kept as one part
    col = lambda key, title, items: f'<div class="sub-col"><p class="sub-title">{title}</p><ul>' + "".join(f'<li><a href="{f}"{cur(f)}>{whole(abbr(l, z))}</a></li>' for f, l in items) + "</ul></div>"
    cols = "".join("<div>" + "".join(col(*g) for g in groups[i[0]:i[1]]) + "</div>" for i in ((0, 2), (2, 4), (4, 5), (5, 6)))
    menu = f'''<!--menu--><ul id="menu" class="menu">
          <li class="has-sub"><button class="sub-toggle{" is-current" if inside else ""}" type="button" aria-expanded="false" aria-controls="sub-services">{t["services"]}{DOWN}</button>
            <div class="sub" id="sub-services">
              <div class="sub-groups">{cols}</div>
              <div class="sub-end"><a class="sub-find" href="{"zh.html" if z else "./"}#search">{t["find_all"]}</a><a class="sub-foot" href="check{z}.html"{cur(f"check{z}.html")}><span>{t["check"]}</span>{ARROW}</a></div>
            </div></li>
          <li><a href="about{z}.html"{cur(f"about{z}.html")}>{t["about"]}</a></li>
          <li><a href="contact{z}.html"{cur(f"contact{z}.html")}>{t["contact"]}</a></li>
          <li class="menu-check"><a href="check{z}.html"{cur(f"check{z}.html")}><span>{t["check"]}</span>{ARROW}</a></li>
        </ul><!--/menu-->'''
    s, n = re.subn(r'<!--menu-->.*?<!--/menu-->|<ul id="menu" class="menu">.*?</ul>', lambda m: menu, s, count=1, flags=re.S)
    assert n == 1, p
    # The logo. Phones: the two company marks and the name in text, as the wide picture would be too small to read there. Each picture is
    # chosen by screen width, so a phone does not fetch the wide logo here and a computer does not fetch the marks.
    logo = f'''<picture><source media="(max-width: 40rem)" srcset="assets/images/mark-informatic.png" width="192" height="192"><img src="assets/images/logo.png" width="600" height="68" alt=""></picture><picture class="logo-2"><source media="(min-width: 22.5rem) and (max-width: 40rem)" srcset="assets/images/mark-consultancy.png" width="192" height="192"><img src="{NOTHING}" width="1" height="1" alt=""></picture><span class="logo-name">Toh’s Sign</span>'''
    s, n = re.subn(r'(<a class="logo"[^>]*aria-label="[^"]+">).*?</a>', lambda m: m[1] + logo + "</a>", s, count=1, flags=re.S)
    assert n == 1, p
    # The language switch and the WhatsApp button come before the menu, so on phones the Tab key meets them before the open menu, as the eye does.
    a, b = s.index('<div class="mast-actions">'), s.index('<nav class="mast-nav"')
    if a > b:
        e = s.index("</div>", a) + 6
        s = s[:b] + s[a:e] + "\n      " + s[b:a].rstrip() + s[e:]
    # Footer: the groups of the directory, each a jump to its place on the homepage.
    first = "zh.html" if z else "./"
    glist = "".join(f'<li><a href="{first}#dir-{k}">{title}</a></li>' for k, title, _items in groups)
    s, n = re.subn(r'(<nav aria-labelledby="ft-services">.*?<ul class="foot-list">).*?</ul>', lambda m: m[1] + glist + "</ul>", s, count=1, flags=re.S)
    assert n == 1, p
    title = re.search(r'<p id="ft-company" class="foot-title">(.*?)</p>', s)[1]
    foot = f'''<nav aria-labelledby="ft-company"><p id="ft-company" class="foot-title">{title}</p><ul class="foot-list">
          <li><a href="about{z}.html">{t["f_about"]}</a></li>
          <li><a href="about{z}.html#team">{t["f_team"]}</a></li>
          <li><a href="about{z}.html#careers">{t["f_careers"]}</a></li>
          <li><a href="contact{z}.html">{t["f_contact"]}</a></li>
          <li><a href="https://www.facebook.com/tohssignlicense.my" rel="noopener" target="_blank">Facebook</a></li>
          <li><a href="privacy{z}.html">{t["f_privacy"]}</a></li>
          <li><a href="terms{z}.html">{t["f_terms"]}</a></li>
        </ul></nav>'''
    s, n = re.subn(r'<nav aria-labelledby="ft-company">.*?</nav>', lambda m: foot, s, count=1, flags=re.S)
    assert n == 1, p
    # Fourth footer column: every way to reach the office. The address and hours are the homepage's own words.
    home = (OUT / f"{'zh' if z else 'index'}.html").read_text(encoding="utf-8")
    office = home[home.index('<div class="office">'):]
    address = re.search(r"<address.*?</address>", office, re.S)[0]
    hours = re.search(r'<dl class="hours".*?</dl>', office, re.S)[0].replace('class="hours"', f'class="foot-hours" aria-label="{t["hours"]}"')
    wa_url = f'https://wa.me/60164397178?text={quote(t["wa_text"], safe="")}'
    reach = f'''<!--reach--><div class="foot-reach" role="group" aria-labelledby="ft-reach"><p id="ft-reach" class="foot-title">{t["f_contact"]}</p><ul class="foot-list">
          <li><a href="{wa_url}" rel="noopener" target="_blank"><span>WhatsApp</span> <b class="num">016-439 7178</b></a></li>
          <li><a href="tel:+60391082871"><span>{t["call"]}</span> <b class="num">03-9108 2871</b></a></li>
          <li><a href="mailto:info@tohssign.my">info@tohssign.my</a></li>
        </ul>{address}{hours}</div><!--/reach-->'''
    s, n = re.subn(r'<!--reach-->.*?<!--/reach-->|<nav aria-labelledby="ft-help">.*?</nav>', lambda m: reach, s, count=1, flags=re.S)
    assert n == 1, p
    a, b = s.index('<div class="foot-brand">'), s.index('<nav aria-labelledby="ft-services">')
    s = s[:a] + re.sub(r'\s*<(address class="foot-address"|p class="foot-contact").*?</(?:address|p)>', "", s[a:b], flags=re.S) + s[b:]
    # A company registration number never breaks after its hyphen (the homepage and contact page keep their footers by hand).
    s = re.sub(r'(<p class="foot-legal">)(.*?)(</p>)', lambda m: m[1] + re.sub(r'(?<!class="nb">)\(\d+-[A-Z]\)', r'<span class="nb">\g<0></span>', m[2]) + m[3], s, flags=re.S)
    # A description short enough to show in full, and the title, text and picture a shared link shows.
    file = "" if name == "index" else p.name
    s, n = re.subn(r'(<meta name="description" content=")([^"]*)', lambda m: m[1] + short(m[2], z), s, count=1)
    assert n == 1, p
    s = re.sub(r"\s*<!--share-->.*?<!--/share-->", "", s, flags=re.S)
    if not name.startswith("404"):
        desc, page = re.search(r'<meta name="description" content="([^"]*)', s)[1], re.search(r"<title>(.*?)</title>", s)[1]
        pic = f'{SITE}assets/images/share-{"zh" if z else "en"}.jpg'
        share = f'''<!--share-->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Toh’s Sign">
  <meta property="og:locale" content="{"zh_CN" if z else "en_US"}">
  <meta property="og:title" content="{page}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}{file}">
  <meta property="og:image" content="{pic}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{"Toh’s Sign：执照一站式咨询" if z else "Toh’s Sign: licensing one-stop consultancy"}">
  <meta name="twitter:card" content="summary_large_image">
  <!--/share-->'''
        s, n = re.subn(r'(<meta name="description" content="[^"]*">)', lambda m: m[1] + "\n  " + share, s, count=1)
        assert n == 1, p
        listed.append((file, z))
    # The calmer layer, always the last stylesheet.
    s = re.sub(r'\s*<link rel="stylesheet" href="(?:[^"]*/)?calm\.css[^>]*>', "", s)
    s = s.replace("</head>", '  <link rel="stylesheet" href="calm.css?v=1">\n</head>', 1)
    if 'rel="icon"' not in s:
        s = s.replace('  <link rel="stylesheet" href="tokens.css', '  <link rel="icon" type="image/png" href="assets/images/mark-informatic.png">\n  <link rel="stylesheet" href="tokens.css', 1)
    for f, v in VERSIONS.items():
        s = re.sub(rf'(?<=["/]){re.escape(f)}\?v=\d+', f"{f}?v={v}", s)
    # The WhatsApp button that stays at the bottom right of every page.
    wa = f'<!--wa--><a class="wa-float" href="{wa_url}" rel="noopener" target="_blank" aria-label="{t["wa"]}">{WA_ICON}<span>{t["wa_short"]}</span></a><!--/wa-->'
    s = re.sub(r"\s*<!--wa-->.*?<!--/wa-->", "", s, flags=re.S)
    i = s.index("  <footer"); s = s[:i] + "  " + wa + "\n" + s[i:]
    # Homepage: the directory, straight after the opening.
    if "<!--dir-->" in s:
        # Even rows: four boxes, then the two longest groups as two wide boxes, then the license check as a bar across the bottom.
        other = labels("" if z else "-zh")  # the name in the other language is a search word too
        # Each group has a cover: its drawing, name and how many licenses it holds. The script on the page shows the cover and lifts it.
        art = dict(premises=["business"], fnb=["entertainment"], signs=["l-sign"], works=["engineering"], trade=["l-food", "l-trade"], industry=["g-factory", "g-workplace"])  # the two wide boxes have a drawing on each door
        pic = lambda a: f'<img src="assets/images/art-{a}.svg" width="400" height="380" alt="" loading="lazy">'
        words = lambda title, n: f'<span class="dir-cover-words"><span class="dir-cover-title">{title}</span> <span class="dir-cover-count">{t["cover_n"].replace("{n}", str(n))}</span></span>'
        go = f'<span class="dir-cover-go">{DOWN}</span>'
        # A wide box’s cover is two doors, each with a drawing: the name on the left door, the arrow on the right.
        inside = lambda k, title, n: (f'<span class="dir-door"><span class="dir-cover-art">{pic(art[k][0])}</span>{words(title, n)}</span><span class="dir-door"><span class="dir-cover-art">{pic(art[k][1])}</span>{go}</span>'
                                      if k in wide else f'<span class="dir-cover-art">{pic(art[k][0])}</span>{words(title, n)}{go}')
        cover = lambda k, title, n: f'<button class="dir-cover{" dir-doors" if k in wide else ""}" type="button" aria-expanded="false" aria-controls="dir-{k}-list" hidden>{inside(k, title, n)}</button>'
        wide = dict(trade=" dir-wide", industry=" dir-wide")  # these boxes are two boxes wide, with their rows in two columns
        top = lambda i, n: ' class="dir-top"' if i == (n + 1) // 2 else ""  # the row that starts the second column of a wide box
        lists = lambda cards: "".join(f'<div class="dir-group{wide.get(_k, "")}" id="dir-{_k}"><h3>{title}</h3>{cover(_k, title, len(items))}<ul id="dir-{_k}-list">' + "".join(f'<li{top(i, len(items))} data-find="{SEARCH[f[:-len(z + ".html")]]} {other[f[:-len(z + ".html")]]}"><a href="{f}"><span>{abbr(l, z)}</span>{ARROW}</a></li>' for i, (f, l) in enumerate(items)) + "</ul></div>" for _k, title, items in cards)
        block = f'''<!--dir-->
    <section id="services" class="dir" aria-labelledby="dir-title">
      <div class="container">
        <header class="dir-head" id="search">
          <div><h2 id="dir-title">{t["dir_h"]}</h2><p class="lead">{t["dir_lead"]}</p></div>
          <label class="dir-find" hidden><span class="visually-hidden">{t["find"]}</span><input type="search" placeholder="{t["find_ph"]}" autocomplete="off"></label>
        </header>
        <p class="dir-count" role="status" data-many="{t["count"]}" data-one="{t["one"]}" data-zero="{t["zero"]}"></p>
        <div class="dir-none" hidden><p>{t["none"]}</p><a class="btn btn-primary" href="https://wa.me/60164397178" data-text="{t["none_wa"]}" rel="noopener" target="_blank">{t["none_btn"]}</a></div>
        <div class="dir-groups">{lists(groups)}<a class="dir-check" href="check{z}.html"><span class="dir-check-art"><img src="assets/images/art-other.svg" width="400" height="380" alt="" loading="lazy"></span><span class="dir-check-words">{t["check"]}</span><span class="dir-check-go">{ARROW}</span></a></div>
      </div>
    </section>
    <!--/dir-->'''
        s = re.sub(r"<!--dir-->.*?<!--/dir-->", lambda m: block, s, flags=re.S)
    # The host shows the not-found page at whatever address was asked for, at any depth, so a relative link would
    # lead nowhere there. Its links and files start from the folder the site is published in instead.
    if name.startswith("404"):
        s = re.sub(r'\b(href|src|srcset)="(?!#|/|https?:|mailto:|tel:|data:)([^"]*)"', lambda m: f'{m[1]}="{urljoin(urlparse(SITE).path, m[2])}"', s)
    p.write_text(s, encoding="utf-8", newline="\n"); done += 1
# robots.txt and sitemap.xml: every page except the not-found ones, each with its other language.
pair = lambda f, z: ("zh.html" if f == "" else f.replace(".html", "-zh.html")) if not z else ("" if f == "zh.html" else f.replace("-zh.html", ".html"))
urls = "".join(f'''  <url><loc>{SITE}{f}</loc><xhtml:link rel="alternate" hreflang="{"zh-Hans" if z else "en"}" href="{SITE}{f}"/><xhtml:link rel="alternate" hreflang="{"en" if z else "zh-Hans"}" href="{SITE}{pair(f, z)}"/></url>\n''' for f, z in listed)
assert all((pair(f, z), "" if z else "-zh") in listed for f, z in listed)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n', encoding="utf-8", newline="\n")
(OUT / "robots.txt").write_text(f"# Every search engine and AI assistant may read the whole site.\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8", newline="\n")
print("ok", done, "pages")
