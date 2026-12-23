"""Builds the ten service subpages (five services, English and Chinese) in redesign/."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from urllib.parse import quote

OUT = Path(sys.argv[1])
WA = "https://wa.me/60164397178?text="
ARROW = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10h11M11 5.5 15.5 10 11 14.5"/></svg>'
BACK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M16 10H5M9 5.5 4.5 10 9 14.5"/></svg>'
TICK = '<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4.5 10.5 8.5 14.5 15.5 6"/></svg>'
CUR = ' aria-current="page"'
PLUS = '<svg class="ico svc-plus" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M10 4v12M4 10h12"/></svg>'

SLUGS = ["business", "entertainment", "advertisement", "engineering", "compliance"]

# ---------------------------------------------------------------- English
EN = [
  dict(
    nav="Business and factory license",
    h1="Business & Factory License, Handled For You",
    sub="We apply, follow up and renew business premise licenses and factory licenses with the local council on your behalf, for shop units, offices, retail stores and industrial factories.",
    btn="WhatsApp us your premise address",
    wa="Hi Toh’s Sign, I’d like help with a business or factory license. My premise address is: ",
    handle_title="Licenses we handle",
    handle=[("Business premise license", "shop units, offices, stores"),
            ("Factory license", "manufacturing, processing, workshop, warehouse"),
            "License renewal",
            ("License amendment", "change of business activity, owner or premise details")],
    situations=["You’re opening a new shop or office and don’t know which license applies",
                "You’ve found a unit but aren’t sure your business can operate there",
                "You’re moving into a factory and the previous tenant’s license can’t be used",
                "Your application was rejected or is stuck with the council",
                "A council officer came for an inspection or issued a compound",
                "You simply have no time to deal with the council"],
    you="Send us the premise address, your business activity and basic documents.",
    we="We check the premise, prepare the application, submit it to the council, follow up with officers, coordinate inspections and other required approvals, and remind you when it’s time to renew.",
    before=["Check the address before signing the tenancy. Not every unit can be licensed for every business.",
            "Don’t renovate first. Some layout changes need approval before a license can be issued.",
            "A license usually doesn’t transfer to you from the previous tenant."],
    faq=[("I already registered with SSM. Do I still need a business license?", "Yes. SSM registers your business. The council license allows you to operate at that premise."),
         ("Can every shop lot or factory be licensed?", "No. It depends on the land use and building approval of the unit. That’s why we always check the address first."),
         ("How long does it take?", "It depends on the council, your business type, and whether an inspection or other agency approvals are needed. We’ll give you a clearer picture after checking your case."),
         ("What if I operate without a license?", "The council can issue a compound, and in some cases may take further action on the premise."),
         ("My factory has machinery or produces waste. What else do I need?", "Some factory activities involve other agencies besides the council. We’ll assess your operation and tell you what applies."),
         ("Can you take over an application I started myself?", "Yes. Send us what you’ve submitted and any letters from the council.")],
    cta="Not sure if your premise can be licensed? Send us the address first, and we’ll check before you commit.",
  ),
  dict(
    nav="Entertainment and liquor license",
    h1="Entertainment & Liquor License, Handled For You",
    sub="For bars, restaurants, karaoke, live music venues and events, we prepare and submit your liquor, entertainment and music applications, and follow up until approval.",
    btn="WhatsApp us your outlet address",
    wa="Hi Toh’s Sign, I’d like help with an entertainment or liquor license. My outlet address is: ",
    handle_title="Licenses we handle",
    handle=[("Liquor license", "for selling alcohol on-premise or off-premise"),
            ("Entertainment license", "public entertainment at the premise"),
            ("Music license", "for playing or performing music in your outlet"),
            ("Event proposals", "for public events and performances"),
            "Renewals and amendments"],
    situations=["You’re opening a bar, pub, lounge or restaurant that serves alcohol",
                "You want live band, DJ or karaoke at your outlet",
                "You’re playing music in your café, gym or shop",
                "You’re organising a concert, party or public event",
                "Your outlet was inspected and you don’t have the right license"],
    you="Tell us your concept, opening hours and premise address.",
    we="We check whether the premise suits the activity, identify which licenses apply, prepare the applications and supporting documents, submit them, follow up with the authorities, and handle renewals.",
    before=["Entertainment and liquor outlets are more sensitive to location than normal shops, so check the address before signing.",
            "Business license, signboard, liquor and entertainment are separate applications. One doesn’t cover the others.",
            "Your concept (bar vs restaurant, live music vs background music) affects which licenses you need."],
    faq=[("I have a business license. Can I sell alcohol?", "Not with that alone. Selling alcohol needs its own liquor license."),
         ("Do I need a license just to play background music?", "Playing music in a commercial premise may require a music license, depending on how it’s used."),
         ("Can any shop lot become a bar?", "No. Location, surroundings and the council’s policies all matter, so check with us first."),
         ("How long does it take?", "It depends on the type of license and the authority, and some applications involve inspections or other checks. We’ll advise after reviewing your case."),
         ("Can you handle a one-off event?", "Yes. Contact us early with the date, venue and event details.")],
    cta="Planning an outlet or event? Tell us your concept, and we’ll tell you which licenses you need.",
  ),
  dict(
    nav="Advertisement and outdoor license",
    h1="Signboard & Outdoor Advertising License, Handled For You",
    sub="From shopfront signboards to LED screens, billboards, banners and road closures, we apply for the license with the council so your sign and event can go up without trouble.",
    btn="WhatsApp us your sign design",
    wa="Hi Toh’s Sign, I’d like help with a signboard or outdoor advertising license. I’ll send my sign design here.",
    handle_title="Licenses we handle",
    handle=[("Permanent signs", "signboard, wall sign, sky sign, billboard, LED screen, pylon sign, road sign, hoarding sign"),
            ("Temporary advertising", "banner, bunting, giant banner"),
            ("Outdoor use and events", "table, car parking, canopy, road closure, outdoor and mall event license"),
            "Renewal of advertisement licenses"],
    situations=["You’re opening a new shop and need a signboard license",
                "You want to change, add or enlarge your signboard",
                "You’re installing an LED screen or a pylon sign",
                "You’ve received a compound or a notice to remove your sign",
                "You’re running a promotion and need banners or bunting",
                "You’re organising a roadshow, mall event or road closure"],
    you="Send us the sign design, a photo of the premise and the location.",
    we="We check the design against council requirements, advise on changes, arrange drawings where needed, submit and follow up, and handle renewals.",
    before=["Get approval before you install. Removing or redoing a sign costs more.",
            "The wording, language, size and position of a sign all matter to the council.",
            "Large signs and LED screens may need structural drawings."],
    faq=[("Does a small shop signboard need a license?", "In most councils, yes, including standard shopfront signs."),
         ("Why do councils reject signboard designs?", "Common reasons are the size, the wording or language, the position, or missing landlord or building management consent."),
         ("Is an LED screen license different from a normal signboard license?", "Usually, yes. Digital signs tend to have stricter requirements."),
         ("Do banners for a short promotion need a license?", "Generally, yes. Temporary advertising is also regulated by the council."),
         ("Can you help with event and road closure applications?", "Yes. Share the date, location and event details with us early."),
         ("Is the license one-time?", "No. Advertisement licenses need to be renewed, and we can manage this for you.")],
    cta="Send us your sign design before you print or install, and we’ll check it first.",
  ),
  dict(
    nav="Engineering and architectural drawings",
    h1="Submission Drawings & Plans, Prepared and Submitted For You",
    sub="From renovations and mezzanine floors to structural drawings for signboards and LED screens, we prepare the plans and handle the council submission so your premise and signage stay compliant.",
    btn="WhatsApp us your renovation plan",
    wa="Hi Toh’s Sign, I’d like help with submission drawings. Here is my renovation plan: ",
    handle_title="What we handle",
    handle=[("Building works", "renovation, extension, mezzanine floor, partition, awning, ramp plan, exhaust fan plan"),
            ("For any unit type", "house, shop unit, factory unit"),
            ("Signage structure", "structural drawings for signboards, billboards and LED screens"),
            ("Land", "land title conversion")],
    situations=["You want to renovate, extend or add a mezzanine floor",
                "Your license application needs layout or submission plans",
                "The council has asked for drawings for your signboard or LED screen",
                "Previous owners made unapproved changes, and now your license is stuck",
                "You want to change the land use of your property"],
    you="Share your idea, the current layout and premise details.",
    we="We prepare the required drawings (endorsed by qualified professionals where the council requires it), submit them, follow up on comments and amendments, and connect the approval to your license application.",
    before=["Get approval before building. Unapproved works can block your license later.",
            "Mezzanines and extensions often cause licensing problems, so check before you add one.",
            "Plans and licenses work together. Changing the layout can affect an existing license."],
    faq=[("Do I need approval for a small renovation?", "It depends on the works. Some minor changes may not need it, but structural or layout changes usually do."),
         ("My unit already has an extension. Will it affect my license?", "It can, if the extension wasn’t approved. Let us check."),
         ("Why does a signboard need structural drawings?", "Larger or elevated signs, and LED screens, may need drawings to show the structure is safe."),
         ("What is land title conversion?", "It’s an application to change the approved use of land, for example agricultural to commercial or industrial. The process depends on the state."),
         ("Can you handle both the drawings and the license?", "Yes, which avoids back-and-forth between different parties.")],
    cta="Planning works on your premise? Talk to us before you start building.",
  ),
  dict(
    nav="Regulatory and industry compliance",
    h1="Regulatory Approvals & Certifications, Handled For You",
    sub="Company registration, ministry approvals, import and export permits, trademarks and industry certifications. We deal with the agencies so you can focus on your business.",
    btn="WhatsApp us your business type",
    wa="Hi Toh’s Sign, I’d like help with regulatory approvals. My business type is: ",
    handle_title="What we handle",
    handle=[("Company & trade", "SSM registration (Sdn Bhd, sole proprietorship, partnership), trademark registration, KPDN retail and wholesale (WRT) licenses"),
            ("Ministries & investment", "MITI, MIDA, MOF, MOTAC"),
            ("Health & food", "MOH (KKM), NPRA, FoSIM, food handling certificate"),
            ("Certifications", "HALAL, HACCP, GMP, MESTI"),
            ("Import, export & customs", "import and export permits, MAQIS, LMW, RMK, HS code, duty-free"),
            ("Environment & safety", "DOE, DOSH (JKKP), fire extinguisher, pest control"),
            ("Industry boards", "DVS (meat, dairy, pet industry), MPOB, MTIB, LGM (rubber), MDA, SIRIM, ST"),
            ("Utilities & construction", "TNB, Air Selangor, CIDB"),
            ("Others", "KDN printing license, Dewan Bahasa dan Pustaka")],
    situations=["You’re starting a company and need registration plus industry licenses",
                "You import or export products and need permits or HS code classification",
                "You manufacture food, cosmetics, medical devices or electrical products",
                "Your buyer or supermarket requires HALAL, HACCP or GMP certification",
                "You’re applying for government tenders or investment incentives",
                "You run a pet shop, meat or dairy business that needs DVS approval"],
    you="Tell us your product, activity and goal.",
    we="We identify which agencies apply, prepare and submit the applications, follow up, and keep track of renewals.",
    before=["One product can involve several agencies. Find out all of them before you launch or import.",
            "Some certifications depend on your premise and process, not only on paperwork.",
            "Start early if a buyer or tender has a deadline."],
    faq=[("Which approvals does my product need?", "It depends on the product, how it’s made and where it’s sold. Tell us your product and we’ll map it out."),
         ("Can I import first and apply later?", "That’s risky. Some goods need a permit before they arrive, otherwise they can be held at customs."),
         ("Do you handle certifications like HALAL and HACCP?", "Yes, we assist with the application and documentation."),
         ("Can you register my company and handle the licenses together?", "Yes, from SSM registration through to your premise and industry licenses."),
         ("Do I need to deal with the agencies myself?", "We handle the submission and follow-up. You may only need to attend where the agency requires you in person, such as some inspections.")],
    cta="Not sure which agency you need? Tell us your product or business, and we’ll point you in the right direction.",
  ),
]

# ---------------------------------------------------------------- Chinese
ZH = [
  dict(
    nav="营业执照与工厂许可证",
    h1="营业执照与工厂执照，交给我们办理",
    sub="我们代您向地方市政局申请、跟进及更新营业场所执照和工厂执照，适用于店铺单位、办公室、零售商店及工业工厂。",
    btn="WhatsApp 发送您的店址",
    wa="您好 Toh’s Sign，我想办理营业执照或工厂执照。我的场所地址是：",
    handle_title="我们办理的执照",
    handle=[("营业场所执照", "店铺单位、办公室、商店"),
            ("工厂执照", "制造、加工、作坊、仓库"),
            "执照更新",
            ("执照修改", "更改业务性质、业主或场所资料")],
    situations=["您准备开新店或办公室，但不知道该申请哪种执照",
                "您找到了单位，但不确定您的生意能否在那里经营",
                "您要搬进工厂，但前租户的执照无法沿用",
                "您的申请被拒，或卡在市政局",
                "市政局官员前来检查，或开出了罚单（compound）",
                "您根本没时间应付市政局"],
    you="把场所地址、业务性质和基本文件发给我们。",
    we="我们检查场所、准备申请、向市政局提交、跟进官员、协调检查及其他所需审批，并在执照到期前提醒您更新。",
    before=["签租约之前先查地址。并非每个单位都能为每种生意申请执照。",
            "不要先装修。有些格局改动必须先获批准，才能发出执照。",
            "前租户的执照通常不能转给您。"],
    faq=[("我已经在 SSM 注册了，还需要营业执照吗？", "需要。SSM 注册的是您的生意；市政局执照才允许您在该场所营业。"),
         ("每间店屋或工厂都能申请执照吗？", "不能。这取决于单位的土地用途和建筑批准，所以我们总是先查地址。"),
         ("需要多长时间？", "视市政局、您的业务类型，以及是否需要检查或其他部门的批准而定。查看您的个案后，我们会给您更清楚的估计。"),
         ("没有执照就营业会怎样？", "市政局可以开罚单，在某些情况下还可能对场所采取进一步行动。"),
         ("我的工厂有机械或会产生废料，还需要什么？", "有些工厂活动除了市政局，还涉及其他部门。我们会评估您的运作，告诉您需要哪些。"),
         ("我自己已经开始申请了，你们可以接手吗？", "可以。把您已提交的资料和市政局的来信发给我们。")],
    cta="不确定您的场所能否申请执照？先把地址发给我们，我们会在您做决定之前帮您查清楚。",
  ),
  dict(
    nav="娱乐及酒类经营许可证",
    h1="娱乐及酒类执照，交给我们办理",
    sub="适用于酒吧、餐厅、卡拉OK、现场音乐场所及活动。我们准备并提交您的酒类、娱乐及音乐执照申请，并跟进直到获批。",
    btn="WhatsApp 发送您的店址",
    wa="您好 Toh’s Sign，我想办理娱乐或酒类执照。我的店址是：",
    handle_title="我们办理的执照",
    handle=[("酒类执照", "店内或外带销售酒类"),
            ("娱乐执照", "在场所内举办公众娱乐"),
            ("音乐执照", "在店内播放或演奏音乐"),
            ("活动申请", "公众活动及表演"),
            "更新与修改"],
    situations=["您准备开设供应酒类的酒吧、酒馆、酒廊或餐厅",
                "您想在店里安排现场乐队、DJ 或卡拉OK",
                "您在咖啡馆、健身房或商店里播放音乐",
                "您在筹办演唱会、派对或公众活动",
                "您的店被检查，却没有合适的执照"],
    you="告诉我们您的经营概念、营业时间和店址。",
    we="我们检查场所是否适合该活动、确定需要哪些执照、准备申请及证明文件、提交、跟进有关当局，并处理更新。",
    before=["娱乐和酒类店铺比一般商店更受地点限制，所以签约之前先查地址。",
            "营业执照、招牌、酒类和娱乐是各自独立的申请，一项并不涵盖其他。",
            "您的经营概念（酒吧还是餐厅、现场音乐还是背景音乐）会影响您需要哪些执照。"],
    faq=[("我有营业执照，可以卖酒吗？", "单凭营业执照不行。卖酒需要另外申请酒类执照。"),
         ("只播放背景音乐也需要执照吗？", "在商业场所播放音乐，视使用方式而定，可能需要音乐执照。"),
         ("任何店屋都能开酒吧吗？", "不能。地点、周边环境和市政局的政策都有影响，所以请先咨询我们。"),
         ("需要多长时间？", "视执照类型和发证当局而定，有些申请还涉及检查或其他审查。查看您的个案后，我们会给您建议。"),
         ("一次性的活动也能办吗？", "可以。请尽早把日期、场地和活动详情告诉我们。")],
    cta="正在筹划新店或活动？告诉我们您的经营概念，我们会告诉您需要哪些执照。",
  ),
  dict(
    nav="广告与户外广告许可证",
    h1="招牌与户外广告执照，交给我们办理",
    sub="从店面招牌到 LED 屏幕、广告牌、横幅和封路，我们向市政局申请执照，让您的招牌和活动顺利进行。",
    btn="WhatsApp 发送您的招牌设计",
    wa="您好 Toh’s Sign，我想申请招牌或户外广告执照，我会在这里发送招牌设计。",
    handle_title="我们办理的执照",
    handle=[("永久招牌", "招牌、墙面招牌、高空招牌、广告牌、LED 屏幕、立柱招牌、路牌、围板广告"),
            ("临时广告", "横幅、小旗、巨型横幅"),
            ("户外使用与活动", "摆桌、停车位、帐篷、封路、户外及商场活动执照"),
            "广告执照更新"],
    situations=["您准备开新店，需要招牌执照",
                "您想更换、增加或放大招牌",
                "您要安装 LED 屏幕或立柱招牌",
                "您收到罚单，或被通知拆除招牌",
                "您在做促销，需要横幅或小旗",
                "您在筹办路演、商场活动或封路"],
    you="把招牌设计、场所照片和位置发给我们。",
    we="我们按市政局的要求检查设计、建议修改、按需安排图纸、提交并跟进，以及处理更新。",
    before=["先获批准再安装。拆除或重做招牌的成本更高。",
            "招牌的文字、语言、尺寸和位置，市政局都会审查。",
            "大型招牌和 LED 屏幕可能需要结构图。"],
    faq=[("小店招牌也需要执照吗？", "在大多数市政局，需要，包括一般的店面招牌。"),
         ("市政局为什么会拒绝招牌设计？", "常见原因有尺寸、文字或语言、位置，或缺少房东或大厦管理层的同意。"),
         ("LED 屏幕执照和一般招牌执照不同吗？", "通常不同。数码招牌的要求往往更严格。"),
         ("短期促销的横幅需要执照吗？", "一般需要。临时广告同样受市政局管制。"),
         ("你们能处理活动和封路申请吗？", "可以。请尽早把日期、地点和活动详情告诉我们。"),
         ("执照是一次性的吗？", "不是。广告执照需要更新，我们可以替您管理。")],
    cta="在印制或安装之前，先把招牌设计发给我们，我们帮您先检查。",
  ),
  dict(
    nav="工程与建筑制图服务",
    h1="申请图纸与图则，由我们准备并提交",
    sub="从装修、夹层到招牌和 LED 屏幕的结构图，我们准备图则并处理市政局的提交，让您的场所和招牌保持合规。",
    btn="WhatsApp 发送您的装修计划",
    wa="您好 Toh’s Sign，我需要申请图纸。以下是我的装修计划：",
    handle_title="我们办理的项目",
    handle=[("建筑工程", "装修、扩建、夹层、隔间、遮阳篷、斜坡图、排风扇图"),
            ("适用于各类单位", "住宅、店铺单位、工厂单位"),
            ("招牌结构", "招牌、广告牌和 LED 屏幕的结构图"),
            ("土地", "地契转换")],
    situations=["您想装修、扩建或加建夹层",
                "您的执照申请需要格局图或申请图则",
                "市政局要求您提交招牌或 LED 屏幕的图纸",
                "前业主做了未经批准的改动，导致您的执照卡住",
                "您想更改房产的土地用途"],
    you="告诉我们您的想法、目前的格局和场所资料。",
    we="我们准备所需图纸（市政局要求时由合格专业人士签署认可）、提交、跟进意见和修改，并把批准衔接到您的执照申请。",
    before=["先获批准再动工。未经批准的工程日后可能卡住您的执照。",
            "夹层和扩建常常引起执照问题，加建之前先检查。",
            "图则和执照相互关联。更改格局可能影响现有执照。"],
    faq=[("小装修也需要批准吗？", "视工程而定。有些小改动可能不需要，但结构或格局改动通常需要。"),
         ("我的单位已经有扩建，会影响执照吗？", "如果扩建未获批准，就可能会。让我们帮您检查。"),
         ("为什么招牌需要结构图？", "较大或位于高处的招牌，以及 LED 屏幕，可能需要图纸证明结构安全。"),
         ("什么是地契转换？", "就是申请更改土地的批准用途，例如从农业改为商业或工业。程序视州属而定。"),
         ("图纸和执照可以一起办吗？", "可以，这样就不必在不同单位之间来回奔波。")],
    cta="准备在您的场所动工？开工之前先和我们谈谈。",
  ),
  dict(
    nav="监管与行业合规",
    h1="监管审批与认证，交给我们办理",
    sub="公司注册、部门审批、进出口准证、商标及行业认证。我们与各部门打交道，让您专心经营生意。",
    btn="WhatsApp 告诉我们您的业务类型",
    wa="您好 Toh’s Sign，我想咨询监管审批与认证。我的业务类型是：",
    handle_title="我们办理的项目",
    handle=[("公司与贸易", "SSM 注册（Sdn Bhd、独资、合伙）、商标注册、KPDN 零售及批发（WRT）执照"),
            ("部门与投资", "MITI、MIDA、MOF、MOTAC"),
            ("卫生与食品", "MOH（KKM）、NPRA、FoSIM、食品处理证书"),
            ("认证", "HALAL、HACCP、GMP、MESTI"),
            ("进出口与关税", "进出口准证、MAQIS、LMW、RMK、HS 编码、免税"),
            ("环境与安全", "DOE、DOSH（JKKP）、灭火器、虫害防治"),
            ("行业局", "DVS（肉类、乳制品、宠物业）、MPOB、MTIB、LGM（橡胶）、MDA、SIRIM、ST"),
            ("公用事业与建筑", "TNB、Air Selangor、CIDB"),
            ("其他", "KDN 印刷执照、Dewan Bahasa dan Pustaka")],
    situations=["您正在成立公司，需要注册及行业执照",
                "您进口或出口产品，需要准证或 HS 编码分类",
                "您生产食品、化妆品、医疗器材或电器产品",
                "您的买家或超市要求 HALAL、HACCP 或 GMP 认证",
                "您要申请政府招标或投资奖励",
                "您经营宠物店、肉类或乳制品生意，需要 DVS 批准"],
    you="告诉我们您的产品、业务活动和目标。",
    we="我们确定涉及哪些部门、准备并提交申请、跟进，并跟踪更新日期。",
    before=["一种产品可能涉及多个部门。在推出或进口之前，先弄清楚所有相关部门。",
            "有些认证取决于您的场所和流程，不只是文件。",
            "如果买家或招标有截止日期，请尽早开始。"],
    faq=[("我的产品需要哪些批准？", "视产品本身、生产方式和销售地点而定。告诉我们您的产品，我们帮您逐一列出。"),
         ("可以先进口，之后再申请吗？", "有风险。有些货物必须在抵达前取得准证，否则可能被海关扣留。"),
         ("你们办理 HALAL 和 HACCP 等认证吗？", "办理，我们协助申请和准备文件。"),
         ("公司注册和执照可以一起办吗？", "可以，从 SSM 注册到场所及行业执照都可以。"),
         ("我需要亲自和各部门打交道吗？", "提交和跟进由我们处理。只有部门要求本人出席时，例如某些检查，您才需要到场。")],
    cta="不确定需要找哪个部门？告诉我们您的产品或生意，我们为您指明方向。",
  ),
]

# What we do for the client, as single tasks (same content as each service's "we" sentence).
WE = {
  "en": [["Check the premise", "Prepare the application", "Submit it to the council", "Follow up with officers", "Coordinate inspections and other approvals", "Remind you when it’s time to renew"],
         ["Check the premise suits the activity", "Identify which licenses apply", "Prepare the applications and supporting documents", "Submit and follow up with the authorities", "Handle renewals"],
         ["Check the design against council requirements", "Advise on changes", "Arrange drawings where needed", "Submit and follow up", "Handle renewals"],
         ["Prepare the drawings, endorsed by qualified professionals where the council requires it", "Submit them", "Follow up on comments and amendments", "Connect the approval to your license application"],
         ["Identify which agencies apply", "Prepare the applications", "Submit and follow up", "Keep track of renewals"]],
  "zh": [["检查场所", "准备申请", "向市政局提交", "跟进官员", "协调检查及其他所需审批", "在执照到期前提醒您更新"],
         ["检查场所是否适合该活动", "确定需要哪些执照", "准备申请及证明文件", "提交并跟进有关当局", "处理更新"],
         ["按市政局的要求检查设计", "建议修改", "按需安排图纸", "提交并跟进", "处理更新"],
         ["准备所需图纸（市政局要求时由合格专业人士签署认可）", "提交图纸", "跟进意见和修改", "把批准衔接到您的执照申请"],
         ["确定涉及哪些部门", "准备申请", "提交并跟进", "跟踪更新日期"]],
}
ART = ["business", "entertainment", "advertisement", "engineering", "other"]

UI = {
  "en": dict(lang="en", sfx="", home="./", h="./#", skip="Skip to content", logo_label="Toh’s Sign, home",
             logo_alt="Toh’s Sign Informatic Sdn Bhd and Toh’s Sign Consultancy Sdn Bhd", nav_label="Main", menu="Menu", close="Close",
             nav=[("services", "Services"), ("why", "Why us"), ("about", "About"), ("team", "Our team"), ("contact", "Contact")],
             team="team.html", lang_label="Language 语言", wa_btn="WhatsApp us",
             wa_head="Hi%20Toh%E2%80%99s%20Sign%2C%20I%E2%80%99d%20like%20a%20free%20licensing%20consultation.",
             crumb="Services", crumb_label="Breadcrumb", of="Service {} of 05", faq_link="Read common questions",
             s_sit="Is this your situation?", s_split="What you do vs what we do", you="You", we="We",
             ask="Have another question?", fine="Fine of up to",
             s_glance="At a glance", when="When you need it", without="Without it",
             s_docs="Documents to prepare", s_steps="How the process works",
             docs_link="See the documents to prepare",
             docs_lead="Requirements differ by council and by trade. We confirm your exact list in the free consultation.",
             steps_lead="The usual path at the local council. We handle each step for you.",
             docs_note="Tick what you already have. Nothing is saved or sent until you press the button.",
             docs_intro="Hi Toh’s Sign, I’m asking about: {}.", docs_have="I already have:", docs_missing="I still need help with:",
             docs_count="{n} of {t} ready", docs_send="Send this list on WhatsApp",
             s_before="Check this before you start", s_faq="Common questions", more="More services", back="All services",
             title_sfx=" · Toh’s Sign", careers="careers.html", privacy="privacy.html",
             foot_tag="Business licensing consultancy in Kuala Lumpur since 1997.", foot_services="Services", foot_company="Company",
             foot_policies="Policies", foot_about="About Toh’s Sign", foot_team="Our team", foot_careers="Careers", foot_contact="Contact",
             foot_privacy="Privacy policy", pager_label="Other services", prev="Previous", next="Next"),
  "zh": dict(lang="zh-Hans", sfx="-zh", home="zh.html", h="zh.html#", skip="跳至内容", logo_label="Toh’s Sign 首页",
             logo_alt="Toh’s Sign Informatic Sdn Bhd 与 Toh’s Sign Consultancy Sdn Bhd", nav_label="主菜单", menu="菜单", close="关闭",
             nav=[("services", "服务"), ("why", "为什么选择我们"), ("about", "关于我们"), ("team", "我们的团队"), ("contact", "联系我们")],
             team="team-zh.html", lang_label="语言 Language", wa_btn="WhatsApp 咨询",
             wa_head="%E6%82%A8%E5%A5%BD%20Toh%E2%80%99s%20Sign%EF%BC%8C%E6%88%91%E6%83%B3%E9%A2%84%E7%BA%A6%E5%85%8D%E8%B4%B9%E7%9A%84%E6%89%A7%E7%85%A7%E5%92%A8%E8%AF%A2%E3%80%82",
             crumb="服务", crumb_label="页面路径", of="服务 {} / 05", faq_link="查看常见问题",
             s_sit="您是否遇到以下情况？", s_split="您要做的，和我们会做的", you="您", we="我们",
             ask="还有其他问题？", fine="最高罚款",
             s_glance="重点一览", when="什么时候需要", without="没有执照的后果",
             s_docs="需要准备的文件", s_steps="申请流程",
             docs_link="查看需要准备的文件",
             docs_lead="各市政局及行业的要求不同。我们会在免费咨询时确认您的确切清单。",
             steps_lead="地方政府的一般流程。每一步都由我们为您办理。",
             docs_note="勾选您已经有的文件。按下按钮之前，不会保存或发送任何资料。",
             docs_intro="您好 Toh’s Sign，我想咨询：{}。", docs_have="我已经准备好：", docs_missing="我还需要协助：",
             docs_count="已准备 {n} / {t} 项", docs_send="用 WhatsApp 发送这份清单",
             s_before="开始之前请注意", s_faq="常见问题", more="其他服务", back="全部服务",
             title_sfx=" · Toh’s Sign", careers="careers-zh.html", privacy="privacy-zh.html",
             foot_tag="吉隆坡商业执照咨询公司，始于1997年。", foot_services="服务", foot_company="公司",
             foot_policies="政策", foot_about="关于 Toh’s Sign", foot_team="我们的团队", foot_careers="加入我们", foot_contact="联系我们",
             foot_privacy="隐私政策", pager_label="其他服务", prev="上一项", next="下一项"),
}


def page(slug, lang):
    return f"service-{slug}{UI[lang]['sfx']}.html"


# The stage behind each licence, the sheet it is printed on, and its drawing (cert.js, home.js).
STAGE = {
    "business": [("entertainment", "business", "l-company"), ("advertisement", "business", "g-factory"), ("environment", "other", "w-renew"), ("engineering", "engineering", "l-edit")],
    "entertainment": [("business", "business", "l-bottle"), ("other", "engineering", "entertainment"), ("advertisement", "business", "l-music"), ("environment", "other", "l-banner"), ("engineering", "engineering", "w-renew")],
    "advertisement": [("entertainment", "business", "l-sign"), ("business", "business", "l-banner"), ("environment", "other", "l-street"), ("engineering", "engineering", "w-renew")],
    "engineering": [("business", "other", "l-roller"), ("advertisement", "business", "business"), ("entertainment", "advertisement", "advertisement"), ("environment", "other", "l-land")],
    "compliance": [("business", "business", "l-company"), ("advertisement", "business", "g-factory"), ("environment", "other", "l-health"), ("engineering", "engineering", "other"), ("entertainment", "business", "l-truck"),
                   ("business", "engineering", "g-environment"), ("advertisement", "advertisement", "w-check"), ("other", "business", "g-lifting"), ("environment", "other", "w-docs")],
}


def item(x, n, slug, lang):
    name, text = x if isinstance(x, tuple) else (x, "")
    scene, look, art = STAGE[slug][n - 1]
    ask, about, word = ("Hi Toh’s Sign, I’d like to ask about: ", " about: ", "Enquire") if lang == "en" else ("您好 Toh’s Sign，我想咨询：", "：", "咨询")
    covers = f'\n            <p class="license-covers">{text}</p>' if text else ""
    return f"""<li class="license" id="c{n}" data-license="{scene}" data-look="{look}">
            <img class="art" src="assets/images/art-{art}.svg" width="400" height="380" alt="" loading="lazy">
            <h3 class="license-name svc-term">{name}</h3>{covers}
            <a class="license-ask" rel="noopener" target="_blank" href="{WA}{quote(ask + name, safe='')}"><span>{word}<span class="visually-hidden">{about}{name}</span></span>{ARROW}</a>
          </li>"""


def build(i, lang):
    u = UI[lang]
    d = (EN if lang == "en" else ZH)[i]
    slug = SLUGS[i]
    no = f"{i + 1:02d}"
    file = page(slug, lang)
    wa = WA + quote(d["wa"], safe="")
    nav = "\n".join(
        f'          <li><a href="{u["h"]}services" aria-current="page">{lbl}</a></li>' if sec == "services"
        else f'          <li><a href="{u["team"]}">{lbl}</a></li>' if sec == "team"
        else f'          <li><a href="{sec}{u["sfx"]}.html">{lbl}</a></li>' for sec, lbl in u["nav"])
    en_file, zh_file = page(slug, "en"), page(slug, "zh")
    if lang == "en":
        lang_nav = f'<a href="{en_file}" lang="en" hreflang="en" aria-current="page">EN</a><span aria-hidden="true">|</span><a href="{zh_file}" lang="zh-Hans" hreflang="zh-Hans">中文</a>'
    else:
        lang_nav = f'<a href="{en_file}" lang="en" hreflang="en">EN</a><span aria-hidden="true">|</span><a href="{zh_file}" lang="zh-Hans" hreflang="zh-Hans" aria-current="page">中文</a>'
    handle = "\n".join(f"          {item(x, n, slug, lang)}" for n, x in enumerate(d["handle"], 1))
    guides = ""
    if slug == "compliance":
        from guides_content import GUIDES
        title = "Detailed guides" if lang == "en" else "详细指南"
        sub = ("Step-by-step guides for the approvals we’re asked about most." if lang == "en" else "我们最常被问到的审批，逐步说明。")
        looks = {"mida-manufacturing-licence": ("business", "factory"), "mida-machinery-exemption": ("engineering", "machinery"),
                 "certificate-of-origin": ("advertisement", "origin"), "dosh-workplace": ("compliance", "workplace"),
                 "dosh-cf-pressure-plant": ("entertainment", "pressure"), "dosh-cf-lifting": ("business", "lifting"),
                 "doe-environmental": ("environment", "environment")}
        items = "".join(
            f'<li><a class="tile" data-service="{looks[g["slug"]][0]}" href="guide-{g["slug"]}{u["sfx"]}.html"><span class="plate"><img src="assets/images/art-g-{looks[g["slug"]][1]}.svg" width="400" height="380" alt="" loading="lazy"></span>'
            f'<span class="tile-name"><span class="tile-agency">{g["agency"]}</span>{g[lang]["nav"]}</span>{ARROW}</a></li>' for g in GUIDES)
        guides = (f'    <section class="svc-guides"><div class="container"><h2 class="svc-guides-title">{title}</h2><p class="svc-guides-sub">{sub}</p>'
                  f'<ul class="tiles">{items}</ul></div></section>')
    # Documents checklist and process steps, when verified content exists for this service (services_detail.py).
    from services_detail import DETAIL
    from html import escape
    det = DETAIL.get(slug, {}).get(lang)
    detail = ""
    if det:
        n, groups = 0, []
        for title, items in det["docs"]:
            lis = []
            for it in items:
                n += 1
                lis.append(f'<li class="gd-doc"><input type="checkbox" id="doc-{n}"><label for="doc-{n}">{it}</label></li>')
            groups.append(f'<div class="gd-docs-group"><p class="gd-docs-title">{title}</p><ul class="gd-doc-list">{"".join(lis)}</ul></div>')
        steps = "".join(f'<li class="sv-step"><div><h3 class="sv-step-title">{t}</h3><p class="sv-step-text">{x}</p></div></li>' for t, x in det["steps"])
        glance = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in det["glance"])
        when = "".join(f"<li>{x}</li>" for x in det["when"])
        fine = f'<p class="tk-fine"><span>{u["fine"]}</span><b class="num">{det["fine"]}</b></p>' if det.get("fine") else ""
        detail = f"""
    <!-- Key facts printed on a licence sheet; beside it, when it applies and what a missing licence can cost. -->
    <section id="glance" class="sv-glance" aria-labelledby="h-glance">
      <div class="container">
        <div class="cert sheet-big">
          <h2 id="h-glance">{u['s_glance']}</h2>
          <dl>{glance}</dl>
          <img class="sheet-seal" src="assets/images/seal.svg" width="200" height="200" alt="" loading="lazy">
        </div>
        <div class="sv-when">
          <h3>{u['when']}</h3>
          <ul>{when}</ul>
        </div>
      </div>
    </section>
    <section class="fine" aria-labelledby="h-without"><div class="container"><h2 id="h-without">{u['without']}</h2><p>{det['without']}</p>{fine}</div></section>

    <!-- Documents: ticking an item writes on the certificate; the last one seals it. -->
    <section id="docs" class="sv-docs" aria-labelledby="h-docs">
      <div class="container" data-docs data-intro="{escape(u['docs_intro'].format(d['nav']))}" data-have="{escape(u['docs_have'])}" data-missing="{escape(u['docs_missing'])}" data-count-text="{escape(u['docs_count'])}">
        <div class="sv-docs-head">
          <h2 id="h-docs">{u['s_docs']}</h2>
          <p class="sv-note">{u['docs_lead']}</p>
        </div>
        <div class="sv-docs-list">{"".join(groups)}</div>
        <div class="sv-docs-done">
          <div class="cert dossier" aria-hidden="true"><i></i><i></i><img src="assets/images/seal.svg" width="200" height="200" alt="" loading="lazy"></div>
          <div class="gd-docs-foot" hidden><p class="gd-docs-count" data-docs-count></p><a class="btn btn-ink" data-docs-send href="{wa}" rel="noopener" target="_blank">{u['docs_send']}</a></div>
          <p class="gd-docs-note">{u['docs_note']}</p>
        </div>
      </div>
    </section>

    <!-- Process: one full sheet of colour per step, each landing on the last. -->
    <section id="steps" class="sv-steps on-navy" aria-labelledby="h-steps">
      <div class="container sv-steps-head">
        <h2 id="h-steps">{u['s_steps']}</h2>
        <p class="sv-note">{u['steps_lead']}</p>
      </div>
      <ol class="sv-step-list">{steps}</ol>
    </section>
