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
# (width, colour, drawing)
SCENES = [("b4", "c-blue", "talk"), ("b4", "c-amber", "check"), ("b4", "c-royal", "one"), ("b7", "c-sky", "docs"), ("b5", "c-sand", "early"), ("b5", "c-green", "renew")]

# Our team: names, roles and the two companies as confirmed on the earlier team page.
TEAM = {
 "": dict(title="Our team", desc="Meet the people who lead Toh’s Sign Informatic and Toh’s Sign Consultancy, licensing consultants in Kuala Lumpur since 1997.",
  h1=("The team behind", "every license."), lead="Two companies, one team. Since 1997 we have prepared, submitted and tracked license applications for Malaysian businesses. Here is who does what.",
  members="Members of Toh’s Sign", two="Two companies, one team",
  people=[("ck-toh", "CK Toh", "Founder · CEO and HR"), ("may-lee", "May Lee", "General Manager"), ("chloe", "Chloe", "Account Manager"), ("pecky", "Pecky", "Admin Consultant"), ("mahe-v", "Mahe.V", "Admin Operations Manager"), ("azir", "Azir", "Liaison Manager")],
  cos=[("informatic", "Parent company · Est. 1997", "Toh’s Sign Informatic Sdn Bhd", "713854-H", "Founded in 1997 by CK Toh.", ["Business licensing", "Advertisement licensing", "Entertainment licensing"]),
       ("consultancy", "Subsidiary · For complex matters", "Toh’s Sign Consultancy Sdn Bhd", "1563660-H", "Takes on the approvals that need specialists.", ["Engineering and building plan approvals", "KKM and MOTAC", "MIDA", "Industry certifications"])],
  join=("Want to work with us?", "Our team includes consultants, liaison officers, account managers, accountants, admin and marketing staff.", "See careers"), portrait="Portrait of "),
 "-zh": dict(title="我们的团队", desc="认识带领 Toh’s Sign Informatic 与 Toh’s Sign Consultancy 的团队：自1997年起服务吉隆坡企业的执照顾问。",
  h1=("每一份执照", "背后的团队"), lead="一个团队，一站式服务。自1997年起，我们为马来西亚企业准备、提交并跟进执照申请。认识带领我们的人。",
  members="Toh’s Sign 团队成员", two="两家公司，一个团队",
  people=[("ck-toh", "CK Toh", "创办人 · 总裁兼人力资源"), ("may-lee", "May Lee", "总经理"), ("chloe", "Chloe", "客户经理"), ("pecky", "Pecky", "行政顾问"), ("mahe-v", "Mahe.V", "行政运营经理"), ("azir", "Azir", "联络经理")],
  cos=[("informatic", "母公司 · 创立于1997年", "Toh’s Sign Informatic Sdn Bhd", "713854-H", "由 CK Toh 于1997年创办。", ["营业执照", "广告执照", "娱乐执照"]),
       ("consultancy", "子公司 · 专门处理复杂事务", "Toh’s Sign Consultancy Sdn Bhd", "1563660-H", "负责需要专业人员的审批。", ["工程及建筑图审批", "卫生部（KKM）及 MOTAC", "MIDA", "行业认证"])],
  join=("想加入我们吗？", "我们的团队由顾问、联络专员、客户经理、会计、行政及市场营销人员组成。", "查看招聘"), portrait="人像："),
}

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
  chat_h="Tell us what you need", chat_lead="Answer three quick questions and your WhatsApp message writes itself. Nothing is sent until you press send there.",
  q=["Hi! Your first consultation is free. What do you need help with?", "Where is it?", "How far along are you?", "Anything else we should know? You can leave this empty."], change="Change", scan="On a computer? Scan this with your phone.",
  ready_h="Have these ready if you can", ready=["Your SSM registration", "The address of the premises", "A floor plan or a few photos", "Any letter or notice you have received"], ready_p="You can message us without them too. For the full list, open a checklist:",
  lists=["Business", "Entertainment", "Advertisement", "Engineering"], days=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
  more_ph="For example: a café in Cheras, opening in March", go="Open in WhatsApp", preview="Your message",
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
  chat_h="告诉我们您的需求", chat_lead="回答三个简单问题，WhatsApp 信息就会自动写好。您在 WhatsApp 按下发送之前，不会发出任何内容。",
  q=["您好！首次咨询免费。您需要什么帮助？", "地点在哪里？", "您目前在哪个阶段？", "还有什么想告诉我们的吗？可以留空。"], change="更改", scan="正在使用电脑？用手机扫描此码。",
  ready_h="方便的话，请先准备", ready=["SSM 注册资料", "营业场所地址", "平面图或几张照片", "您收到的任何信函或通知"], ready_p="没有这些也可以联系我们。完整清单请看：",
  lists=["营业执照", "娱乐执照", "广告执照", "工程图纸"], days=["一", "二", "三", "四", "五", "六", "日"],
  more_ph="例如：蕉赖的咖啡馆，三月开业", go="在 WhatsApp 打开", preview="您的信息",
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
        h = h.replace('<body class="page-service">', f'<body class="page-{name}">').replace("</head>", '</head>')
        f = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot0)
        f = re.sub(r'  <script src="(?:guide|service)\.js[^\n]*\n', "", f)
        if name == "contact":
            f = f.replace("</body>", '  <script src="contact.js?v=3" defer></script>\n</body>')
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
    for (dt, dd), (w, look, art), (href, txt) in zip(items, SCENES, t["links"]):
        link = f'<a class="link-arrow" href="{href}"><span>{txt}</span>{ARROW}</a>' if href else f'<a class="link-arrow" href="{wa_free}" rel="noopener" target="_blank"><span>{txt}</span>{ARROW}</a>'
        scenes += f'''
      <section class="box {w} {look}"><div class="box-in is-side"><img class="box-art" src="assets/images/art-w-{art}.svg" width="400" height="380" alt="" loading="lazy"><div><h2>{dt}</h2><p>{dd}</p>{link}</div></div></section>'''
    flow = "".join(f"<li>{x}</li>" for x in t["flow"])
    page("why", t["why_desc"], f'''  <main id="main">
    <!-- One bento grid: the title, six promises, the path of a case, the numbers, the clients. -->
    <div class="bento">
      <section class="box b8 c-royal is-title" aria-labelledby="wy-title"><div class="box-in"><div><h1 id="wy-title">{one(r'id="why-title">(.*?)</h2>', why)}</h1><p>{one(r'<p class="lead">(.*?)</p>', why)}</p></div></div></section>
      <section class="box c-amber is-ask"><div class="box-in"><img class="box-art" src="assets/images/art-other.svg" width="400" height="380" alt=""><div><h2>{t['quiz']}</h2><a class="btn btn-ink" href="check{z}.html">{t['quiz_go']}</a><a class="btn" {ask} rel="noopener" target="_blank">{ask_txt}</a></div></div></section>{scenes}
      <section class="box b7" aria-labelledby="wy-flow"><div class="box-in is-side"><h2 id="wy-flow">{t['flow_h']}</h2><ol class="flow">{flow}</ol></div></section>
    </div>
    <section class="record" aria-label="{t['record']}"><div class="container">{figs}</div></section>
    <div class="bento">
      <section class="box b12 is-clients" aria-labelledby="wy-clients"><div class="box-in"><div><h2 id="wy-clients">{one(r'id="clients-title">(.*?)</h2>', clients)}</h2><p>{one(r'<p class="lead">(.*?)</p>', clients)}</p></div>
        {re.search(r'<ul class="cloud">.*?</ul>', clients, re.S)[0]}</div></section>
    </div>
  </main>''')

    # ---------- About ----------
    ab = cut(home, '<section id="about"', "</section>")
    facts = re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", ab, re.S)
    paras = re.findall(r"<p>(.*?)</p>", cut(ab, 'class="about-text"', "</div>"), re.S)
    team = cut(home, '<section id="team"', "</section>")
    cos = re.findall(r'<img class="group-mark" src="([^"]*)".*?<p class="eyebrow">(.*?)</p>\s*<p class="group-name">(.*?) <span class="group-reg num">(.*?)</span></p>\s*<p class="group-role">(.*?)</p>', team, re.S)
    assert len(facts) == 4 and len(cos) == 2
    ppl = re.search(r'<ul class="people">.*?</ul>', team, re.S)[0]
    fact_html = "".join(f'<section class="box {w} {c} is-fact"><div class="box-in"><h2>{x}</h2><p>{y}</p></div></section>' for (x, y), (w, c) in zip(facts, [("b7", "c-field"), ("b5", "c-sky"), ("b5", "c-amber"), ("b7", "c-green")]))
    co_html = "".join(f'''<section class="box b6 is-co"><div class="box-in"><img src="{i}" width="192" height="192" alt="" loading="lazy"><p class="kind">{k}</p><h2>{n}</h2><p>{t['reg']} <b class="num">{r}</b></p><p>{role}</p></div></section>''' for i, k, n, r, role in cos)
    ceo = one(r'<p class="person-role">(.*?)</p>', ppl)
    page("about", t["about_desc"], f'''  <main id="main">
    <div class="bento">
      <section class="box b7 c-navy is-title" aria-labelledby="ab-title"><div class="box-in"><div><h1 id="ab-title">{one(r'id="about-title">(.*?)</h2>', ab)}</h1><p>{one(r'<p class="lead">(.*?)</p>', ab)}</p></div></div></section>
      <div class="box b5 c-amber is-year" aria-hidden="true"><div class="box-in"><p>{t['since']}</p><b class="num">1997</b></div></div>
      <figure class="box is-photo"><img src="assets/team/ck-toh.jpg" width="480" height="797" alt="CK Toh"><p>CK Toh · {ceo}</p></figure>
      <div class="box c-pale is-text"><div class="box-in"><p>{paras[0]}</p></div></div>
      <div class="box is-text"><div class="box-in"><p>{paras[1]}</p></div></div>
      {fact_html}
    </div>
    <section class="record" aria-label="{t['record']}"><div class="container">{figs}</div></section>
    <div class="bento">
      {co_html}
      <section class="box b12 c-pale is-team" aria-labelledby="ab-team"><div class="box-in"><h2 id="ab-team">{one(r'id="team-title">(.*?)</h2>', team)}</h2>
        {ppl}
        <div class="box-links"><a class="btn btn-ink" href="team{z}.html">{t['meet']}</a><a class="btn" href="careers{z}.html">{t['join']}</a></div></div></section>
    </div>
  </main>''')

    # ---------- Our team ----------
    m = TEAM[z]
    t["team"] = m["title"]
    cards = "".join(f'''
      <article class="box is-person{' is-lead' if n == 0 else ''}" id="p-{k}"><img src="assets/team/{k}.jpg" width="480" height="797" alt="{m['portrait']}{name}"><div><h3>{name}</h3><p>{role}</p></div></article>''' for n, (k, name, role) in enumerate(m["people"]))
    sheets = "".join(f'''
      <section class="box b6 is-co"><div class="box-in"><img src="assets/images/mark-{k}.png" width="192" height="192" alt="" loading="lazy"><p class="kind">{kind}</p><h3>{name}</h3><p>{t['reg']} <b class="num">{reg}</b></p><p>{txt}</p><ul>{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in does)}</ul></div></section>''' for k, kind, name, reg, txt, does in m["cos"])
    marks = '<div class="marks"><img src="assets/images/mark-informatic.png" width="192" height="192" alt="" loading="lazy"><img src="assets/images/mark-consultancy.png" width="192" height="192" alt="" loading="lazy"></div>'
    page("team", m["desc"], f'''  <main id="main">
    <!-- One bento grid: the title, six portraits, the two companies, careers. -->
    <div class="bento">
      <section class="box b8 c-navy is-title" aria-labelledby="tm-title"><div class="box-in"><div><h1 id="tm-title">{m['h1'][0]} <span class="tm-mark">{m['h1'][1]}</span></h1><p>{m['lead']}</p></div></div></section>
      <div class="box c-sky is-marks"><div class="box-in">{marks}<h2>{m['members']}</h2></div></div>{cards}
      <section class="box b8 c-amber is-ask is-join" aria-labelledby="j-title"><div class="box-in is-side"><div><h2 id="j-title">{m['join'][0]}</h2><p>{m['join'][1]}</p></div><div><a class="btn btn-ink" href="careers{z}.html">{m['join'][2]}</a></div></div></section>
    </div>
    <div class="bento" role="group" aria-label="{m['two']}">{sheets}
    </div>
  </main>''')

    # ---------- Contact ----------
    ct = cut(home, '<section id="contact"', "</section>")
    addr = re.search(r"<address.*?</address>", ct, re.S)[0]
    hours = re.search(r'<dl class="hours".*?</dl>', ct, re.S)[0]

    def turn(n, name, opts):
        pills = "".join(f'<label class="ct-pill"><input type="radio" name="{name}" value="{o}"><span>{o}</span></label>' for o in opts)
        return f'''
          <div class="turn" role="radiogroup"{" hidden" if n else ""} aria-labelledby="q{n}"><p class="bubble" id="q{n}">{t['q'][n]}</p><div class="turn-pick">{pills}<button class="turn-edit" type="button">{t['change']}</button></div></div>'''
    lists = "".join(f'<a class="btn" href="service-{s}{z}.html#docs">{n}</a>' for s, n in zip(("business", "entertainment", "advertisement", "engineering"), t["lists"]))
    page("contact", t["contact_desc"], f'''  <main id="main">
    <div class="bento">
      <!-- The chat asks one question at a time and writes the WhatsApp message (contact.js). -->
      <section class="box b8 c-royal is-chat" aria-labelledby="ct-title"><div class="box-in">
        <div><h1 id="ct-title">{t['chat_h']}</h1><p>{t['chat_lead']}</p></div>
        <form class="chat">{turn(0, "topic", t["topics"])}{turn(1, "place", t["places"])}{turn(2, "stage", t["stages"])}
          <div class="turn" hidden><label class="bubble" for="ct-more">{t['q'][3]}</label><textarea id="ct-more" name="more" rows="2" maxlength="400" placeholder="{t['more_ph']}"></textarea></div>
          <div class="composer"><p class="visually-hidden">{t['preview']}</p><p class="ct-preview" data-parts="{"|".join(t['msg'])}">{t['msg'][0]}</p><a class="btn btn-primary ct-go" href="{WA}" rel="noopener" target="_blank">{t['go']}</a></div>
        </form></div></section>
      <div class="ct-side">
        <div class="box is-way ct-now" data-open="{t['open']}" data-closed="{t['closed']}"><div class="box-in"><span class="num"><i class="ct-dot"></i><span class="ct-time">{one(r'<dt>(.*?)</dt>', hours)}</span> <span class="ct-tz" hidden>{t['tz']}</span></span><b class="ct-state">{one(r'<dd[^>]*>(.*?)</dd>', hours)}</b></div></div>
        <a class="box c-amber is-way is-wa" href="{wa_free}" rel="noopener" target="_blank"><div class="box-in"><span>{t['wa']}</span><b class="num">016-439 7178</b><div class="ct-qr"><img src="assets/images/qr-whatsapp.svg" width="116" height="116" alt=""><p>{t['scan']}</p></div></div>{ARROW}</a>
        <a class="box c-field is-way" href="tel:+60391082871"><div class="box-in"><span>{t['call']}</span><b class="num">03-9108 2871</b></div>{ARROW}</a>
        <a class="box c-sky is-way" href="mailto:info@tohssign.my"><div class="box-in"><span>{t['email']}</span><b>info@tohssign.my</b></div>{ARROW}</a>
      </div>
      <section class="box b7 is-ready" aria-labelledby="ct-ready"><div class="box-in is-side"><img class="box-art" src="assets/images/art-w-docs.svg" width="400" height="380" alt="" loading="lazy"><div><h2 id="ct-ready">{t['ready_h']}</h2>
        <ul>{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in t["ready"])}</ul><p>{t['ready_p']}</p><div class="ready-links">{lists}</div></div></div></section>
      <section class="box b5 c-navy is-week" aria-labelledby="ct-hours"><div class="box-in"><h2 id="ct-hours">{t['hours']}</h2>
        <ol class="week" aria-hidden="true">{"".join(f"<li><i></i><span>{d}</span></li>" for d in t["days"])}</ol>{hours}</div></section>
      <a class="box b8 is-map" href="{MAPS}" rel="noopener" target="_blank"><img src="assets/images/art-w-map.svg" width="400" height="380" alt="" loading="lazy"><span>{t['maps']}</span></a>
      <section class="box c-sand is-office" aria-labelledby="ct-office"><div class="box-in"><h2 id="ct-office">{t['office']}</h2>{addr}</div></section>
      <section class="box b12 c-amber is-ask"><div class="box-in"><h2>{t['quiz']}</h2><a class="btn btn-ink" href="check{z}.html">{t['quiz_go']}</a></div></section>
    </div>
  </main>''')
print("ok 8 pages")
