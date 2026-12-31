"""Builds check.html and check-zh.html ("Which license do I need?") in redesign/.
Header and footer are taken from the finished service pages, kept in parts/shell.html. Results use each license page's own name."""
import re, sys
from html import escape
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from directory import labels

OUT = Path(sys.argv[1])
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
DOWN = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="m5 7.5 5 5 5-5"/></svg>'

T = {
 "en": dict(sfx="", title="Which license do I need?", sfx_title=" · Toh’s Sign",
  desc="Answer four short questions and see which licenses and approvals usually apply to your business in Kuala Lumpur or Selangor.",
  h1="Which license do I need?", lead="Four short questions. You’ll see what usually applies, what to prepare, and can send the result to us on WhatsApp.",
  step="Question {n} of 4", next="Next", back="Back", again="Start again", see="Show my result",
  need="Choose an answer to continue.", needm="Choose at least one, or “None of these”.", change="Change", yours="Your answers", keep="Back to my result", short=dict(kind="Business", has="What applies", where="Place", stage="Stage"),
  hint=dict(kind="Pick the closest one. You can change it later.", has="Choose everything that applies, or “None of these”.", where="Pick where the premises are, or will be.", stage="Pick the stage you are at now."),
  kinds=dict(signs="Signs", food="Food and drink", music="Music and events", site="Building and equipment", trade="Trade and ownership", pets="Animals"),
  also="You may also need", also_p="Depending on your premises and activity. We tell you which ones really apply.", w_h="Your local council", more="This check covers the common cases. See all licenses and approvals",
  r_h="Here’s what usually applies to you", r_note="This is a guide, not a decision by the council. We confirm your exact list in the free consultation.",
  read="See documents and process", r_stage="Where you are now", send="Send my result on WhatsApp", nojs="Choose your license from the list to see what to prepare and how the process works.",
  intro="Hi Toh’s Sign, I used the license check on your website.", a_lab="My answers:", r_lab="Likely needed:",
  q=[("kind", "What are you opening or running?", False,
      [("shop", "Shop, office or salon"), ("food", "Restaurant, café or food business"), ("night", "Bar, karaoke or live music venue"),
       ("factory", "Factory or workshop"), ("warehouse", "Warehouse or storage"), ("hotel", "Hotel or other lodging"), ("sign", "Only a signboard or billboard"), ("event", "An event")]),
     ("has", "Which of these apply?", True,
      [("board", "A signboard outside", "shop food night factory warehouse hotel"), ("screen", "An LED or digital screen", "shop food night factory warehouse hotel sign event"), ("banner", "Banners or bunting", "shop food night factory warehouse hotel sign event"),
       ("alcohol", "Selling alcohol", "shop food night hotel event"), ("music", "Live music, karaoke or performances", "shop food night hotel event"), ("bgm", "Background music", "shop food night hotel"),
       ("road", "Closing a road or using parking bays", "event"), ("reno", "Renovating or changing the layout", "shop food night factory warehouse hotel"),
       ("halal", "Halal certification", "shop food factory hotel"), ("food", "Making or packing food", "food factory"), ("boiler", "A boiler or pressure vessel", "food factory hotel"),
       ("lift", "A lift, crane or vehicle lifter", "shop factory warehouse hotel"), ("waste", "Smoke, dust, waste water or scheduled waste", "factory"), ("export", "Exporting goods made in Malaysia", "factory"),
       ("import", "Importing goods", "shop food factory warehouse"), ("foreign", "Foreign shareholders", "shop food night factory warehouse hotel"), ("pet", "Selling, boarding or sheltering animals", "shop"),
       ("none", "None of these", "")]),
     ("where", "Where is it?", False, [("kl", "Kuala Lumpur"), ("sel", "Selangor"), ("other", "Another state"), ("unsure", "Not decided yet")]),
     ("stage", "Where are you now?", False,
      [("look", "Still looking for a unit"), ("signed", "Tenancy signed, not open yet"), ("open", "Already open, no license yet"),
       ("stuck", "Rejected, or got a notice"), ("renew", "Renewing or changing a license")])],
  r=[("kind:shop kind:food kind:night", "business", "You’ll be running a business from premises, so you need a license from the local council.", "service-business", "docs"),
     ("kind:factory", "g-factory", "A factory license can involve several departments, so it helps to map them out first.", "license-factory", "docs"),
     ("kind:warehouse", "l-warehouse", "Using premises for storage needs a license from the local council, just as a shop does.", "license-warehouse", "docs"),
     ("kind:hotel", "l-hotel", "A hotel needs its own license from the council, and has to register with the tourism ministry.", "license-hotel", "docs"),
     ("kind:night has:alcohol", "l-bottle", "Selling alcohol needs its own license, on top of the business license.", "license-liquor", "docs"),
     ("kind:night has:music", "l-music", "Live music, karaoke and public entertainment need their own approval, and the location matters.", "license-entertainment", "docs"),
     ("kind:event", "entertainment", "A short event the public can attend needs a license, even when it is held only once.", "license-event", "docs"),
     ("kind:sign has:board", "l-sign", "Signboards need a license before they go up.", "service-advertisement", "docs"),
     ("kind:sign", "advertisement", "A billboard or pylon sign that stands by itself needs approval of its location and structure first.", "license-billboard", "docs"),
     ("has:screen", "l-screen", "LED and digital screens need their own advertisement license.", "license-led-screen", "docs"),
     ("has:banner", "l-banner", "Banners for a short promotion generally need a license too.", "license-banner", "docs"),
     ("has:bgm", "l-speaker", "Playing music in a business usually needs permission from the music copyright bodies.", "license-music", "docs"),
     ("has:road", "l-street", "Closing a public road or using parking bays needs its own permit.", "license-road-closure", "docs"),
     ("has:pet", "l-pet", "Selling, boarding or sheltering animals usually needs a license from the Department of Veterinary Services.", "license-dvs", "docs"),
     ("has:reno", "l-roller", "Some layout changes need approved plans before the business license can be issued.", "license-renovation", "docs"),
     ("has:boiler", "g-pressure", "Steam boilers and pressure vessels need a Certificate of Fitness from DOSH.", "guide-dosh-cf-pressure-plant", "docs"),
     ("has:lift", "g-lifting", "Lifts, cranes and vehicle lifters need a Certificate of Fitness from DOSH.", "guide-dosh-cf-lifting", "docs"),
     ("has:waste", "g-environment", "Activities with emissions, effluent or scheduled waste involve the Department of Environment.", "guide-doe-environmental", "docs"),
     ("kind:factory", "g-machinery", "It depends on the size of your operation. The page explains who needs the license and who gets an exemption letter.", "guide-mida-manufacturing-licence", "docs"),
     ("has:export", "g-origin", "It lets your buyer claim a lower import duty under a free trade agreement.", "guide-certificate-of-origin", "docs"),
     ("has:halal", "l-food", "You need the certificate to use the Malaysian halal logo. We help you prepare, and your company applies.", "license-halal", "docs"),
     ("kind:food has:food", "l-fosim", "Places that make, prepare or sell food usually register with the Ministry of Health.", "license-fosim", "docs"),
     ("has:food", "l-mesti", "Food makers need a food safety programme. MeSTI is the entry-level certificate for it.", "license-mesti", "docs"),
     ("has:import", "l-truck", "Some goods need a permit before they arrive. It depends on the product and its HS code.", "license-import-export", "docs"),
     ("has:foreign", "l-trade", "Foreign-owned businesses should get KPDN’s approval before they start, and again before they expand or move.", "license-wrt", "docs")],
  st=[("look", "Send us the address before you sign. Not every unit can be licensed for every business."),
      ("signed", "Don’t renovate first. Some layout changes need approval before a license can be issued."),
      ("open", "Talk to us soon. The council can take action against a business that operates without a license."),
      ("stuck", "Send us what you submitted and any letters from the council. We can take over an application."),
      ("renew", "Tell us if your activity, owner or premises details have changed, so the license is amended correctly.")]),
 "zh": dict(sfx="-zh", title="我需要哪种执照？", sfx_title=" · Toh’s Sign",
  desc="回答四个简短问题，了解您在吉隆坡或雪兰莪的生意通常需要哪些执照与审批。",
  h1="我需要<wbr>哪种执照？", lead="只需四个简短问题，即可了解通常需要办理的项目、要准备的文件，并可把结果用 WhatsApp 发给我们。",
  step="第 {n} 题，共 4 题", next="下一题", back="上一题", again="重新开始", see="查看结果",
  need="请先选择一个答案。", needm="请至少选择一项，或选“以上皆无”。", change="更改", yours="您的回答", keep="返回结果", short=dict(kind="业务", has="适用情况", where="地点", stage="阶段"),
  hint=dict(kind="选择最接近的一项，之后可以更改。", has="选择所有适用的项目，或选“以上皆无”。", where="选择场所现在或将来的所在地。", stage="选择您目前所处的阶段。"),
  kinds=dict(signs="招牌与广告", food="食品与饮料", music="音乐与活动", site="装修与设备", trade="贸易与股权", pets="动物"),
  also="您可能还需要", also_p="视场所和业务而定。我们会告诉您哪些真正适用。", w_h="所属市政局", more="此测试涵盖常见情况。查看所有执照与审批",
  r_h="您通常需要办理<wbr>以下项目", r_note="此结果仅供参考，并非市政局的决定。我们会在免费咨询时确认您的确切清单。",
  read="查看所需文件与流程", r_stage="您目前的情况", send="用 WhatsApp 发送结果", nojs="从列表中选择您的执照，查看所需文件与流程。",
  intro="您好 Toh’s Sign，我在网站上做了执照测试。", a_lab="我的回答：", r_lab="可能需要：",
  q=[("kind", "您要开设或经营什么？", False,
      [("shop", "商店、办公室或美发美容店"), ("food", "餐厅、咖啡馆或食品生意"), ("night", "酒吧、卡拉OK或现场音乐场所"),
       ("factory", "工厂或维修厂"), ("warehouse", "仓库或存放场所"), ("hotel", "酒店或其他住宿"), ("sign", "只需要招牌或广告牌"), ("event", "举办活动")]),
     ("has", "以下哪些适用于您？", True,
      [("board", "店外有招牌", "shop food night factory warehouse hotel"), ("screen", "LED 或数码屏幕", "shop food night factory warehouse hotel sign event"), ("banner", "横幅或布条", "shop food night factory warehouse hotel sign event"),
       ("alcohol", "售卖酒类", "shop food night hotel event"), ("music", "现场音乐、卡拉OK 或表演", "shop food night hotel event"), ("bgm", "播放背景音乐", "shop food night hotel"),
       ("road", "封路或占用停车位", "event"), ("reno", "装修或更改间隔", "shop food night factory warehouse hotel"),
       ("halal", "Halal 清真认证", "shop food factory hotel"), ("food", "制造或包装食品", "food factory"), ("boiler", "锅炉或压力容器", "food factory hotel"),
       ("lift", "电梯、起重机或汽车升降机", "shop factory warehouse hotel"), ("waste", "烟、粉尘、废水或受管制废物", "factory"), ("export", "出口马来西亚制造的产品", "factory"),
       ("import", "进口货物", "shop food factory warehouse"), ("foreign", "有外资股东", "shop food night factory warehouse hotel"), ("pet", "售卖、寄养或收容动物", "shop"),
       ("none", "以上皆无", "")]),
     ("where", "地点在哪里？", False, [("kl", "吉隆坡"), ("sel", "雪兰莪"), ("other", "其他州属"), ("unsure", "还没决定")]),
     ("stage", "您目前在哪个阶段？", False,
      [("look", "还在找单位"), ("signed", "已签租约，还没开业"), ("open", "已经营业，但没有执照"),
       ("stuck", "申请被拒或收到通知"), ("renew", "更新或更改执照")])],
  r=[("kind:shop kind:food kind:night", "business", "您会在一个场所经营生意，所以需要地方政府的执照。", "service-business", "docs"),
     ("kind:factory", "g-factory", "工厂执照可能涉及多个部门，先厘清需要哪些会更顺利。", "license-factory", "docs"),
     ("kind:warehouse", "l-warehouse", "用作存放货物的场所，和店铺一样需要地方政府的执照。", "license-warehouse", "docs"),
     ("kind:hotel", "l-hotel", "酒店需要市政局发出的专门执照，并须向旅游部登记。", "license-hotel", "docs"),
     ("kind:night has:alcohol", "l-bottle", "售卖酒类需要自己的执照，单凭营业执照并不足够。", "license-liquor", "docs"),
     ("kind:night has:music", "l-music", "现场音乐、卡拉OK及公共娱乐需要相应的批准，而且地点很重要。", "license-entertainment", "docs"),
     ("kind:event", "entertainment", "公众可参加的短期活动，即使只办一次，也需要执照。", "license-event", "docs"),
     ("kind:sign has:board", "l-sign", "招牌必须先取得执照才能安装。", "service-advertisement", "docs"),
     ("kind:sign", "advertisement", "独立竖立的广告牌或立柱招牌，须先取得位置和结构批准。", "license-billboard", "docs"),
     ("has:screen", "l-screen", "LED 和数码屏幕需要各自的广告执照。", "license-led-screen", "docs"),
     ("has:banner", "l-banner", "短期促销的横幅一般也需要执照。", "license-banner", "docs"),
     ("has:bgm", "l-speaker", "在营业场所播放音乐，通常须取得音乐版权机构的许可。", "license-music", "docs"),
     ("has:road", "l-street", "封闭公共道路或占用停车位需要另外的准证。", "license-road-closure", "docs"),
     ("has:pet", "l-pet", "售卖、寄养或收容动物，通常需要兽医服务局（DVS）的执照。", "license-dvs", "docs"),
     ("has:reno", "l-roller", "部分间隔更改必须先有获批的图纸，才能发出营业执照。", "license-renovation", "docs"),
     ("has:boiler", "g-pressure", "蒸汽锅炉和压力容器需要 DOSH 的合格证书（CF）。", "guide-dosh-cf-pressure-plant", "docs"),
     ("has:lift", "g-lifting", "电梯、起重机和汽车升降机需要 DOSH 的合格证书（CF）。", "guide-dosh-cf-lifting", "docs"),
     ("has:waste", "g-environment", "涉及废气、废水或受管制废物的活动，需要与环境局办理手续。", "guide-doe-environmental", "docs"),
     ("kind:factory", "g-machinery", "视您的营运规模而定，页面会说明谁需要执照，谁可申请豁免信。", "guide-mida-manufacturing-licence", "docs"),
     ("has:export", "g-origin", "让您的买家可以在自由贸易协定下享有较低的进口税。", "guide-certificate-of-origin", "docs"),
     ("has:halal", "l-food", "使用马来西亚清真标志必须取得证书。我们协助您准备，由贵公司提出申请。", "license-halal", "docs"),
     ("kind:food has:food", "l-fosim", "制造、准备或售卖食品的场所，通常须向卫生部登记。", "license-fosim", "docs"),
     ("has:food", "l-mesti", "食品制造商必须有食品安全计划，MeSTI 是入门级的认证。", "license-mesti", "docs"),
     ("has:import", "l-truck", "部分货物须在抵达前取得准证，视产品及 HS 编码而定。", "license-import-export", "docs"),
     ("has:foreign", "l-trade", "外资企业应在开始营业之前取得 KPDN 的批准，扩充或搬迁之前也应再次申请。", "license-wrt", "docs")],
  st=[("look", "签约前请先把地址发给我们。并非每个单位都能申请每种生意的执照。"),
      ("signed", "请先不要装修。部分间隔更改必须获批后，才能发出执照。"),
      ("open", "请尽快联系我们。无执照营业，市政局可以采取行动。"),
      ("stuck", "请把您提交过的资料和市政局的信件发给我们，我们可以接手处理。"),
      ("renew", "如果营业性质、业主或场所资料有变，请告诉我们，以便正确更改执照。")]),
}

