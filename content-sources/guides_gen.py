"""Builds the compliance guide pages (English and Chinese) in redesign/ from guides_content.py."""
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).parent))
from guides_content import GUIDES  # noqa: E402

OUT = Path(sys.argv[1])
WA = "https://wa.me/60164397178?text="
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
BACK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M16 10H5M9 5.5 4.5 10 9 14.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
PLUS = '<svg class="ico svc-plus" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M10 4v12M4 10h12"/></svg>'

UI = {
  "en": dict(lang="en", sfx="", home="./", h="./#", skip="Skip to content", logo_label="Toh’s Sign, home",
             logo_alt="Toh’s Sign Informatic Sdn Bhd and Toh’s Sign Consultancy Sdn Bhd", nav_label="Main", menu="Menu", close="Close",
             nav=[("services", "Services"), ("why", "Why us"), ("about", "About"), ("team", "Our team"), ("contact", "Contact")],
             team="team.html", lang_label="Language 语言", wa_btn="WhatsApp us",
             wa_head="Hi%20Toh%E2%80%99s%20Sign%2C%20I%E2%80%99d%20like%20a%20free%20licensing%20consultation.",
             crumb="Services", parent="Regulatory and industry compliance", crumb_label="Breadcrumb",
             eyebrow="Compliance guide · {}", docs_link="See the documents to prepare",
             s=dict(what="What it is", who="Who needs it", help="How we help", docs="Documents to prepare", steps="How the process works",
                    notes="Good to know", faq="Common questions"),
             toc="On this page",
             card_title="Talk to us about this", card_text="Tell us your situation and we’ll tell you what applies.", call="Call 03-9108 2871",
             points=["Free first consultation", "One consultant from start to finish", "We keep track of your renewals"],
             docs_note="Tick what you already have. Nothing is saved or sent until you press the button.",
             docs_intro="Hi Toh’s Sign, I’m asking about: {}.", docs_have="I already have:", docs_missing="I still need help with:",
             docs_count="{n} of {t} ready", docs_send="Send this list on WhatsApp",
             more="More compliance guides", back="Regulatory and industry compliance", bar_wa="WhatsApp", bar_call="Call",
             careers="careers.html", privacy="privacy.html", title_sfx=" · Toh’s Sign",
             foot_tag="Business licensing consultancy in Kuala Lumpur since 1997.", foot_services="Services", foot_company="Company",
             foot_policies="Policies", foot_about="About Toh’s Sign", foot_team="Our team", foot_careers="Careers", foot_contact="Contact",
             foot_privacy="Privacy policy",
             services=[("business", "Business and factory license"), ("entertainment", "Entertainment and liquor license"),
                       ("advertisement", "Advertisement and outdoor license"), ("engineering", "Engineering and architectural drawings"),
                       ("compliance", "Regulatory and industry compliance")]),
  "zh": dict(lang="zh-Hans", sfx="-zh", home="zh.html", h="zh.html#", skip="跳至内容", logo_label="Toh’s Sign 首页",
             logo_alt="Toh’s Sign Informatic Sdn Bhd 与 Toh’s Sign Consultancy Sdn Bhd", nav_label="主菜单", menu="菜单", close="关闭",
             nav=[("services", "服务"), ("why", "为什么选择我们"), ("about", "关于我们"), ("team", "我们的团队"), ("contact", "联系我们")],
             team="team-zh.html", lang_label="语言 Language", wa_btn="WhatsApp 咨询",
             wa_head="%E6%82%A8%E5%A5%BD%20Toh%E2%80%99s%20Sign%EF%BC%8C%E6%88%91%E6%83%B3%E9%A2%84%E7%BA%A6%E5%85%8D%E8%B4%B9%E7%9A%84%E6%89%A7%E7%85%A7%E5%92%A8%E8%AF%A2%E3%80%82",
             crumb="服务", parent="监管与行业合规", crumb_label="页面路径",
             eyebrow="合规指南 · {}", docs_link="查看需要准备的文件",
             s=dict(what="这是什么", who="谁需要申请", help="我们能帮您什么", docs="需要准备的文件", steps="申请流程",
                    notes="注意事项", faq="常见问题"),
             toc="本页内容",
             card_title="和我们聊聊", card_text="告诉我们您的情况，我们告诉您需要办什么。", call="致电 03-9108 2871",
             points=["免费首次咨询", "一位顾问全程负责", "我们替您跟进续期"],
             docs_note="勾选您已经有的文件。按下按钮之前，不会保存或发送任何资料。",
             docs_intro="您好 Toh’s Sign，我想咨询：{}。", docs_have="我已经准备好：", docs_missing="我还需要协助：",
             docs_count="已准备 {n} / {t} 项", docs_send="用 WhatsApp 发送这份清单",
             more="其他合规指南", back="监管与行业合规", bar_wa="WhatsApp", bar_call="致电",
             careers="careers-zh.html", privacy="privacy-zh.html", title_sfx=" · Toh’s Sign",
             foot_tag="吉隆坡商业执照咨询公司，始于1997年。", foot_services="服务", foot_company="公司",
             foot_policies="政策", foot_about="关于 Toh’s Sign", foot_team="我们的团队", foot_careers="加入我们", foot_contact="联系我们",
             foot_privacy="隐私政策",
             services=[("business", "营业执照与工厂许可证"), ("entertainment", "娱乐及酒类经营许可证"),
                       ("advertisement", "广告与户外广告许可证"), ("engineering", "工程与建筑制图服务"),
                       ("compliance", "监管与行业合规")]),
}


