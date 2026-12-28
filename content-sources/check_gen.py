"""Builds check.html and check-zh.html ("Which license do I need?") in redesign/.
Header and footer are taken from the finished service pages, kept in parts/shell.html. Results use each license page's own name."""
import re, sys
from html import escape
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from directory import labels

OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'

T = {
 "en": dict(sfx="", title="Which license do I need?", sfx_title=" · Toh’s Sign",
  desc="Answer four short questions and see which licenses and approvals usually apply to your business in Kuala Lumpur or Selangor.",
  h1="Which license do I need?", lead="Four short questions. You’ll see what usually applies, what to prepare, and can send the result to us on WhatsApp.",
  step="Question {n} of 4", next="Next", back="Back", again="Start again", multi="Choose all that apply", see="Show my result",
  r_h="Here’s what usually applies to you", r_note="This is a guide, not a decision by the council. We confirm your exact list in the free consultation.",
  read="See documents and process", r_stage="Where you are now", send="Send my result on WhatsApp", nojs="Choose a service to see what it covers:",
  intro="Hi Toh’s Sign, I used the license check on your website.", a_lab="My answers:", r_lab="Likely needed:",
  q=[("kind", "What are you opening or running?", False,
      [("shop", "Shop, office or salon"), ("food", "Restaurant, café or food business"), ("night", "Bar, karaoke or live music venue"),
       ("factory", "Factory, workshop or warehouse"), ("sign", "Only a signboard or billboard"), ("event", "An event")]),
     ("has", "Which of these apply?", True,
      [("board", "A signboard outside"), ("alcohol", "Selling alcohol"), ("music", "Live music, karaoke or performances"),
       ("reno", "Renovating or changing the layout"), ("boiler", "A boiler or pressure vessel"), ("lift", "A lift, crane or vehicle lifter"), ("waste", "Smoke, dust, waste water or scheduled waste"),
       ("export", "Exporting goods made in Malaysia"), ("halal", "HALAL certification"), ("food", "Making or packing food"), ("import", "Importing goods"), ("foreign", "Foreign shareholders"), ("ssm", "Company not registered with SSM yet"), ("none", "None of these")]),
     ("where", "Where is it?", False, [("kl", "Kuala Lumpur"), ("sel", "Selangor"), ("other", "Another state"), ("unsure", "Not decided yet")]),
     ("stage", "Where are you now?", False,
      [("look", "Still looking for a unit"), ("signed", "Tenancy signed, not open yet"), ("open", "Already open, no license yet"),
       ("stuck", "Rejected, or got a notice"), ("renew", "Renewing or changing a license")])],
  r=[("kind:shop kind:food kind:night", "business", "You’ll be running a business from a premise, so the local council’s license comes first.", "service-business", "docs"),
     ("kind:factory", "g-factory", "A factory license depends on several departments, so it helps to map them out first.", "license-factory", "docs"),
     ("kind:night has:alcohol", "l-bottle", "Selling alcohol needs its own license, on top of the business license.", "license-liquor", "docs"),
     ("kind:night has:music", "l-music", "Live music, karaoke and public entertainment need their own approval, and the location matters.", "license-entertainment", "docs"),
     ("kind:event", "entertainment", "A short event the public can attend needs a license, even when it is held only once.", "license-event", "docs"),
     ("kind:sign has:board", "l-sign", "Signboards need a license before they go up.", "service-advertisement", "docs"),
     ("kind:sign", "advertisement", "A billboard or pylon sign that stands by itself needs approval of its location and structure first.", "license-billboard", "docs"),
     ("has:reno", "engineering", "Some layout changes need approved plans before the business license can be issued.", "license-renovation", "docs"),
     ("has:boiler", "g-pressure", "Steam boilers and pressure vessels need a Certificate of Fitness from DOSH.", "guide-dosh-cf-pressure-plant", "docs"),
     ("has:lift", "g-lifting", "Lifts, cranes and vehicle lifters need a Certificate of Fitness from DOSH.", "guide-dosh-cf-lifting", "docs"),
     ("has:waste", "g-environment", "Activities with emissions, effluent or scheduled waste involve the Department of Environment.", "guide-doe-environmental", "docs"),
     ("kind:factory", "g-machinery", "It depends on the size of your operation. The page explains who needs the licence and who gets an exemption letter.", "guide-mida-manufacturing-licence", "docs"),
     ("has:export", "g-origin", "It lets your buyer claim a lower import duty under a free trade agreement.", "guide-certificate-of-origin", "docs"),
     ("has:ssm", "l-company", "Every business license is issued to a registered business, so SSM registration comes first.", "license-company-registration", ""),
     ("has:halal", "l-food", "You need the certificate to use the Malaysian halal logo. We get your documents and team ready.", "license-halal", "docs"),
     ("kind:food has:food", "l-mesti", "Food premises register with the Ministry of Health. Food makers also need a food safety programme such as MeSTI.", "license-mesti", "docs"),
     ("has:import", "l-truck", "Some goods need a permit before they arrive. It depends on the product and its HS code.", "license-import-export", "docs"),
     ("has:foreign", "l-trade", "Companies with more than 50% foreign ownership need KPDN’s approval to trade.", "license-wrt", "docs")],
  st=[("look", "Send us the address before you sign. Not every unit can be licensed for every business."),
      ("signed", "Don’t renovate first. Some layout changes need approval before a license can be issued."),
      ("open", "Talk to us soon. The council can issue a compound for operating without a license."),
      ("stuck", "Send us what you submitted and any letters from the council. We can take over an application."),
      ("renew", "Tell us if your activity, owner or premise details have changed, so the license is amended correctly.")]),
 "zh": dict(sfx="-zh", title="我需要哪种执照？", sfx_title=" · Toh’s Sign",
  desc="回答四个简短问题，了解您在吉隆坡或雪兰莪的生意通常需要哪些执照与审批。",
  h1="我需要哪种执照？", lead="只需四个简短问题，即可了解通常需要办理的项目、要准备的文件，并可把结果用 WhatsApp 发给我们。",
  step="第 {n} 题，共 4 题", next="下一题", back="上一题", again="重新开始", multi="可多选", see="查看结果",
  r_h="您通常需要办理<wbr>以下项目", r_note="此结果仅供参考，并非市政局的决定。我们会在免费咨询时确认您的确切清单。",
  read="查看所需文件与流程", r_stage="您目前的情况", send="用 WhatsApp 发送结果", nojs="选择一项服务，了解详情：",
  intro="您好 Toh’s Sign，我在网站上做了执照测试。", a_lab="我的回答：", r_lab="可能需要：",
  q=[("kind", "您要开设或经营什么？", False,
      [("shop", "商店、办公室或美发美容店"), ("food", "餐厅、咖啡馆或食品生意"), ("night", "酒吧、卡拉OK或现场音乐场所"),
       ("factory", "工厂、维修厂或仓库"), ("sign", "只需要招牌或广告牌"), ("event", "举办活动")]),
     ("has", "以下哪些适用于您？", True,
      [("board", "店外有招牌"), ("alcohol", "售卖酒类"), ("music", "现场音乐、卡拉OK或表演"),
       ("reno", "装修或更改间隔"), ("boiler", "锅炉或压力容器"), ("lift", "电梯、起重机或汽车升降机"), ("waste", "烟、粉尘、废水或受管制废物"),
       ("export", "出口马来西亚制造的产品"), ("halal", "HALAL 清真认证"), ("food", "制造或包装食品"), ("import", "进口货物"), ("foreign", "有外资股东"), ("ssm", "公司还没有注册 SSM"), ("none", "以上皆无")]),
     ("where", "地点在哪里？", False, [("kl", "吉隆坡"), ("sel", "雪兰莪"), ("other", "其他州属"), ("unsure", "还没决定")]),
     ("stage", "您目前在哪个阶段？", False,
      [("look", "还在找单位"), ("signed", "已签租约，还没开业"), ("open", "已经营业，但没有执照"),
       ("stuck", "申请被拒或收到通知"), ("renew", "更新或更改执照")])],
  r=[("kind:shop kind:food kind:night", "business", "您会在一个场所经营生意，所以首先需要地方政府的执照。", "service-business", "docs"),
     ("kind:factory", "g-factory", "工厂执照涉及多个部门，先厘清需要哪些会更顺利。", "license-factory", "docs"),
     ("kind:night has:alcohol", "l-bottle", "售卖酒类需要自己的执照，单凭营业执照并不足够。", "license-liquor", "docs"),
     ("kind:night has:music", "l-music", "现场音乐、卡拉OK及公共娱乐需要相应的批准，而且地点很重要。", "license-entertainment", "docs"),
     ("kind:event", "entertainment", "公众可参加的短期活动，即使只办一次，也需要执照。", "license-event", "docs"),
     ("kind:sign has:board", "l-sign", "招牌必须先取得执照才能安装。", "service-advertisement", "docs"),
     ("kind:sign", "advertisement", "独立竖立的广告牌或立柱招牌，须先取得位置和结构批准。", "license-billboard", "docs"),
     ("has:reno", "engineering", "部分间隔更改必须先有获批的图纸，才能发出营业执照。", "license-renovation", "docs"),
     ("has:boiler", "g-pressure", "蒸汽锅炉和压力容器需要 DOSH 的合格证书（CF）。", "guide-dosh-cf-pressure-plant", "docs"),
     ("has:lift", "g-lifting", "电梯、起重机和汽车升降机需要 DOSH 的合格证书（CF）。", "guide-dosh-cf-lifting", "docs"),
     ("has:waste", "g-environment", "涉及废气、废水或受管制废物的活动，需要与环境局办理手续。", "guide-doe-environmental", "docs"),
     ("kind:factory", "g-machinery", "视您的营运规模而定，页面会说明谁需要执照，谁可申请豁免信。", "guide-mida-manufacturing-licence", "docs"),
     ("has:export", "g-origin", "让您的买家可以在自由贸易协定下享有较低的进口税。", "guide-certificate-of-origin", "docs"),
     ("has:ssm", "l-company", "所有营业执照都发给已注册的企业，所以第一步是向 SSM 注册。", "license-company-registration", ""),
     ("has:halal", "l-food", "使用马来西亚清真标志必须取得证书。我们协助备妥文件和团队。", "license-halal", "docs"),
     ("kind:food has:food", "l-mesti", "食品场所须向卫生部登记；食品制造商还需要 MeSTI 等食品安全计划。", "license-mesti", "docs"),
     ("has:import", "l-truck", "部分货物须在抵达前取得准证，视产品及 HS 编码而定。", "license-import-export", "docs"),
     ("has:foreign", "l-trade", "外资超过 50% 的公司，须取得 KPDN 批准才可经营贸易。", "license-wrt", "docs")],
  st=[("look", "签约前请先把地址发给我们。并非每个单位都能申请每种生意的执照。"),
      ("signed", "请先不要装修。部分间隔更改必须获批后，才能发出执照。"),
      ("open", "请尽快联系我们。无执照营业，市政局可以开出罚单。"),
      ("stuck", "请把您提交过的资料和市政局的信件发给我们，我们可以接手处理。"),
      ("renew", "如果营业性质、业主或场所资料有变，请告诉我们，以便正确更改执照。")]),
}