# Pages worth a look for the same answers, as short links under the results. One already in the results is left out (check.js).
ALSO = [("has:import", "license-fosim"), ("kind:shop kind:food kind:night kind:factory kind:warehouse kind:hotel", "license-fire-safety"), ("kind:sign has:screen", "license-structural-drawings"), ("has:reno", "service-engineering"), ("has:reno", "license-road-closure"),
        ("has:food", "license-haccp"), ("has:food", "license-gmp"), ("has:import", "license-dvs-meat"), ("has:import", "license-maqis"), ("has:import", "license-cosmetic"),
        ("kind:factory", "guide-dosh-workplace"), ("kind:factory", "license-land-conversion")]
WHERE = {"en": [("kl", "In Kuala Lumpur, one council covers the whole city."), ("sel", "In Selangor, the council depends on the address, and requirements differ between them. Send us the address and we’ll tell you which one applies."),
                ("other", "Each council has its own requirements, so your list may differ. Send us the location and we’ll confirm what we can do there."), ("unsure", "Requirements differ from council to council. Tell us the areas you are considering.")],
         "zh": [("kl", "吉隆坡全市由同一个市政局管辖。"), ("sel", "雪兰莪的市政局视地址而定，各自的要求不同。把地址发给我们，我们会告诉您属于哪一个。"),
                ("other", "每个市政局都有自己的要求，您的清单可能不同。请把地点发给我们，我们会确认能否协助。"), ("unsure", "各市政局的要求不同，请告诉我们您考虑的地区。")]}