def fname(slug, lang):
    return f"guide-{slug}{UI[lang]['sfx']}.html"


def build(gi, lang):
    g = GUIDES[gi]
    u = UI[lang]
    d = g[lang]
    file = fname(g["slug"], lang)
    en_file, zh_file = fname(g["slug"], "en"), fname(g["slug"], "zh")
    wa = WA + quote(d["wa"], safe="")
    tel = "tel:+60391082871"
    nav = "\n".join(
        f'          <li><a href="{u["h"]}services" aria-current="page">{lbl}</a></li>' if sec == "services"
        else f'          <li><a href="{u["team"]}">{lbl}</a></li>' if sec == "team"
        else f'          <li><a href="{u["h"]}{sec}">{lbl}</a></li>' for sec, lbl in u["nav"])
    if lang == "en":
        lang_nav = f'<a href="{en_file}" lang="en" hreflang="en" aria-current="page">EN</a><span aria-hidden="true">|</span><a href="{zh_file}" lang="zh-Hans" hreflang="zh-Hans">中文</a>'
    else:
        lang_nav = f'<a href="{en_file}" lang="en" hreflang="en">EN</a><span aria-hidden="true">|</span><a href="{zh_file}" lang="zh-Hans" hreflang="zh-Hans" aria-current="page">中文</a>'
    parent = f"service-compliance{u['sfx']}.html"

    secs = []  # (id, title, html)
    secs.append(("what", u["s"]["what"], '<div class="gd-prose">' + "".join(f"<p>{p}</p>" for p in d["what"]) + "</div>"))
    if d.get("who"):
        secs.append(("who", u["s"]["who"], '<ul class="gd-who">' + "".join(f"<li>{x}</li>" for x in d["who"]) + "</ul>"))
    if d.get("help"):
        secs.append(("help", u["s"]["help"], '<ul class="gd-help">' + "".join(f"<li>{TICK}<span>{x}</span></li>" for x in d["help"]) + "</ul>"))
    if d.get("docs"):
        n = 0
        groups = []
        for title, items in d["docs"]:
            lis = []
            for it in items:
                n += 1
                lis.append(f'<li class="gd-doc"><input type="checkbox" id="doc-{n}"><label for="doc-{n}">{it}</label></li>')
            head = f'<p class="gd-docs-title">{title}</p>' if title else ""
            groups.append(f'<div class="gd-docs-group">{head}<ul class="gd-doc-list">{"".join(lis)}</ul></div>')
        docs_html = (
            f'<div class="gd-docs" data-docs data-intro="{escape(u["docs_intro"].format(d["nav"]))}" data-have="{escape(u["docs_have"])}" '
            f'data-missing="{escape(u["docs_missing"])}" data-count-text="{escape(u["docs_count"])}">'
            + "".join(groups)
            + f'<div class="gd-docs-foot" hidden><p class="gd-docs-count" data-docs-count></p>'
              f'<a class="btn btn-ink" data-docs-send href="{wa}" rel="noopener" target="_blank">{u["docs_send"]}</a></div>'
            + f'<p class="gd-card-text gd-docs-note">{u["docs_note"]}</p></div>')
        secs.append(("docs", u["s"]["docs"], docs_html))
    if d.get("steps"):
        secs.append(("steps", u["s"]["steps"], '<ol class="gd-steps">' + "".join(
            f'<li class="gd-step"><p class="gd-step-title">{t}</p><p class="gd-step-text">{x}</p></li>' for t, x in d["steps"]) + "</ol>"))
    if d.get("notes"):
        secs.append(("notes", u["s"]["notes"], '<ul class="gd-notes">' + "".join(f"<li>{x}</li>" for x in d["notes"]) + "</ul>"))
    if d.get("faq"):
        secs.append(("faq", u["s"]["faq"], '<div class="svc-faq">' + "".join(
            f'<details class="svc-q"><summary><span>{q}</span>{PLUS}</summary><p>{a}</p></details>' for q, a in d["faq"]) + "</div>"))

    main = "\n".join(
        f'          <section id="{sid}" class="gd-sec" aria-labelledby="h-{sid}">\n            <h2 id="h-{sid}">{title}</h2>\n            {body}\n          </section>'
        for sid, title, body in secs)
    toc = "".join(f'<li><a href="#{sid}">{title}</a></li>' for sid, title, _ in secs)
    points = "".join(f"<li>{TICK}<span>{p}</span></li>" for p in u["points"])
    rel = "\n".join(
        f'          <li><a href="{fname(o["slug"], lang)}"><span class="gd-rel-agency">{o["agency"]}</span><span class="gd-rel-name">{o[lang]["nav"]}</span>{ARROW}</a></li>'
        for j, o in enumerate(GUIDES) if j != gi)
    flic = "\n".join(f'          <li><a href="service-{s}{u["sfx"]}.html">{n}</a></li>' for s, n in u["services"])

    html = f"""<!doctype html>
<html lang="{u['lang']}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{d['nav']}{u['title_sfx']}</title>
  <meta name="description" content="{escape(d['lead'])}">
  <!-- Security: only this site and Google Fonts may load anything. -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="theme-color" content="#ffffff">
  <!-- Temporary preview: keep search engines away. Remove when this goes live on tohssign.com. -->
  <meta name="robots" content="noindex, nofollow">
  <link rel="alternate" hreflang="en" href="{en_file}">
  <link rel="alternate" hreflang="zh-Hans" href="{zh_file}">
  <script src="head.js?v=1"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="tokens.css?v=2">
  <link rel="stylesheet" href="base.css?v=2">
  <link rel="stylesheet" href="styles.css?v=48">
  <link rel="stylesheet" href="service.css?v=4">
  <link rel="stylesheet" href="guide.css?v=3">
</head>
<body class="page-guide">
  <a class="skip" href="#main">{u['skip']}</a>

  <header class="mast">
    <div class="container mast-row">
      <a class="logo" href="{u['home']}" aria-label="{u['logo_label']}">
        <img src="assets/images/logo.png" width="600" height="68"
             alt="{u['logo_alt']}">
      </a>
      <nav class="mast-nav" aria-label="{u['nav_label']}">
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu" data-open="{u['menu']}" data-close="{u['close']}">{u['menu']}</button>
        <ul id="menu" class="menu">
{nav}
        </ul>
      </nav>
      <div class="mast-actions">
        <nav class="lang" aria-label="{u['lang_label']}">{lang_nav}</nav>
        <a class="btn btn-sm btn-ink mast-wa" href="{WA}{u['wa_head']}" rel="noopener" target="_blank">{u['wa_btn']}</a>
      </div>
    </div>
    <span class="mast-progress" aria-hidden="true"></span>
  </header>

  <main id="main">
    <section class="gd-hero" aria-labelledby="gd-title">
      <div class="container">
        <nav class="svc-crumb" aria-label="{u['crumb_label']}"><a href="{u['h']}services">{u['crumb']}</a><span aria-hidden="true">/</span><a href="{parent}">{u['parent']}</a><span aria-hidden="true">/</span><span aria-current="page">{d['nav']}</span></nav>
        <p class="eyebrow gd-eyebrow">{u['eyebrow'].format(g['agency'])}</p>
        <h1 id="gd-title" class="gd-title">{d['title']}</h1>
        <p class="lead gd-lead">{d['lead']}</p>
        <div class="gd-actions">
          <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{d['btn']}</a>
          {f'<a class="link-arrow" href="#docs"><span>{u["docs_link"]}</span>{ARROW}</a>' if d.get("docs") else ''}
        </div>
      </div>
    </section>

    <div class="container gd-body">
      <div class="gd-main">
{main}
      </div>
      <aside class="gd-side">
        <nav class="gd-toc" aria-label="{u['toc']}"><p class="gd-toc-title">{u['toc']}</p><ol>{toc}</ol></nav>
        <div class="gd-card">
          <p class="gd-card-title">{u['card_title']}</p>
          <p class="gd-card-text">{u['card_text']}</p>
          <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{d['btn']}</a>
          <a class="btn" href="{tel}">{u['call']}</a>
          <ul class="gd-card-points">{points}</ul>
        </div>
      </aside>
    </div>

    <section class="svc-cta" aria-label="{d['btn']}">
      <div class="container svc-cta-row">
        <p class="svc-cta-text">{d['cta']}</p>
        <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{d['btn']}</a>
      </div>
    </section>

    <nav class="gd-related section-tint" aria-labelledby="h-more">
      <div class="container">
        <div class="gd-related-head">
          <h2 id="h-more" class="gd-related-title">{u['more']}</h2>
          <a class="link-arrow svc-back" href="{parent}">{BACK}<span>{u['back']}</span></a>
        </div>
        <ul class="gd-rel">
{rel}
        </ul>
      </div>
    </nav>
  </main>

  <div class="gd-bar"><a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{u['bar_wa']}</a><a class="btn" href="{tel}">{u['bar_call']}</a></div>

  <footer class="foot">
    <div class="container">
      <div class="foot-grid">
        <div class="foot-brand">
          <img class="foot-logo" src="assets/images/logo.png" width="600" height="68" alt="Toh’s Sign" loading="lazy">
          <p>{u['foot_tag']}</p>
          <p class="foot-contact"><a class="num" href="tel:+60391082871">03-9108 2871</a> · <a href="mailto:info@tohssign.my">info@tohssign.my</a></p>
        </div>
        <nav aria-labelledby="ft-services"><p id="ft-services" class="foot-title">{u['foot_services']}</p><ul class="foot-list">
{flic}
        </ul></nav>
        <nav aria-labelledby="ft-company"><p id="ft-company" class="foot-title">{u['foot_company']}</p><ul class="foot-list">
          <li><a href="{u['h']}about">{u['foot_about']}</a></li>
          <li><a href="{u['team']}">{u['foot_team']}</a></li>
          <li><a href="{u['careers']}">{u['foot_careers']}</a></li>
          <li><a href="{u['h']}contact">{u['foot_contact']}</a></li>
          <li><a href="https://www.facebook.com/tohssignlicense.my" rel="noopener" target="_blank">Facebook</a></li>
        </ul></nav>
        <nav aria-labelledby="ft-help"><p id="ft-help" class="foot-title">{u['foot_policies']}</p><ul class="foot-list">
          <li><a href="{u['privacy']}">{u['foot_privacy']}</a></li>
        </ul></nav>
      </div>
      <p class="foot-legal">© 2026 Toh’s Sign Informatic Sdn Bhd (713854-H) · Toh’s Sign Consultancy Sdn Bhd (1563660-H)</p>
    </div>
  </footer>

  <script src="main.js?v=33" defer></script>
  <script src="guide.js?v=2" defer></script>
</body>
</html>
"""
    (OUT / file).write_text(html, encoding="utf-8", newline="\n")


for gi in range(len(GUIDES)):
    for lang in ("en", "zh"):
        build(gi, lang)
print("ok", len(GUIDES) * 2, "pages")
