"""Builds the Why us, About and Contact pages in English and Chinese.
Wording is read from the finished homepage (index.html, zh.html); header and footer from the service pages.
Run from redesign/ after services_gen.py: python -I ../content-sources/pages_gen.py ."""
import re, sys
from pathlib import Path

OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
WA = "https://wa.me/60164397178"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Centre+Point+Medan%2C+Taman+Connaught%2C+56000+Cheras%2C+Kuala+Lumpur"

# One scene per promise: colour (service palette), drawing.
SCENES = [("engineering", "talk"), ("business", "check"), ("entertainment", "one"), ("advertisement", "docs"), ("sand", "early"), ("environment", "renew")]

T = {
 "": dict(sfx_title=" · Toh’s Sign", why="Why us", about="About us", contact="Contact us",
  why_desc="How Toh’s Sign handles your license: a free first consultation, checks before filing, one consultant and renewal reminders.",
  about_desc="Toh’s Sign is a licensing consultancy in Kuala Lumpur, founded in 1997 by CK Toh.",
  contact_desc="WhatsApp, call, email or visit Toh’s Sign in Cheras, Kuala Lumpur. The first consultation is free.",
  links=[("check.html", "Check which license you need"), ("service-business.html#before", "See what to check first"), ("team.html", "Meet the team"),
         ("service-business.html#docs", "See a document checklist"), ("service-business.html#faq", "Read common questions"), (None, "Ask us to track your renewal")],
  flow_h="From first message to renewal", flow=["Free consultation", "Assess your chances", "Prepare the documents", "Submit and follow up", "Approval", "Renewal reminder"],
  record="Our track record", since="Since", companies="Two companies, one team", reg="Reg. no.", meet="Meet the team", join="Join our team",
  open="Open now", closed="Closed now", tz="Malaysian time", wa="WhatsApp", call="Call", email="Email", office="Visit our office", maps="Open in Google Maps", hours="Opening hours",
  build_h="Start your message", build_lead="Pick what fits and we’ll open WhatsApp with the message ready. Nothing is sent until you press send there.",
  about_q="What is it about?", where_q="Where is it?", stage_q="Where are you now?", more_q="Anything else? (optional)", more_ph="For example: a café in Cheras, opening in March", go="Open in WhatsApp", preview="Your message",
  topics=["Business or factory license", "Entertainment or liquor license", "Signboard or advertisement", "Drawings and plan approval", "MIDA, MITI, DOSH or DOE", "Not sure yet"],
  places=["Kuala Lumpur", "Selangor", "Another state"], stages=["Still planning", "Ready to apply", "Already open", "Rejected or got a notice", "Renewing"],
  msg=["Hi Toh’s Sign, I’d like a free consultation.", "About: ", "Location: ", "Stage: ", "Details: "], quiz="Not sure which license you need?", quiz_go="Take the license check"),
 "-zh": dict(sfx_title=" · Toh’s Sign", why="为什么选择我们", about="关于我们", contact="联系我们",
  why_desc="Toh’s Sign 如何办理您的执照：免费首次咨询、提交前先评估、专人负责，以及续期提醒。",
  about_desc="Toh’s Sign 是吉隆坡的执照咨询公司，由 CK Toh 于1997年创办。",
  contact_desc="通过 WhatsApp、电话、电子邮件联系 Toh’s Sign，或到访我们在吉隆坡蕉赖的办公室。首次咨询免费。",
  links=[("check-zh.html", "测试您需要哪种执照"), ("service-business-zh.html#before", "看看应先检查什么"), ("team-zh.html", "认识我们的团队"),
         ("service-business-zh.html#docs", "查看文件清单"), ("service-business-zh.html#faq", "阅读常见问题"), (None, "请我们跟进您的续期")],
  flow_h="从第一条信息到续期", flow=["免费咨询", "评估获批机会", "准备文件", "提交并跟进", "获批", "续期提醒"],
  record="我们的成绩", since="始于", companies="两家公司，一个团队", reg="注册编号", meet="认识我们的团队", join="加入我们的团队",
  open="营业中", closed="现已休息", tz="马来西亚时间", wa="WhatsApp", call="致电", email="电子邮件", office="到访办公室", maps="在 Google 地图打开", hours="营业时间",
  build_h="开始您的信息", build_lead="选择符合的项目，我们会打开 WhatsApp 并备好信息。您在 WhatsApp 按下发送之前，不会发出任何内容。",
  about_q="您想咨询什么？", where_q="地点在哪里？", stage_q="您目前在哪个阶段？", more_q="还有其他资料吗？（选填）", more_ph="例如：蕉赖的咖啡馆，三月开业", go="在 WhatsApp 打开", preview="您的信息",
  topics=["营业执照或工厂许可证", "娱乐或酒类执照", "招牌或广告", "图纸与建筑图审批", "MIDA、MITI、DOSH 或 DOE", "还不确定"],
  places=["吉隆坡", "雪兰莪", "其他州属"], stages=["还在计划", "准备申请", "已经营业", "被拒或收到通知", "续期"],
  msg=["您好 Toh’s Sign，我想预约免费咨询。", "咨询：", "地点：", "阶段：", "详情："], quiz="不确定需要哪种执照？", quiz_go="做执照测试"),
}


