"""Builds one page per license, in English and Chinese, all on the same layout.
Wording: detail_content.py, licenses_content.py (with the EXTRA additions) and guides_content.py. Header and footer: parts/shell.html.
Run from redesign/: python -X utf8 -I ../content-sources/detail_gen.py ."""
import re, sys, time
from html import escape
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).parent))
from detail_content import EXTRA, PAGES
from faq_content import FAQ
from guides_content import GUIDES
from licenses_content import LICENSES
from prepare_content import PREPARE
from directory import directory, labels

OUT, PARTS = Path(sys.argv[1]), Path(__file__).parent / "parts"
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
UP = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M5 12.5 10 7.5 15 12.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
WA = "https://wa.me/60164397178?text="
T = {
    "": dict(lang="en", home="./", services="Services", crumb="Breadcrumb", sections="Sections", ask="WhatsApp us about this", check="Not sure? Take the license check", toc="On this page",
             related="Related licenses", talk="Talk to us about this", call="Call", hours="Opening hours", all="See all licenses and approvals", cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation",
             h=dict(glance="At a glance", who="Who needs it", handle="What we handle", docs="Documents to prepare", steps="How the process works", know="Good to know", faq="Common questions"),
             agency="Agency", criteria="What MIDA looks at", send_h="What to send us first", send_lead="Send what you have. We confirm your exact list in the free consultation.",
             guide_lead="Requirements depend on your type of application. We confirm your exact list in the free consultation.",
             docs_lead="Requirements differ by council and by trade. We confirm your exact list in the free consultation.", docs_note="Tick what you already have. Your ticks stay in this browser tab until you close it, and nothing is sent until you press the button.",
             docs_intro="Hi Toh’s Sign, I’m asking about: {}.", have="I already have:", missing="I still need help with:", count="{n} of {t} ready", group="{n} of {t}", send="Send this list on WhatsApp"),
    "-zh": dict(lang="zh", home="zh.html", services="服务", crumb="面包屑导航", sections="目录", ask="用 WhatsApp 咨询此项", check="不确定？做个执照测试", toc="本页内容",
                related="相关执照", talk="和我们聊聊", call="致电", hours="营业时间", all="查看所有执照与审批", cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询",
                h=dict(glance="重点一览", who="哪些情况需要", handle="我们办理的项目", docs="需要准备的文件", steps="申请流程", know="须知", faq="常见问题"),
                agency="主管部门", criteria="MIDA 审核的标准", send_h="请先发给我们的资料", send_lead="请先提供手上已有的资料。我们会在免费咨询时确认您的确切清单。",
                guide_lead="所需文件视申请类型而定。我们会在免费咨询时确认您的确切清单。",
                docs_lead="各市政局及行业的要求不同。我们会在免费咨询时确认您的确切清单。", docs_note="勾选您已经有的文件。勾选记录只保留在此浏览器标签页，关闭后即删除；按下按钮之前，不会发送任何资料。",
                docs_intro="您好 Toh’s Sign，我想咨询：{}。", have="我已经准备好：", missing="我还需要协助：", count="已准备 {n} / {t} 项", group="{n} / {t}", send="用 WhatsApp 发送这份清单"),
}
GUIDE_ART = {"mida-manufacturing-licence": "machinery", "certificate-of-origin": "origin", "dosh-workplace": "workplace", "dosh-cf-pressure-plant": "pressure", "dosh-cf-lifting": "lifting", "doe-environmental": "environment"}


