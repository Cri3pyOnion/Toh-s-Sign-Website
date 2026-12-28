"""Builds one short page per license (license-*.html) in English and Chinese, from licenses_content.py.
Header and footer come from the service pages. Run from redesign/ after services_gen.py."""
import re, sys
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).parent))
from licenses_content import LICENSES
from directory import directory, labels

OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
WA = "https://wa.me/60164397178?text="
T = {
    "": dict(lang="en", home="./", services="Services", crumb="Breadcrumb", ask="WhatsApp us about this", check="Not sure? Take the license check", toc="On this page",
             related="Related licenses", talk="Talk to us about this", call="Call", all="See all licenses and approvals", cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation",
             sfx=" · Toh’s Sign"),
    "-zh": dict(lang="zh", home="zh.html", services="服务", crumb="面包屑导航", ask="用 WhatsApp 咨询此项", check="不确定？做个执照测试", toc="本页内容",
                related="相关执照", talk="和我们聊聊", call="致电", all="查看所有执照与审批", cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询",
                sfx=" · Toh’s Sign"),
}


def body(kind, items):
    if kind == "p":
        return "".join(f"<p>{x}</p>" for x in items)
    if kind == "ticks":
        return '<ul class="lp-ticks">' + "".join(f"<li>{TICK}<span>{x}</span></li>" for x in items) + "</ul>"
    return '<ol class="lp-steps">' + "".join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in items) + "</ol>"


n = 0
for z, t in T.items():
    shell = (OUT / f"service-business{z}.html").read_text(encoding="utf-8")
    m = re.search(r'  <main id="main".*?</main>', shell, re.S)
    head0, foot0 = shell[:m.start()], shell[m.end():]
    names, groups = labels(OUT, z), directory(OUT, z)
    # Opening hours for the contact card: the homepage's own words.
    home = (OUT / f"{'zh' if z else 'index'}.html").read_text(encoding="utf-8")
    hours = re.search(r'<dl class="hours".*?</dl>', home, re.S)[0].replace('class="hours"', 'class="lp-hours"')
    for lic in LICENSES:
        d, name = lic[t["lang"]], f"license-{lic['slug']}"
        wa = WA + quote(d["wa"], safe="")
        h = re.sub(r"<title>.*?</title>", f"<title>{d['name']}{t['sfx']}</title>", head0)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + re.sub(r"<[^>]+>", "", d["lead"]), h)
        h = h.replace("service-business", name).replace('<body class="page-service">', '<body class="page-license">')
        h = re.sub(r'  <link rel="stylesheet" href="(?:guide|service)\.css[^\n]*\n', "", h)
        f = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot0)
        f = re.sub(r'  <script src="(?:service|cert)\.js[^\n]*\n', "", f)
        secs, toc = "", ""
        for sid, head, kind, items in d["sections"]:
            if head:
                secs += ("</section>\n" if secs else "") + f'        <section id="{sid}"><h2>{head}</h2>{body(kind, items)}'
                toc += f'<li><a href="#{sid}">{head}</a></li>'
            else:
                secs += body(kind, items)
        secs += "</section>"
        toc += f'<li><a href="#related">{t["related"]}</a></li>'
        mine = next(g for g in groups if any(p == f"{name}{z}.html" for p, _ in g[2]))
        rel = [(f"service-{lic['parent']}{z}.html", names[f"service-{lic['parent']}"])] + [x for x in mine[2] if x[0] not in (f"{name}{z}.html", f"service-{lic['parent']}{z}.html")][:4]
        rel_html = "".join(f'<li><a href="{p}"><span>{l}</span>{ARROW}</a></li>' for p, l in rel)
        main = f'''  <main id="main">
    <section class="lp-hero" aria-labelledby="lp-title">
      <div class="container lp-hero-row">
        <div>
          <nav class="lp-crumb" aria-label="{t['crumb']}"><a href="{t['home']}#services">{t['services']}</a><span aria-hidden="true">/</span><span aria-current="page">{d['name']}</span></nav>
          <h1 id="lp-title">{d['h1']}</h1>
          <p class="lead">{d['lead']}</p>
          <div class="lp-actions"><a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{t['ask']}</a><a class="link-arrow" href="check{z}.html"><span>{t['check']}</span>{ARROW}</a></div>
        </div>
        <img class="lp-art" src="assets/images/art-{lic['art']}.svg" width="400" height="380" alt="">
      </div>
    </section>

    <div class="container lp-body">
      <div class="lp-main">
{secs}
        <section id="related" class="lp-related" aria-labelledby="lp-rel"><h2 id="lp-rel">{t['related']}</h2><ul>{rel_html}</ul><a class="link-arrow" href="{t['home']}#services"><span>{t['all']}</span>{ARROW}</a></section>
      </div>
      <!-- Beside the text on wide screens: how to reach us, then the parts of the page (marked by guide.js). -->
      <div class="lp-aside">
        <div class="lp-card">
          <p class="lp-card-title">{t['talk']}</p>
          <a class="btn btn-ink" href="{wa}" rel="noopener" target="_blank">{t['ask']}</a>
          <ul><li><a href="{wa}" rel="noopener" target="_blank"><span>WhatsApp</span> <b class="num">016-439 7178</b></a></li><li><a href="tel:+60391082871"><span>{t['call']}</span> <b class="num">03-9108 2871</b></a></li></ul>
          {hours}
        </div>
        <nav class="lp-side" aria-label="{t['toc']}"><p>{t['toc']}</p><ol>{toc}</ol></nav>
      </div>
    </div>

    <section class="lp-cta" aria-label="{t['cta_btn']}"><div class="container"><p>{t['cta']}</p><a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{t['cta_btn']}</a></div></section>
  </main>'''
        (OUT / f"{name}{z}.html").write_text(h + main + f, encoding="utf-8", newline="\n"); n += 1
print("ok", n, "pages")
