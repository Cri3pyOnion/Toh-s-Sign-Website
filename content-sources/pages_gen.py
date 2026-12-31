"""Builds the About page, the privacy policy, the terms of service and the "page not found" page, in English and Chinese.
Wording comes from about_text.json, parts/privacy.html and parts/terms.html; header and footer from the service pages.
Run from redesign/ after services_gen.py: python -I ../content-sources/pages_gen.py ."""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
WA = "https://wa.me/60164397178"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Centre+Point+Medan%2C+Taman+Connaught%2C+56000+Cheras%2C+Kuala+Lumpur"

T = {
 "": dict(sfx=" · Toh’s Sign", about="About us", about_desc="Toh’s Sign is a licensing consultancy in Kuala Lumpur, founded in 1997 by CK Toh.",
  h1="Licensing consultancy in Kuala Lumpur since 1997",
  cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation",
  privacy="Privacy policy", privacy_desc="How Toh’s Sign handles your personal data under the Personal Data Protection Act 2010.", toc="On this page",
  terms="Terms of service", terms_desc="The terms for using the Toh’s Sign website, and how work with us is agreed.",
  gone="Page not found", gone_h="We can’t find that page", gone_p="The address may have changed. Every license and approval is listed on the homepage, or tell us what you need and we’ll point you to it.", gone_all="Find your license", gone_check="Take the license check", other=("zh.html", "zh-Hans", "中文首页")),
 "-zh": dict(sfx=" · Toh’s Sign", about="关于我们", about_desc="Toh’s Sign 是吉隆坡的执照咨询公司，由 CK Toh 于 1997 年创办。",
  h1="自 1997 年起，<wbr>吉隆坡的<wbr>执照咨询公司",
  cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询",
  privacy="隐私政策", privacy_desc="Toh’s Sign 如何根据《2010 年个人资料保护法令》处理您的个人资料。", toc="本页内容",
  terms="服务条款", terms_desc="使用 Toh’s Sign 网站的条款，以及与我们合作的约定方式。",
  gone="找不到页面", gone_h="我们找不到<wbr>这个页面", gone_p="网址可能已经更改。首页列出了所有执照与审批，您也可以告诉我们您的需要，我们会为您指路。", gone_all="查找您需要的执照", gone_check="做执照测试", other=("./", "en", "English homepage")),
}


def cut(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]


def one(p, s):
    return re.search(p, s, re.S)[1].strip()