def from_license(lic, lang):
    """A page kept in licenses_content.py, in the shared section order: glance first, "know" last."""
    d, x = lic[lang], EXTRA[lic["slug"]][lang]
    glance, secs = [], []
    for sid, head, kind, items in d["sections"]:
        if sid == "what":
            glance.append((kind, items))
        elif not head:
            secs[-1][2].append((kind, items))
        elif sid == "docs":
            secs.append(["docs", None, [("docs", [(None, items)])]])
        else:
            secs.append([sid, None if sid == "know" else head, [(kind, items)]])
    secs = [["glance", None, glance + [("rows", x["rows"])]]] + secs
    for new in x.get("new", []):
        before = {"who": ("",), "docs": ("send", "steps", "know")}.get(new[0], ("know",))  # documents come before the steps on every page
        at = 1 if new[0] == "who" else next((i for i, s in enumerate(secs) if s[0] in before), len(secs))
        secs.insert(at, list(new))
    if x.get("know"):
        next(s for s in secs if s[0] == "know")[2].append(("ticks", x["know"]))
    ids = [s[0] for s in secs]
    if "docs" in ids and "steps" in ids and ids.index("docs") > ids.index("steps"):  # documents first, as on every other page
        secs.insert(ids.index("steps"), secs.pop(ids.index("docs")))
    return dict(name=x["name"], lead=d["lead"], wa=d["wa"], sections=secs) | ({"docs_lead": x["docs_lead"]} if x.get("docs_lead") else {})


def from_guide(g, lang, t):
    d = g[lang]
    know = [("know", None, [("ticks", d["notes"])])] if d.get("notes") else []
    crit = [("criteria", t["criteria"], [("rows", d["criteria"])])] if d.get("criteria") else []
    return dict(lead=d["lead"], wa=d["wa"], cta=d["cta"], docs_lead=t["guide_lead"], sections=[
        ("glance", None, [("p", d["what"]), ("rows", [(t["agency"], g["agency"])])]), ("who", None, [("ticks", d["who"])]), *crit, ("handle", None, [("ticks", d["help"])]),
        ("docs", None, [("docs", d["docs"])]), ("steps", None, [("steps", d["steps"])]), *know, ("faq", None, [("faq", d["faq"])])])


MARK = dict.fromkeys(("who", "before", "closed", "know", "no", "extra", "if", "kinds", "where", "ask", "sign"), "dot") | {"temp": "ring"}


def prepared(pid, d, lang, t):
    """Adds what to prepare and how it works to the pages that lack them (prepare_content.py): documents, then steps, then the notes."""
    x = PREPARE.get(pid)
    if not x:
        return
    secs = [s for s in d["sections"] if s[0] not in x.get("drop", ())]
    new = x[lang]
    if new.get("docs"):
        at = next((i for i, s in enumerate(secs) if s[0] in ("steps", "know", "sign")), len(secs))
        secs.insert(at, ["docs", t["send_h"] if x.get("head") else None, [("docs", new["docs"])]])
        if x.get("head"):
            d["docs_lead"] = t["send_lead"]
    if new.get("steps"):
        at = 1 + next(i for i, s in enumerate(secs) if s[0] == "docs")
        secs.insert(at, ["steps", None, [("steps", new["steps"])]])
    d["sections"] = secs


def block(kind, items, t, name, wa, docs_lead=None, mark="", pick=False):
    if kind == "p":
        return "".join(f"<p>{x}</p>" for x in items)
    if kind == "h3":
        return f"<h3>{items}</h3>"
    if kind == "ticks":  # a tick means "included" or "met"; notes and situations take a dot, things still pending an open ring
        if mark:
            return f'<ul class="lp-ticks is-{mark}">' + "".join(f"<li><span>{x}</span></li>" for x in items) + "</ul>"
        return '<ul class="lp-ticks">' + "".join(f"<li>{TICK}<span>{x}</span></li>" for x in items) + "</ul>"
    if kind == "steps":
        return '<ol class="lp-steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ol>"
    if kind == "rows":
        return '<dl class="lp-rows">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"
    if kind == "faq":
        return '<div class="lp-faq">' + "".join(f"<details><summary><span>{q}</span></summary><p>{a}</p></details>" for q, a in items) + "</div>"
    if kind == "docs":
        k, groups = 0, ""
        for title, docs in items:
            li = ""
            for x in docs:
                k += 1
                li += f'<li class="gd-doc"><input type="checkbox" id="doc-{k}"><label for="doc-{k}">{x}</label></li>'
            groups += '<div class="gd-docs-group">' + (f'<h3 class="gd-docs-title">{title}</h3>' if title else "") + f'<ul class="gd-doc-list">{li}</ul></div>'
        return (f'<p>{docs_lead or t["docs_lead"]}</p><div class="lp-docs" data-docs{' data-pick' if pick else ''} data-intro="{escape(t["docs_intro"].format(name))}" data-have="{escape(t["have"])}" data-missing="{escape(t["missing"])}" data-count-text="{escape(t["count"])}" data-group-text="{escape(t["group"])}">{groups}'
                f'<div class="gd-docs-foot" hidden><p class="gd-docs-count" data-docs-count></p><a class="btn btn-ink" data-docs-send href="{wa}" rel="noopener" target="_blank">{t["send"]}</a><p class="gd-docs-note">{t["docs_note"]}</p></div></div>')
    raise ValueError(kind)