# The second question lists its answers under short headings, in this order. "None of these" stands by itself at the end.
KINDS = [("signs", "board screen banner"), ("food", "alcohol halal food"), ("music", "music bgm road"), ("site", "reno lift boiler waste"), ("trade", "import export foreign"), ("pets", "pet")]


def grouped(boxes, words):
    """The answers of question two, given as {value: html}, set under their headings. Each group is announced by name; one with nothing to offer is hidden (check.js)."""
    used = [v for _, vs in KINDS for v in vs.split()]
    assert sorted(used + ["none"]) == sorted(boxes), "every answer of question two belongs to exactly one group"
    rows = "".join(f'<div class="ck-group" role="group" aria-labelledby="ck-{k}"><p class="ck-kind" id="ck-{k}">{words[k]}</p><div class="ck-set">{"".join(boxes[v] for v in vs.split())}</div></div>' for k, vs in KINDS)
    return f'<div class="ck-opts is-grouped">{rows}<div class="ck-group"><div class="ck-set">{boxes["none"]}</div></div></div>'


for lang, t in T.items():
    shell = (Path(__file__).parent / "parts" / f"shell{t['sfx']}.html").read_text(encoding="utf-8")
    head, rest = re.split(r'  <main id="main"[^>]*>', shell, maxsplit=1)
    foot = rest.split("  </main>", 1)[1]
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title']}{t['sfx_title']}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + t["desc"], head)
    head = head.replace("service-business", "check").replace('<body class="page-service">', '<body class="page-check">')
    head = re.sub(r' aria-current="page"(?=>[^<]*</a></li>)', "", head)
    head = re.sub(r'  <link rel="stylesheet" href="guide\.css[^\n]*\n', "", head)
    head = head.replace('name="theme-color" content="#ffffff"', 'name="theme-color" content="#000b2f"') # this page is night navy from the top
    head = head.replace("</head>", '  <link rel="stylesheet" href="check.css?v=5">\n</head>')
    foot = re.sub(r'(<li><a href="service-business[^"]*") aria-current="page"', r"\1", foot)
    foot = re.sub(r'  <script src="(?:guide|service|cert)\.js[^\n]*\n', "", foot).replace("</body>", '  <script src="check.js?v=3" defer></script>\n</body>')
    qs = ""
    for n, (name, legend, multi, opts) in enumerate(t["q"], 1):
        kind = "checkbox" if multi else "radio"
        boxes = {v: f'<label class="ck-opt"{f' data-for="{only[0]}"' if only and only[0] else ""}><input type="{kind}" name="{name}" value="{v}"><span>{lab}</span></label>' for v, lab, *only in opts}
        o = grouped(boxes, t["kinds"]) if multi else f'<div class="ck-opts">{"".join(boxes.values())}</div>'
        qs += (f'          <fieldset class="ck-q" data-q="{name}"{"" if multi else ' role="radiogroup"'} aria-describedby="ck-hint-{name} ck-need" data-short="{t["short"][name]}" data-need="{t["needm"] if multi else t["need"]}"{"" if n == 1 else " hidden"}>\n            <legend tabindex="-1"><span class="ck-step">{t["step"].format(n=n)}</span>{legend}</legend>\n'
               f'            <p class="ck-hint" id="ck-hint-{name}">{t["hint"][name]}</p>\n            {o}\n          </fieldset>\n')
    rs = ""
    names = labels(t["sfx"])
    for rule, art, why, page, anchor in t["r"]:
        name = names[page]
        href = f"{page}{t['sfx']}.html" + (f"#{anchor}" if anchor else "")
        rs += (f'          <li class="ck-r" data-rule="{rule}" hidden><img src="assets/images/art-{art}.svg" width="400" height="380" alt="" loading="lazy">'
               f'<h3><a href="{href}">{name}</a></h3><p>{why}</p><span class="ck-more" aria-hidden="true">{t["read"]}{ARROW}</span></li>\n')
    st = "".join(f'<p data-stage="{k}" hidden>{x}</p>' for k, x in t["st"])
    wh = "".join(f'<p data-where="{k}" hidden>{x}</p>' for k, x in WHERE[lang])
    also = "".join(f'<li data-rule="{rule}" hidden><a href="{pg}{t["sfx"]}.html">{names[pg]}</a></li>' for rule, pg in ALSO)
    svc = "".join(f'<li><a href="{p}{t["sfx"]}.html">{n}</a></li>' for p, n in labels(t["sfx"]).items() if not p.startswith("guide"))
    main = f"""  <main id="main">
    <!-- Four questions, one at a time (check.js). Everything shown is written here; the script only shows and hides. -->
    <section class="ck" data-scene="open" aria-labelledby="ck-title">
      <div class="container">
        <header class="ck-head">
          <h1 id="ck-title">{t['h1']}</h1>
          <p class="lead">{t['lead']}</p>
          <noscript><p class="lead">{t['nojs']}</p></noscript>
        </header>
        <noscript><ul>{svc}</ul></noscript>
        <form class="ck-form" data-sep="{'；' if t['sfx'] else '; '}" data-intro="{escape(t['intro'])}" data-answers="{escape(t['a_lab'])}" data-results="{escape(t['r_lab'])}">
{qs}          <div class="ck-nav"><p class="ck-need" id="ck-need" role="alert"></p><button class="btn ck-back" type="button" data-back="{t['back']}" data-keep="{t['keep']}" hidden>{t['back']}</button><button class="btn btn-primary ck-next" type="button" data-next="{t['next']}" data-see="{t['see']}">{t['next']}</button></div>
        </form>
        <div class="ck-result" hidden>
          <h2 tabindex="-1">{t['r_h']}</h2>
          <section class="ck-yours" aria-label="{t['yours']}"><button class="ck-fold" type="button" aria-expanded="false" aria-controls="ck-yours">{t['yours']}<span>{t['change']}</span>{DOWN}</button><dl id="ck-yours" data-change="{t['change']}"></dl></section>
          <div class="ck-act"><div class="ck-note"><strong>{t['r_stage']}</strong>{st}</div><div class="ck-note"><strong>{t['w_h']}</strong>{wh}</div><a class="btn btn-primary btn-lg ck-send" href="https://wa.me/60164397178" rel="noopener" target="_blank">{t['send']}</a></div>
          <ol class="ck-list">
{rs}          </ol>
          <div class="ck-also" hidden><h3>{t['also']}</h3><p>{t['also_p']}</p><ul>{also}</ul></div>
          <div class="ck-end"><a class="btn btn-primary btn-lg ck-send" href="https://wa.me/60164397178" rel="noopener" target="_blank">{t['send']}</a><button class="btn btn-lg ck-again" type="button">{t['again']}</button><p>{t['r_note']}</p><p><a href="{'zh.html' if t['sfx'] else './'}#services">{t['more']}</a></p></div>
        </div>
      </div>
    </section>
  </main>"""
    (OUT / f"check{t['sfx']}.html").write_text(head + main + foot, encoding="utf-8", newline="\n")
print("ok")