for z, t in T.items():
    home = (OUT / ("zh.html" if z else "index.html")).read_text(encoding="utf-8")
    shell = (Path(__file__).parent / "parts" / f"shell{z}.html").read_text(encoding="utf-8")
    m = re.search(r'  <main id="main".*?</main>', shell, re.S)
    head0, foot0 = shell[:m.start()], shell[m.end():]
    wa_free = one(r'class="btn btn-primary"\s+href="([^"]*)"', home)

    def page(name, desc, main, css="", js=""):
        h = re.sub(r"<title>.*?</title>", f"<title>{t['gone' if name == '404' else name]}{t['sfx']}</title>", head0)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + desc, h)
        h = h.replace("service-business", name)
        h = re.sub(r' aria-current="page"(?=>[^<]*</a></li>)', "", h)
        h = h.replace(f'<li><a href="{name}{z}.html">', f'<li><a href="{name}{z}.html" aria-current="page">')
        h = re.sub(r'  <link rel="stylesheet" href="guide\.css[^\n]*\n', "", h)
        h = h.replace('<body class="page-service">', f'<body class="page-{name}">').replace("</head>", f'  <link rel="stylesheet" href="pages.css?v=7">\n{css}</head>')
        f = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot0)
        f = re.sub(r'  <script src="(?:guide|service|cert)\.js[^\n]*\n', "", f)
        f = f.replace("</body>", js + "</body>")
        (OUT / f"{name}{z}.html").write_text(h + main + f, encoding="utf-8", newline="\n")

    # ---------- About: the firm, its two companies, the people, and working here ----------
    d = json.loads((Path(__file__).parent / "about_text.json").read_text(encoding="utf-8"))[z]
    fact_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in d["facts"])
    co_html = "".join(f"""<article class="ab-co"><img src="{c['img']}" width="192" height="192" alt="" loading="lazy"><p class="ab-kind">{c['kind']} · {c['est']}</p><h3>{c['name']}</h3><p class="ab-reg">{c['reg']} <b class="num">{c['num']}</b></p><p>{c['text']}</p><ul>{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in c['list'])}</ul></article>""" for c in d["cos"])
    mem = "".join(f'<li><div class="member-photo"><img src="{i}" width="480" height="797" alt="{n}" loading="lazy"></div><p class="member-name">{n}</p><p class="member-role">{r}</p></li>' for i, n, r in d["members"])
    roles = "".join(f"<li>{x}</li>" for x in d["roles"])
    page("about", t["about_desc"], f"""  <main id="main">
    <section class="ab-hero" aria-labelledby="ab-title">
      <div class="container">
        <div><h1 id="ab-title">{t['h1']}</h1><p class="lead">{d['lead']}</p></div>
        <figure><img src="assets/team/ck-toh.webp" width="480" height="797" alt="CK Toh" fetchpriority="high"></figure>
      </div>
    </section>

    <section class="ab-text"><div class="container">{"".join(f'<p{"" if i else chr(32) + chr(99) + "lass=" + chr(34) + "lead" + chr(34)}>{x}</p>' for i, x in enumerate(d['paras']))}</div></section>

    <section class="ab-facts"><div class="container"><dl>{fact_html}</dl></div></section>

    <!-- The two companies on license sheets. -->
    <section id="companies" class="ab-cos" aria-labelledby="ab-cos"><div class="container"><h2 id="ab-cos">{d['cos_title']}</h2><div>{co_html}</div></div></section>

    <section id="team" class="ab-members" aria-labelledby="ab-team"><div class="container"><h2 id="ab-team">{d['mem_title']}</h2>
      <ul class="members">{mem}</ul></div></section>

    <!-- Working here: who we hire and how to apply. -->
    <section id="careers" class="ab-work" aria-labelledby="ab-work">
      <div class="container">
        <div class="cr-envelope" aria-hidden="true"><i></i><b></b></div>
        <div><h2 id="ab-work">{d['cr_title']}</h2><p class="lead">{d['cr_lead']}</p><p>{d['cr_team']}</p><ul class="roles">{roles}</ul>
          <h3>{d['ap_title']}</h3><p>{d['ap_text']}</p><a class="btn btn-ink" {d['ap_btn'][0]}>{d['ap_btn'][1]}</a></div>
      </div>
    </section>

    <!-- The same closing band as the license pages. -->
    <section class="lp-cta" aria-label="{t['cta_btn']}"><div class="container"><p>{t['cta']}</p><a class="btn btn-primary btn-lg" href="{wa_free}" rel="noopener" target="_blank">{t['cta_btn']}</a></div></section>
  </main>""")
    # ---------- Privacy policy and terms of service: one reading column in the license pages' layout ----------
    for doc in ("privacy", "terms"):
        pv = (Path(__file__).parent / "parts" / f"{doc}{z}.html").read_text(encoding="utf-8")
        lead = one(r'<p class="lead">(.*?)</p>', pv)
        secs = re.findall(r'<section id="(p\d+)"[^>]*><h2[^>]*>(.*?)</h2>(.*?)</section>', pv, re.S)
        toc = "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _b in secs)
        page(doc, t[f"{doc}_desc"], f"""  <main id="main">
    <section class="lp-hero" aria-labelledby="pv-title"><div class="container"><h1 id="pv-title">{t[doc]}</h1><p class="lead">{lead}</p></div></section>
    <div class="container lp-body">
      <div class="lp-aside"><nav class="lp-side" aria-label="{t['toc']}"><p>{t['toc']}</p><ol>{toc}</ol></nav></div>
      <div class="lp-main pv-main">
        <details class="lp-jump"><summary><span>{t['toc']}</span></summary><nav aria-label="{t['toc']}"><ol>{toc}</ol></nav></details>
        {"".join(f'<section id="{i}"><h2>{h}</h2>{b.strip()}</section>' for i, h, b in secs)}
      </div>
    </div>
  </main>""", css='  <link rel="stylesheet" href="detail.css?v=3">\n', js='  <script src="guide.js?v=8" defer></script>\n')

    # ---------- Page not found ----------
    first = "zh.html" if z else "./"
    href, hl, words = t["other"]
    page("404", t["gone_p"], f"""  <main id="main">
    <section class="lp-hero" aria-labelledby="nf-title"><div class="container lp-hero-row">
      <div><h1 id="nf-title">{t['gone_h']}</h1><p class="lead">{t['gone_p']}</p>
        <div class="lp-actions"><a class="btn btn-primary btn-lg" href="{first}#services">{t['gone_all']}</a><a class="link-arrow" href="check{z}.html"><span>{t['gone_check']}</span>{ARROW}</a><a class="link-arrow" href="{href}" hreflang="{hl}" lang="{hl}"><span>{words}</span>{ARROW}</a></div></div>
      <img class="lp-art" src="assets/images/art-w-map.svg" width="400" height="380" alt="" fetchpriority="high">
    </div></section>
  </main>""")
print("ok 6 pages")