"""
    sits = "\n".join(f'          <li>{TICK}<span>{s}</span></li>' for s in d["situations"])
    know = "".join(f"<li>{TICK}<span>{x}</span></li>" for x in det.get("notes", [])) if det else ""
    know = f'\n        <ul class="sv-know">{know}</ul>' if know else ""
    tasks = "".join(f"<li><span>{x}</span>{TICK}</li>" for x in WE[lang][i])
    before = "\n".join(f'          <li><p>{b}</p></li>' for b in d["before"])
    faq = "\n".join(
        f'          <details class="svc-q"><summary><span>{q}</span>{PLUS}</summary><p>{a}</p></details>' for q, a in d["faq"])
    data = EN if lang == "en" else ZH
    more = "\n".join(
        f'          <li><a class="tile" data-service="{s}" href="{page(s, lang)}"><span class="plate"><img src="assets/images/art-{ART[j]}.svg" width="400" height="380" alt="" loading="lazy"></span>'
        f'<span class="tile-name">{data[j]["nav"]}</span>{ARROW}</a></li>'
        for j, s in enumerate(SLUGS) if j != i)
    flic = "\n".join(f'          <li><a href="{page(s, lang)}"{CUR if j == i else ""}>{data[j]["nav"]}</a></li>' for j, s in enumerate(SLUGS))
    prev_i, next_i = (i - 1) % 5, (i + 1) % 5

    html = f"""<!doctype html>