def cut(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]


def one(p, s):
    return re.search(p, s, re.S)[1].strip()


for z, t in T.items():
    home = (OUT / ("zh.html" if z else "index.html")).read_text(encoding="utf-8")
    shell = (OUT / f"service-business{z}.html").read_text(encoding="utf-8")
    m = re.search(r'  <main id="main".*?</main>', shell, re.S)
    head0, foot0 = shell[:m.start()], shell[m.end():]
    wa_free = one(r'class="btn btn-primary"\s+href="([^"]*)"', home)

    def page(name, desc, main):
        h = re.sub(r"<title>.*?</title>", f"<title>{t[name]}{t['sfx_title']}</title>", head0)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + desc, h)
        h = h.replace("service-business", name)
        h = re.sub(r' aria-current="page"(?=>[^<]*</a></li>)', "", h)
        h = h.replace(f'<li><a href="{name}{z}.html">', f'<li><a href="{name}{z}.html" aria-current="page">')
        h = re.sub(r'  <link rel="stylesheet" href="guide\.css[^\n]*\n', "", h)
        h = h.replace('<body class="page-service">', f'<body class="page-{name}">').replace("</head>", '  <link rel="stylesheet" href="pages.css?v=2">\n</head>')
        f = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot0)
        f = re.sub(r'  <script src="(?:guide|service)\.js[^\n]*\n', "", f)
        if name == "contact":
            f = f.replace("</body>", '  <script src="contact.js?v=1" defer></script>\n</body>')
        (OUT / f"{name}{z}.html").write_text(h + main + f, encoding="utf-8", newline="\n")

    # ---------- Why us ----------
    why = cut(home, '<section id="why"', "</section>")
    items = re.findall(r"<dt><span>(.*?)</span></dt><dd>(.*?)</dd>", why, re.S)
    assert len(items) == 6
    ask = one(r'<p class="sec-cta"><a class="btn"\s+(href="[^"]*")', why)
    ask_txt = one(r'<p class="sec-cta"><a class="btn"[^>]*>(.*?)</a>', why)
    figs = re.search(r'<dl class="figures">.*?</dl>', home, re.S)[0]
    clients = cut(home, 'aria-labelledby="clients-title"', "</section>")
    scenes = ""
    for (dt, dd), (look, art), (href, txt) in zip(items, SCENES, t["links"]):
        link = f'<a class="link-arrow" href="{href}"><span>{txt}</span>{ARROW}</a>' if href else f'<a class="link-arrow" href="{wa_free}" rel="noopener" target="_blank"><span>{txt}</span>{ARROW}</a>'
        scenes += f'''
        <li class="wy" data-service="{look}"><img src="assets/images/art-w-{art}.svg" width="400" height="380" alt="" loading="lazy"><div><h2>{dt}</h2><p>{dd}</p>{link}</div></li>'''
    flow = "".join(f"<li><span>{x}</span></li>" for x in t["flow"])
    page("why", t["why_desc"], f'''  <main id="main">
    <section class="wy-hero" aria-labelledby="wy-title">
      <div class="container"><h1 id="wy-title">{one(r'id="why-title">(.*?)</h2>', why)}</h1><p class="lead">{one(r'<p class="lead">(.*?)</p>', why)}</p></div>
    </section>

    <!-- Six promises, one scene each. -->
    <div class="wy-body"><div class="container"><ol class="wy-list">{scenes}
        </ol></div></div>

    <!-- The path of a case; the line draws itself while scrolling. -->
    <section class="wy-flow" aria-labelledby="wy-flow"><div class="container"><h2 id="wy-flow">{t['flow_h']}</h2><ol>{flow}</ol></div></section>

    <section class="pg-record" aria-label="{t['record']}"><div class="container">{figs}</div></section>

    <section class="pg-clients" aria-labelledby="wy-clients"><div class="container"><h2 id="wy-clients">{one(r'id="clients-title">(.*?)</h2>', clients)}</h2><p class="lead">{one(r'<p class="lead">(.*?)</p>', clients)}</p>
      {re.search(r'<ul class="cloud">.*?</ul>', clients, re.S)[0]}</div></section>

    <section class="pg-end"><div class="container"><p>{t['quiz']}</p><a class="btn btn-ink" href="check{z}.html">{t['quiz_go']}</a><a class="btn" {ask} rel="noopener" target="_blank">{ask_txt}</a></div></section>
  </main>''')

    # ---------- About ----------
    ab = cut(home, '<section id="about"', "</section>")
    facts = re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", ab, re.S)
    paras = re.findall(r"<p>(.*?)</p>", cut(ab, 'class="about-text"', "</div>"), re.S)
    team = cut(home, '<section id="team"', "</section>")
    cos = re.findall(r'<img class="group-mark" src="([^"]*)".*?<p class="eyebrow">(.*?)</p>\s*<p class="group-name">(.*?) <span class="group-reg num">(.*?)</span></p>\s*<p class="group-role">(.*?)</p>', team, re.S)
    assert len(facts) == 4 and len(cos) == 2
    ppl = re.search(r'<ul class="people">.*?</ul>', team, re.S)[0]
    fact_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    co_html = "".join(f'''<article class="ab-co"><img src="{i}" width="192" height="192" alt="" loading="lazy"><p class="ab-kind">{k}</p><h3>{n}</h3><p class="ab-reg">{t['reg']} <b class="num">{r}</b></p><p>{role}</p></article>''' for i, k, n, r, role in cos)
    page("about", t["about_desc"], f'''  <main id="main">
    <section class="ab-hero" aria-labelledby="ab-title">
      <div class="container">
        <div><h1 id="ab-title">{one(r'id="about-title">(.*?)</h2>', ab)}</h1><p class="lead">{one(r'<p class="lead">(.*?)</p>', ab)}</p></div>
        <figure><img src="assets/team/ck-toh.jpg" width="480" height="797" alt="CK Toh"></figure>
      </div>
      <p class="ab-year" aria-hidden="true"><span>{t['since']}</span>1997</p>
    </section>

    <section class="ab-text"><div class="container">{"".join(f"<p>{p}</p>" for p in paras)}</div></section>

    <section class="ab-facts"><div class="container"><dl>{fact_html}</dl></div></section>

    <section class="pg-record" aria-label="{t['record']}"><div class="container">{figs}</div></section>

    <!-- The two companies on licence sheets. -->
    <section class="ab-cos" aria-labelledby="ab-cos"><div class="container"><h2 id="ab-cos">{t['companies']}</h2><div>{co_html}</div></div></section>

    <section class="ab-team" aria-labelledby="ab-team"><div class="container"><h2 id="ab-team">{one(r'id="team-title">(.*?)</h2>', team)}</h2>
      {ppl}
      <p class="ab-links"><a class="btn btn-ink" href="team{z}.html">{t['meet']}</a><a class="btn" href="careers{z}.html">{t['join']}</a></p></div></section>
  </main>''')

    # ---------- Contact ----------
    ct = cut(home, '<section id="contact"', "</section>")
    addr = re.search(r"<address.*?</address>", ct, re.S)[0]
    hours = re.search(r'<dl class="hours".*?</dl>', ct, re.S)[0]

    def pills(name, opts):
        return "".join(f'<label class="ct-pill"><input type="radio" name="{name}" value="{o}"><span>{o}</span></label>' for o in opts)
    page("contact", t["contact_desc"], f'''  <main id="main">
    <section class="ct-hero" aria-labelledby="ct-title">
      <div class="container">
        <h1 id="ct-title">{one(r'id="contact-title">(.*?)</h2>', ct)}</h1>
        <p class="lead">{one(r'<p class="lead">(.*?)</p>', ct)}</p>
        <a class="ct-number" href="{wa_free}" rel="noopener" target="_blank"><span>{t['wa']}</span><b class="num">016-439 7178</b></a>
        <p class="ct-now" hidden data-open="{t['open']}" data-closed="{t['closed']}" data-tz="{t['tz']}"></p>
      </div>
    </section>

    <div class="ct-ways"><div class="container">
      <a class="ct-way" href="tel:+60391082871"><span>{t['call']}</span><b class="num">03-9108 2871</b>{ARROW}</a>
      <a class="ct-way" href="mailto:info@tohssign.my"><span>{t['email']}</span><b>info@tohssign.my</b>{ARROW}</a>
    </div></div>

    <!-- Message builder: composes the WhatsApp text from the choices (contact.js). -->
    <section class="ct-build" aria-labelledby="ct-build" hidden>
      <div class="container">
        <form>
          <h2 id="ct-build">{t['build_h']}</h2><p class="ct-lead">{t['build_lead']}</p>
          <fieldset><legend>{t['about_q']}</legend><div>{pills("topic", t["topics"])}</div></fieldset>
          <fieldset><legend>{t['where_q']}</legend><div>{pills("place", t["places"])}</div></fieldset>
          <fieldset><legend>{t['stage_q']}</legend><div>{pills("stage", t["stages"])}</div></fieldset>
          <label class="ct-more"><span>{t['more_q']}</span><textarea name="more" rows="3" maxlength="400" placeholder="{t['more_ph']}"></textarea></label>
        </form>
        <div class="phone">
          <p class="phone-top"><img src="assets/images/mark-informatic.png" width="192" height="192" alt="" loading="lazy">Toh’s Sign</p>
          <div class="phone-chat"><p class="visually-hidden">{t['preview']}</p><p class="ct-preview" data-parts="{"|".join(t['msg'])}"></p><a class="btn btn-primary ct-go" href="{WA}" rel="noopener" target="_blank">{t['go']}</a></div>
        </div>
      </div>
    </section>

    <section class="ct-office" aria-labelledby="ct-office">
      <div class="container">
        <a class="ct-map" href="{MAPS}" rel="noopener" target="_blank" aria-label="{t['maps']}"><img src="assets/images/art-w-map.svg" width="400" height="380" alt="" loading="lazy"></a>
        <div><h2 id="ct-office">{t['office']}</h2>{addr}<a class="btn btn-ink" href="{MAPS}" rel="noopener" target="_blank">{t['maps']}</a><h3>{t['hours']}</h3>{hours}</div>
      </div>
    </section>

    <section class="pg-end"><div class="container"><p>{t['quiz']}</p><a class="btn btn-ink" href="check{z}.html">{t['quiz_go']}</a></div></section>
  </main>''')
print("ok 6 pages")
