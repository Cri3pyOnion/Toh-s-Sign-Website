"""Runs after the page builders: gives every page the same menu and footer links, and service pages their jump bar.
One place to change the site's navigation. Run from redesign/: python -X utf8 -I ../content-sources/chrome.py . (safe to run again)"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from guides_content import GUIDES
OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
DOWN = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M5 7.5 10 12.5 15 7.5"/></svg>'
SLUGS = ["business", "entertainment", "advertisement", "engineering", "compliance"]
T = {
    "": dict(services="Services", licenses="Licenses and approvals", guides="Step-by-step guides", check="Not sure which one you need? Take the license check",
             about="About", contact="Contact", f_about="About Toh’s Sign", f_team="Our team", f_careers="Careers", f_contact="Contact", toc="On this page"),
    "-zh": dict(services="服务", licenses="执照与审批", guides="分步指南", check="不确定需要哪一种？做个执照测试",
                about="关于我们", contact="联系我们", f_about="关于 Toh’s Sign", f_team="我们的团队", f_careers="加入我们", f_contact="联系我们", toc="本页内容"),
}
names = {}
for z, home in (("", "index.html"), ("-zh", "zh.html")):
    s = (OUT / home).read_text(encoding="utf-8")
    names[z] = [re.search(rf'<li><a href="service-{k}{z}\.html">(.*?)</a></li>', s)[1] for k in SLUGS]
done = 0
for p in sorted(OUT.glob("*.html")):
    s = p.read_text(encoding="utf-8")
    z = "-zh" if 'lang="zh-Hans"' in s[:300] else ""
    t, lang, name = T[z], ("zh" if z else "en"), p.stem
    inside = name.startswith(("service-", "guide-", "check"))
    cur = lambda n: ' aria-current="page"' if name in (n, n + "-zh") else ""
    svc = "".join(f'<li><a href="service-{k}{z}.html"{cur("service-" + k)}>{n}</a></li>' for k, n in zip(SLUGS, names[z]))
    gds = "".join(f'<li><a href="guide-{g["slug"]}{z}.html"{cur("guide-" + g["slug"])}><small>{g["agency"]}</small><span>{g[lang]["nav"]}</span></a></li>' for g in GUIDES)
    menu = f'''<!--menu--><ul id="menu" class="menu">
          <li class="has-sub"><button class="sub-toggle{" is-current" if inside else ""}" type="button" aria-expanded="false" aria-controls="sub-services">{t["services"]}{DOWN}</button>
            <div class="sub" id="sub-services">
              <div class="sub-col"><p class="sub-title">{t["licenses"]}</p><ul>{svc}</ul></div>
              <div class="sub-col"><p class="sub-title">{t["guides"]}</p><ul>{gds}</ul></div>
              <a class="sub-foot" href="check{z}.html"{cur("check")}><span>{t["check"]}</span>{ARROW}</a>
            </div></li>
          <li><a href="about{z}.html"{cur("about")}>{t["about"]}</a></li>
          <li><a href="contact{z}.html"{cur("contact")}>{t["contact"]}</a></li>
        </ul><!--/menu-->'''
    s, n = re.subn(r'<!--menu-->.*?<!--/menu-->|<ul id="menu" class="menu">.*?</ul>', lambda m: menu, s, count=1, flags=re.S)
    assert n == 1, p
    title = re.search(r'<p id="ft-company" class="foot-title">(.*?)</p>', s)[1]
    foot = f'''<nav aria-labelledby="ft-company"><p id="ft-company" class="foot-title">{title}</p><ul class="foot-list">
          <li><a href="about{z}.html">{t["f_about"]}</a></li>
          <li><a href="about{z}.html#team">{t["f_team"]}</a></li>
          <li><a href="about{z}.html#careers">{t["f_careers"]}</a></li>
          <li><a href="contact{z}.html">{t["f_contact"]}</a></li>
          <li><a href="https://www.facebook.com/tohssignlicense.my" rel="noopener" target="_blank">Facebook</a></li>
        </ul></nav>'''
    s, n = re.subn(r'<nav aria-labelledby="ft-company">.*?</nav>', lambda m: foot, s, count=1, flags=re.S)
    assert n == 1, p
    # Service pages: a bar to jump straight to a part of the page (marked by guide.js).
    if name.startswith("service-") and 'class="gd-toc"' not in s:
        s = s.replace('<section class="sv-handle"', '<section id="handle" class="sv-handle"', 1)
        parts = [(i, re.search(rf'<section id="{i}".*?<h2[^>]*>(.*?)</h2>', s, re.S)) for i in ("handle", "glance", "docs", "steps", "before", "faq")]
        items = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", m[1])}</a></li>' for i, m in parts if m)
        a = s.index('<section class="svc-hero"'); b = s.index("</section>", a) + len("</section>")
        s = s[:b] + f'\n    <nav class="gd-toc" aria-label="{t["toc"]}"><ol>{items}</ol></nav>' + s[b:]
    p.write_text(s, encoding="utf-8", newline="\n"); done += 1
print("ok", done, "pages")