def write(p, s):
    for _ in range(6):  # Windows now and then refuses a write for a moment
        try:
            return p.write_text(s, encoding="utf-8", newline="\n")
        except OSError:
            time.sleep(0.5)
    raise OSError(p)


n = 0
for z, t in T.items():
    lang = t["lang"]
    shell = (PARTS / f"shell{z}.html").read_text(encoding="utf-8")
    m = re.search(r'  <main id="main".*?</main>', shell, re.S)
    head0, foot0 = shell[:m.start()], shell[m.end():]
    home = (OUT / f"{'zh' if z else 'index'}.html").read_text(encoding="utf-8")
    hours = re.search(r'<dl class="hours".*?</dl>', home, re.S)[0].replace('class="hours"', f'class="lp-hours" aria-label="{t["hours"]}"')
    names, groups = labels(z), directory(z)
    pages = {p["id"]: (p["art"], p[lang]) for p in PAGES}
    pages.update({"license-" + l["slug"]: (l["art"], from_license(l, lang)) for l in LICENSES if l["slug"] in EXTRA})
    pages.update({"guide-" + g["slug"]: ("g-" + GUIDE_ART[g["slug"]], from_guide(g, lang, t)) for g in GUIDES})
    assert set(pages) == set(names), set(pages) ^ set(names)
    for pid, (_art, d) in pages.items():
        prepared(pid, d, lang, t)
        assert {"docs", "steps"} <= {x[0] for x in d["sections"]}, pid
    for pid, qa in FAQ.items():  # every license page ends with its questions; the guides bring their own
        pages[pid][1]["sections"] = list(pages[pid][1]["sections"]) + [("faq", None, [("faq", qa[1 if z else 0])])]
    assert all(d["sections"][-1][0] == "faq" for _a, d in pages.values())
    link = lambda s: re.sub(r"\[\[([\w-]+)\]\]", lambda x: f'<a href="{x[1]}{z}.html">{names[x[1]]}</a>', s)
    for key, title, items in groups:
        for i, (file, name) in enumerate(items):
            pid = file[:-len(f"{z}.html")]
            art, d = pages[pid]
            wa = WA + quote(d["wa"], safe="")
            plain = re.sub(r"<[^>]+>", "", d["lead"])
            h = re.sub(r"<title>.*?</title>", f"<title>{name} · Toh’s Sign</title>", head0)
            h = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + escape(plain), h)
            h = h.replace("service-business", pid).replace('<body class="page-service">', '<body class="page-license">')
            h = re.sub(r'  <link rel="stylesheet" href="(?:guide|service)\.css[^\n]*\n', "", h).replace("</head>", '  <link rel="stylesheet" href="detail.css?v=2">\n</head>')
            f = re.sub(r'  <script src="(?:service|cert)\.js[^\n]*\n', "", foot0)
            secs, toc = "", ""
            for sid, head, blocks in d["sections"]:
                head = head or t["h"][sid]
                key_part = ' class="is-key"' if sid in ("docs", "steps") else ""  # the two parts people come for carry the most weight
                secs += f'        <section id="{sid}"{key_part}><h2>{head}</h2>{"".join(block(k, x, t, name, wa, d.get("docs_lead"), MARK.get(sid, ""), d.get("pick")) for k, x in blocks)}</section>\n'
                toc += f'<li><a href="#{sid}">{head}</a></li>'
            toc += f'<li><a href="#related">{t["related"]}</a></li>'
            near = [items[(i + k) % len(items)] for k in range(1, min(4, len(items)))]
            rel = "".join(f'<li><a href="{p}"><span>{l}</span>{ARROW}</a></li>' for p, l in near)
            main = f'''  <main id="main">
    <section class="lp-hero" aria-labelledby="lp-title">
      <div class="container lp-hero-row">
        <div>
          <nav class="lp-crumb" aria-label="{t['crumb']}"><a href="{t['home']}#services">{t['services']}</a><span aria-hidden="true">/<wbr></span><a href="{t['home']}#dir-{key}">{title}</a><span aria-hidden="true">/<wbr></span><span aria-current="page">{name}</span></nav>
          <h1 id="lp-title">{name}</h1>
          <p class="lead">{d['lead']}</p>
          <div class="lp-actions"><a class="btn btn-primary btn-lg" href="{wa}" rel="noopener" target="_blank">{t['ask']}</a><a class="link-arrow" href="check{z}.html"><span>{t['check']}</span>{ARROW}</a></div>
        </div>
        <img class="lp-art" src="assets/images/art-{art}.svg" width="400" height="380" alt="" fetchpriority="high">
      </div>
    </section>

    <div class="container lp-body">
      <!-- Beside the text on wide screens: the parts of the page (marked by guide.js), then how to reach us. -->
      <div class="lp-aside">
        <nav class="lp-side" aria-label="{t['toc']}"><p>{t['toc']}</p><ol>{toc}</ol></nav>
        <div class="lp-card">
          <p class="lp-card-title">{t['talk']}</p>
          <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{t['ask']}</a>
          <ul><li><a href="{wa}" rel="noopener" target="_blank"><span>WhatsApp</span> <b class="num">016-439 7178</b></a></li><li><a href="tel:+60391082871"><span>{t['call']}</span> <b class="num">03-9108 2871</b></a></li></ul>
          {hours}
        </div>
      </div>
      <div class="lp-main">
        <!-- Phones and tablets: the parts of the page, folded. Wide screens have them in the side column. -->
        <details class="lp-jump"><summary><span>{t['toc']}</span></summary><nav aria-label="{t['toc']}"><ol>{toc}</ol></nav></details>
{secs}        <section id="related" class="lp-related" aria-labelledby="lp-rel"><h2 id="lp-rel">{t['related']}</h2><ul>{rel}</ul><a class="link-arrow" href="{t['home']}#services"><span>{t['all']}</span>{ARROW}</a></section>
      </div>
    </div>

    <section class="lp-cta" aria-label="{t['cta_btn']}"><div class="container"><p>{d.get('cta', t['cta'])}</p><a class="btn btn-primary btn-lg" href="{wa}" rel="noopener" target="_blank">{t['cta_btn']}</a></div></section>
  </main>
  <!-- Phones and tablets: the parts of the page and both ways to reach us, always at hand. guide.js fills the list and shows its button. -->
  <div class="gd-bar"><button class="btn gd-sections" type="button" aria-expanded="false" aria-controls="gd-panel" hidden>{t['sections']}{UP}</button><nav id="gd-panel" class="gd-panel" aria-label="{t['toc']}" hidden></nav><a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">WhatsApp</a><a class="btn" href="tel:+60391082871">{t['call']}</a></div>'''
            write(OUT / f"{pid}{z}.html", h + link(main) + f); n += 1
print("ok", n, "pages")