LOOK = {"g-pressure": "entertainment", "g-lifting": "business", "g-environment": "environment", "g-factory": "business", "g-machinery": "engineering", "g-origin": "advertisement", "l-bottle": "entertainment", "l-music": "entertainment", "l-sign": "advertisement", "l-company": "compliance", "other": "compliance", "l-food": "entertainment", "l-mesti": "business", "l-truck": "advertisement", "l-trade": "compliance"}

for lang, t in T.items():
    shell = (Path(__file__).parent / "parts" / f"shell{t['sfx']}.html").read_text(encoding="utf-8")
    head, rest = re.split(r'  <main id="main"[^>]*>', shell, maxsplit=1)
    foot = rest.split("  </main>", 1)[1]
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title']}{t['sfx_title']}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + t["desc"], head)
    head = head.replace("service-business", "check").replace('<body class="page-service">', '<body class="page-check">')
    head = re.sub(r' aria-current="page"(?=>[^<]*</a></li>)', "", head)
    head = re.sub(r'  <link rel="stylesheet" href="guide\.css[^\n]*\n', "", head)
    head = head.replace("</head>", '  <link rel="stylesheet" href="check.css?v=5">\n</head>')
    foot = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot)
    foot = re.sub(r'  <script src="(?:guide|service|cert)\.js[^\n]*\n', "", foot).replace("</body>", '  <script src="check.js?v=3" defer></script>\n</body>')
    qs = ""
    for n, (name, legend, multi, opts) in enumerate(t["q"], 1):
        kind = "checkbox" if multi else "radio"
        o = "".join(f'<label class="ck-opt"><input type="{kind}" name="{name}" value="{v}"><span>{lab}</span></label>' for v, lab in opts)
        qs += (f'          <fieldset class="ck-q" data-q="{name}"{"" if n == 1 else " hidden"}>\n            <legend tabindex="-1"><span class="ck-step">{t["step"].format(n=n)}</span>{legend}</legend>\n'
               + (f'            <p class="ck-hint">{t["multi"]}</p>\n' if multi else "") + f'            <div class="ck-opts">{o}</div>\n          </fieldset>\n')
    rs = ""
    names = labels(t["sfx"])
    for rule, art, why, page, anchor in t["r"]:
        name = names[page]
        href = f"{page}{t['sfx']}.html" + (f"#{anchor}" if anchor else "")
        rs += (f'          <li class="ck-r" data-rule="{rule}" data-service="{LOOK.get(art, art)}" hidden><img src="assets/images/art-{art}.svg" width="400" height="380" alt="" loading="lazy">'
               f'<h3><a href="{href}">{name}</a></h3><p>{why}</p><span class="ck-more" aria-hidden="true">{t["read"]}{ARROW}</span></li>\n')
    st = "".join(f'<p data-stage="{k}" hidden>{x}</p>' for k, x in t["st"])
    svc = "".join(f'<li><a href="{p}{t["sfx"]}.html">{n}</a></li>' for p, n in labels(t["sfx"]).items() if not p.startswith("guide"))
    main = f"""  <main id="main">
    <!-- Four questions, one at a time (check.js). Everything shown is written here; the script only shows and hides. -->
    <section class="ck" data-scene="open" aria-labelledby="ck-title">
      <div class="container">
        <header class="ck-head">
          <h1 id="ck-title">{t['h1']}</h1>
          <p class="lead">{t['lead']}</p>
        </header>
        <noscript><p>{t['nojs']}</p><ul>{svc}</ul></noscript>
        <form class="ck-form" data-sep="{'；' if t['sfx'] else '; '}" data-intro="{escape(t['intro'])}" data-answers="{escape(t['a_lab'])}" data-results="{escape(t['r_lab'])}">
{qs}          <div class="ck-nav"><button class="btn ck-back" type="button" hidden>{t['back']}</button><button class="btn btn-primary ck-next" type="button" data-next="{t['next']}" data-see="{t['see']}" disabled>{t['next']}</button></div>
        </form>
        <div class="ck-result" hidden>
          <h2 tabindex="-1">{t['r_h']}</h2>
          <div class="ck-stage"><strong>{t['r_stage']}</strong>{st}</div>
          <ol class="ck-list">
{rs}          </ol>
          <div class="ck-end"><a class="btn btn-primary ck-send" href="https://wa.me/60164397178" rel="noopener" target="_blank">{t['send']}</a><button class="btn ck-again" type="button">{t['again']}</button><p>{t['r_note']}</p></div>
        </div>
      </div>
    </section>
  </main>"""
    (OUT / f"check{t['sfx']}.html").write_text(head + main + foot, encoding="utf-8", newline="\n")
print("ok")
