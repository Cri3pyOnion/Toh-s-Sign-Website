"""Builds the About page in English and Chinese (the firm, companies, people and careers in one place).
Wording comes from about_text.json; header and footer from the service pages.
Run from redesign/ after services_gen.py: python -I ../content-sources/pages_gen.py ."""
import json, re, sys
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
  cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation",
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
  cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询",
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
    shell = (Path(__file__).parent / "parts" / f"shell{z}.html").read_text(encoding="utf-8")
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
        h = h.replace('<body class="page-service">', f'<body class="page-{name}">').replace("</head>", '  <link rel="stylesheet" href="pages.css?v=7">\n</head>')
        f = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot0)
        f = re.sub(r'  <script src="(?:guide|service|cert)\.js[^\n]*\n', "", f)
        (OUT / f"{name}{z}.html").write_text(h + main + f, encoding="utf-8", newline="\n")

    # ---------- About: the firm, its two companies, the people, and working here ----------
    d = json.loads((Path(__file__).parent / "about_text.json").read_text(encoding="utf-8"))[z]
    title = one(r'id="about-title">(.*?)</h2>', cut(home, '<section id="about"', "</section>"))
    fact_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in d["facts"])
    co_html = "".join(f"""<article class="ab-co"><img src="{c['img']}" width="192" height="192" alt="" loading="lazy"><p class="ab-kind">{c['kind']} · {c['est']}</p><h3>{c['name']}</h3><p class="ab-reg">{c['reg']} <b class="num">{c['num']}</b></p><p>{c['text']}</p><ul>{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in c['list'])}</ul></article>""" for c in d["cos"])
    mem = "".join(f'<li class="member"><div class="member-photo"><img src="{i}" width="480" height="797" alt="{n}" loading="lazy"></div><h3 class="member-name">{n}</h3><p class="member-role">{r}</p></li>' for i, n, r in d["members"])
    roles = "".join(f"<li>{x}</li>" for x in d["roles"])
    page("about", t["about_desc"], f"""  <main id="main">
    <section class="ab-hero" aria-labelledby="ab-title">
      <div class="container">
        <div><h1 id="ab-title">{title}</h1><p class="lead">{d['lead']}</p></div>
        <figure><img src="assets/team/ck-toh.jpg" width="480" height="797" alt="CK Toh"></figure>
      </div>
      <p class="ab-year" aria-hidden="true"><span>{t['since']}</span>1997</p>
    </section>

    <section class="ab-text"><div class="container">{"".join(f"<p>{x}</p>" for x in d['paras'])}</div></section>

    <section class="ab-facts"><div class="container"><dl>{fact_html}</dl></div></section>

    <!-- The two companies on licence sheets. -->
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
    <section class="lp-cta" aria-label="{t['cta_btn']}"><div class="container"><p>{t['cta']}</p><a class="btn btn-primary" href="{wa_free}" rel="noopener" target="_blank">{t['cta_btn']}</a></div></section>
  </main>""")
print("ok 2 pages")