<html lang="{u['lang']}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{d['nav']}{u['title_sfx']}</title>
  <meta name="description" content="{d['sub']}">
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
  <link rel="stylesheet" href="tokens.css?v=3">
  <link rel="stylesheet" href="base.css?v=3">
  <link rel="stylesheet" href="styles.css?v=53">
  <link rel="stylesheet" href="folio.css?v=4">
</head>
<body class="page-service">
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
  </header>

  <main id="main" data-service="{slug}">
    <!-- The stage: the opening, then every licence, beside one 3D licence that turns to a new sheet for each (cert.js, home.js). -->
    <div class="stage" data-scene="{ART[i]}">
      <section class="hero sv-hero" aria-labelledby="svc-title">
        <div class="container"><div class="hero-main">
          <nav class="svc-crumb" aria-label="{u['crumb_label']}"><a href="{u['h']}services">{u['crumb']}</a><span aria-hidden="true">/</span><span aria-current="page">{d['nav']}</span></nav>
          <h1 id="svc-title">{d['h1']}</h1>
          <p class="lead">{d['sub']}</p>
          <div class="svc-actions">
            <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{d['btn']}</a>
            {f'<a class="link-arrow" href="#docs"><span>{u["docs_link"]}</span>{ARROW}</a>' if det else f'<a class="link-arrow" href="#faq"><span>{u["faq_link"]}</span>{ARROW}</a>'}
          </div>
        </div></div>
      </section>
      <div class="sheet3d" aria-hidden="true"><div class="cert-pin"><canvas class="cert-canvas" data-seal="{'APPROVED' if lang == 'en' else '批准'}" data-name="{d['nav']}" data-look="{ART[i]}" data-art="assets/images/art-{ART[i]}.svg"></canvas><img class="cert-still" src="assets/images/licence-still-{lang}.webp" width="1000" height="1000" alt="" loading="lazy"></div></div>
      <section class="stage-list" aria-labelledby="h-handle">
        <div class="container">
          <header class="sec-head"><h2 id="h-handle">{d['handle_title']}</h2></header>
          <ol class="licenses">
{handle}
          </ol>
        </div>
      </section>
    </div>
{guides}
    <!-- Picking a line writes it into the message beside it (folio.js). -->
    <section class="sv-sits" aria-labelledby="h-sit">
      <div class="container">
        <div><h2 id="h-sit">{u['s_sit']}</h2>        <ul class="svc-sits" data-hint="{'Tap what fits you' if lang == 'en' else '点选符合您的情况'}" data-send="{'Send on WhatsApp ({n})' if lang == 'en' else '把选中的 {n} 项发到 WhatsApp'}" data-intro="{f"Hi Toh’s Sign, this is my situation ({d['nav']}):" if lang == 'en' else f"您好 Toh’s Sign，我的情况是（{d['nav']}）："}">
{sits}
        </ul></div>
      </div>
    </section>

    <!-- You send three things; we do the list. -->
    <section class="deal" aria-labelledby="h-split">
      <div class="deal-you">
        <h2 id="h-split">{u['s_split']}</h2>
        <div><p class="deal-who">{u['you']}</p><p class="deal-msg">{d['you']}</p></div>
        <div class="papers" aria-hidden="true"><i class="p-map"></i><i class="p-doc"></i><span class="plate"><img src="assets/images/art-{ART[i]}.svg" width="400" height="380" alt="" loading="lazy"></span></div>
      </div>
      <div class="deal-we on-navy">
        <p class="deal-who">{u['we']}</p><ol>{tasks}</ol>
      </div>
    </section>
{detail}
    <section id="before" class="sv-before" aria-labelledby="h-before">
      <div class="container">
        <h2 id="h-before">{u['s_before']}</h2>
        <ol class="advice">
{before}
        </ol>{know}
      </div>
    </section>

    <section id="faq" class="sv-faq" aria-labelledby="h-faq">
      <div class="container">
        <div class="sv-faq-side">
          <h2 id="h-faq">{u['s_faq']}</h2>
          <div class="sv-ask"><p>{u['ask']}</p><a class="btn btn-ink" href="{wa}" rel="noopener" target="_blank">{u['wa_btn']}</a></div>
        </div>
        <div class="svc-faq">
{faq}
        </div>
      </div>
    </section>

    <!-- Closing call to action. -->
    <section class="svc-cta" aria-label="{d['btn']}">
      <div class="container svc-cta-row">
        <p class="svc-cta-text">{d['cta']}</p>
        <a class="btn btn-primary" href="{wa}" rel="noopener" target="_blank">{d['btn']}</a>
      </div>
    </section>

    <!-- All five services, this one marked. -->
    <nav class="svc-more" aria-labelledby="h-more">
      <div class="container">
        <div class="svc-more-head">
          <h2 id="h-more" class="svc-more-title">{u['more']}</h2>
          <a class="link-arrow svc-back" href="{u['h']}services">{BACK}<span>{u['back']}</span></a>
        </div>
        <ol class="tiles">
{more}
        </ol>
      </div>
    </nav>
  </main>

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
          <li><a href="about{u['sfx']}.html">{u['foot_about']}</a></li>
          <li><a href="{u['team']}">{u['foot_team']}</a></li>
          <li><a href="{u['careers']}">{u['foot_careers']}</a></li>
          <li><a href="contact{u['sfx']}.html">{u['foot_contact']}</a></li>
          <li><a href="https://www.facebook.com/tohssignlicense.my" rel="noopener" target="_blank">Facebook</a></li>
        </ul></nav>
        <nav aria-labelledby="ft-help"><p id="ft-help" class="foot-title">{u['foot_policies']}</p><ul class="foot-list">
          <li><a href="{u['privacy']}">{u['foot_privacy']}</a></li>
        </ul></nav>
      </div>
      <p class="foot-legal">© 2026 Toh’s Sign Informatic Sdn Bhd (713854-H) · Toh’s Sign Consultancy Sdn Bhd (1563660-H)</p>
    </div>
  </footer>

  <script src="main.js?v=36" defer></script>
  <script src="cert.js?v=3" defer></script>
  <script src="home.js?v=5" defer></script>
  <script src="folio.js?v=2" defer></script>
  <script src="guide.js?v=5" defer></script>
</body>
</html>
"""
    (OUT / file).write_text(html, encoding="utf-8", newline="\n")


for lang in ("en", "zh"):
    for i in range(5):
        build(i, lang)
print("ok")
