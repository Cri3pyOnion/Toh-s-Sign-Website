"""Wording for the license pages that used to share one broad page, now one page per license (English and Chinese).
Built from the firm's service text, its knowledge base and the checked council details (verify_*.md), kept general: no council names on checklists, fines, deadlines or fees.

Each page: id (file name), art, en/zh with name, lead, wa and sections.
A section is (id, heading, [(kind, items), ...]); heading None takes the standard heading for that id.
Kinds: p, ticks, steps [(title, text)], rows [(label, text)], docs [(group, [items])], faq [(q, a)], h3.
[[page-id]] in a text becomes a link to that page, using its name."""

from approvals_content import APPROVALS

PAGES = [
 # ------------------------------------------------------------------ Business premises
 dict(id="service-business", art="business",
  en=dict(name="Business premises license",
   lead="For shops, offices and stores. We apply to your local council, follow up with the officers and renew the license on your behalf.",
   wa="Hi Toh’s Sign, I’d like help with a business premises license. My premises address is: ",
   sections=[
    ("glance", None, [
      ("rows", [("Issued by", "The licensing department of your local council"),
                ("Signboard", "Usually applied for together with the premises license"),
                ("Also involved", "SSM, Dewan Bahasa dan Pustaka (signboard wording) and, for some trades, other agencies such as the fire, health or environment department")])]),
    ("who", None, [("ticks", ["Before you start trading", "When you open another outlet or move to a new address", "When you add a new business activity", "When the company name, ownership or signboard changes",
                              "When the license is due for renewal"])]),
    ("handle", None, [("ticks", ["New licenses for shop units, offices and stores", "Renewals, with a reminder when it’s time", "Amendments: change of business activity, owner or premises details", "Checking the premises before you commit to it",
                                 "Preparing the application, submitting it to the council and following up with officers", "Coordinating inspections and other required approvals",
                                 "Applications that were rejected, are stuck, or that you started yourself"])]),
    ("docs", None, [("docs", [
      ("About you and your business", ["Copy of the IC or passport of the owner or directors", "SSM registration documents", "Passport-size photo of the applicant"]),
      ("About the premises", ["Colour photos of the premises, outside and inside", "Tenancy agreement, or proof of ownership", "Floor plan with measurements",
                             "Location plan", "The building’s completion certificate (CF or CCC)", "Latest assessment tax bill", "Approval for any partitions, awnings or renovations"]),
      ("About your signboard", ["Colour signboard design with measurements"]),
      ("Only for some trades", ["Approval from the agency for your trade, such as a clinic, tuition centre or nursery", "Planning approval, if the use of the building is changing"])])]),
    ("steps", None, [("steps", [
      ("Check the premises", "Confirm which council the address falls under, and that the building may be used for your activity."),
      ("Gather the documents", "Collect the items above, including any approval your trade needs."),
      ("Submit the application", "The premises and signboard usually go in together."),
      ("Review and inspection", "The council checks the documents and may inspect the premises before it decides."),
      ("Pay and display", "Once approved, pay the license fee and display the license at the premises."),
      ("Renew on time", "We keep track of your renewal date and remind you.")])]),
    ("know", None, [
      ("ticks", ["Check the address before signing the tenancy.",
                 "Don’t renovate first. Some layout changes need approval before a license can be issued.",
                 "A license usually doesn’t transfer to you from the previous tenant, or move with you to a new address.",
                 "A license covers only the activities printed on it.",
                 "Unapproved renovations and fire safety problems can hold up an application. See [[license-fire-safety]].",
                 "Selling alcohol and public entertainment need their own licenses.",
                 "Operating without a license can lead to a fine or other action by the council."])]),
   ]),
  zh=dict(name="营业场所执照",
   lead="适用于店铺、办公室和商店。我们代您向所属市政局申请、跟进官员，并办理更新。",
   wa="您好 Toh’s Sign，我想办理营业场所执照。我的场所地址是：",
   sections=[
    ("glance", None, [
      ("rows", [("审批机构", "所属市政局的执照部门"),
                ("招牌", "通常与场所执照一并申请"),
                ("其他相关部门", "SSM、国家语文出版局（招牌文字）；部分行业还涉及消防局、卫生局或环境局等部门")])]),
    ("who", None, [("ticks", ["在场所开始营业之前", "开设分店或搬迁到新地址时", "增加新的营业项目时", "公司名称、股权或招牌有更改时", "执照到期更新时"])]),
    ("handle", None, [("ticks", ["店铺单位、办公室及商店的新执照", "执照更新，并在到期前提醒您", "执照修改：更改业务性质、业主或场所资料", "在您做决定之前，先检查场所",
                                 "准备申请、向市政局提交，并跟进官员", "协调检查及其他所需审批", "接手被拒、卡住，或您自己已开始的申请"])]),
    ("docs", None, [("docs", [
      ("业主与公司资料", ["业主或董事的身份证或护照副本", "SSM 注册文件", "申请人护照型照片"]),
      ("场所资料", ["场所内外的彩色照片", "租约或产权证明", "附尺寸的平面图", "位置图", "建筑物的完工证书（CF 或 CCC）", "最新的门牌税单", "隔间、遮阳棚或装修的批准文件"]),
      ("招牌资料", ["附尺寸的彩色招牌设计图"]),
      ("只适用于部分行业", ["所属行业的主管部门批准，例如诊所、补习中心或托儿所", "规划批准（如更改建筑物用途）"])])]),
    ("steps", None, [("steps", [
      ("检查场所", "确认地址属于哪个市政局，以及建筑物是否可用于您的行业。"), ("准备文件", "备齐以上文件，包括行业所需的批准。"),
      ("提交申请", "场所与招牌通常一并提交。"), ("审核与检查", "市政局审核文件，并可能到场检查，之后才作出决定。"),
      ("缴费与展示", "获批后缴付执照费，并在场所内展示执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")])]),
    ("know", None, [
      ("ticks", ["签租约之前先查地址。",
                 "不要先装修。有些格局改动必须先获批准，才能发出执照。",
                 "前租户的执照通常不能转给您，执照通常也不能随您搬到新地址。",
                 "执照只涵盖所列明的营业项目。",
                 "未经批准的装修和消防问题可能拖延申请，请参阅[[license-fire-safety]]。",
                 "卖酒和公众娱乐各需要自己的执照。",
                 "无执照营业，可能被罚款或面对市政局的其他行动。"])]),
   ])),

 # ------------------------------------------------------------------ Food, drink and entertainment
 dict(id="license-liquor", art="l-bottle",
  en=dict(name="Liquor license",
   lead="For restaurants, bars and shops that sell alcohol. We prepare the application, collect every department’s support letter and follow up until the license is issued.",
   wa="Hi Toh’s Sign, I’d like help with a liquor license. My outlet is at: ",
   sections=[
    ("glance", None, [
      ("p", ["A liquor license lets premises sell alcohol, to drink there or to take away. Several departments have to give their support first, so most of the work is getting those approvals in the right order."]),
      ("rows", [("Decided by", "The liquor licensing authority for your area"),
                ("Also involved", "Health department, local council, Bomba, Customs and the police"), ("Usual time", "Several months for a new license")])]),
    ("who", None, [("ticks", ["You sell or serve alcohol in a restaurant, bar, café or shop", "You serve alcohol at a one-off event, which needs a temporary license", "The business is moving or changing hands"])]),
    ("handle", "Approvals we obtain for you", [("ticks", ["Health department approval", "Support letter from the local council", "Fire and Rescue Department (Bomba) support letter", "Royal Malaysian Customs support letter", "Police support letter", "Renewals and amendments"])]),
    ("docs", None, [("docs", [(None, ["Copy of the business license for the premises", "IC copy and passport-size photos of the applicant", "SSM and company documents", "Photos of the premises, inside and outside", "Proof of the public notice, where one is required"])])]),
    ("steps", None, [("steps", [
      ("Get the business license first", "The application asks for a copy of the premises’s [[service-business]]."),
      ("Check the premises", "We confirm the outlet and its location are suitable. Places close to homes, schools, hospitals or places of worship are often restricted."),
      ("Publish the notice", "A new application usually has to be announced to the public."),
      ("Submit the application", "It goes to the licensing authority for your area."),
      ("Collect the support letters", "We apply to each department and follow up on their inspections."),
      ("Wait for the decision", "The authority decides, and may add conditions."),
      ("Pay, display and renew", "The license is issued once the fee is paid, and must be renewed before it expires.")])]),
    ("know", None, [("ticks", ["Not every type of shop can get a liquor license, so check with us first.",
      "A bar with live music, karaoke or other entertainment also needs an [[license-entertainment]].",
      "Opening late at night may need a separate approval.",
      "Selling alcohol without a license is an offence.",
      "The government license fee, any deposit and the public notice are paid separately from our service."])]),
   ]),
  zh=dict(name="酒类执照",
   lead="适用于售卖酒类的餐厅、酒吧和商店。我们准备申请文件，取得各部门的支持信，并跟进至执照发出。",
   wa="您好 Toh’s Sign，我想申请酒类执照。我的店址是：",
   sections=[
    ("glance", None, [
      ("p", ["酒类执照让营业场所可以售卖酒类，包括堂食和外带。多个部门须先给予支持，所以大部分工作是按顺序取得这些批准。"]),
      ("rows", [("决定机构", "所属地区的酒类执照主管机构"),
                ("其他相关部门", "卫生局、市政局、消防局（Bomba）、关税局及警方"), ("一般所需时间", "新执照需要数个月")])]),
    ("who", None, [("ticks", ["在餐厅、酒吧、咖啡馆或商店售卖或提供酒类", "在一次性活动中提供酒类，须申请临时执照", "生意搬迁或转手时"])]),
    ("handle", "我们为您取得的批准", [("ticks", ["卫生局批准", "市政局支持信", "消防与拯救局（Bomba）支持信", "皇家关税局支持信", "警方支持信", "更新与修改"])]),
    ("docs", None, [("docs", [(None, ["场所的营业执照副本", "申请人身份证副本及护照型照片", "SSM 及公司文件", "场所内外的照片", "公告证明（如须公告）"])])]),
    ("steps", None, [("steps", [
      ("先取得营业执照", "申请时须提供场所的[[service-business]]副本。"),
      ("检查场所", "确认店面和地点是否合适。靠近住宅、学校、医院或宗教场所的地点往往受限制。"),
      ("刊登通告", "新申请通常须向公众公告。"),
      ("提交申请", "向所属地区的执照主管机构提交。"),
      ("取得支持信", "我们向各部门提出申请，并跟进他们的检查。"),
      ("等待决定", "由主管机构决定，并可附加条件。"),
      ("缴费、展示与更新", "缴费后即发出执照，并须在到期前更新。")])]),
    ("know", None, [("ticks", ["并非每种商店都能申请酒类执照，请先向我们查询。",
      "有现场音乐、卡拉OK或其他娱乐的酒吧，还需要[[license-entertainment]]。",
      "营业至深夜，可能需要另外申请批准。",
      "无执照售酒属违法行为。",
      "政府执照费、押金（如有）和公告费用，不包含在我们的服务费内。"])]),
   ])),

 dict(id="license-entertainment", art="l-music",
  en=dict(name="Entertainment license",
   lead="For karaoke, live music, snooker, video game centres and other entertainment outlets. We check the location first, then prepare and submit the application.",
   wa="Hi Toh’s Sign, I’d like help with an entertainment license. My outlet is at: ",
   sections=[
    ("glance", None, [
      ("p", ["An entertainment license is needed where the public is entertained on your premises. There are rules on where these outlets may open, so the location decides most cases."]),
      ("rows", [("Issued by", "The licensing authority for your area, usually through the local council"), ("Usual time", "Several months or longer")])]),
    ("who", None, [("ticks", ["Karaoke, live bands, DJs, snooker, video games, cyber cafés and similar outlets", "Live music, singing, dancing, games or screenings the public can attend", "Outlets that are moving or changing hands"])]),
    ("where", "Where it is restricted", [("p", ["Entertainment outlets usually have to keep a distance from:"]), ("ticks", ["Schools", "Places of worship", "Children’s playgrounds", "Residential areas"])]),
    ("handle", "What the application includes", [("ticks", ["The entertainment license application", "A report that justifies the chosen location, where one is needed", "Support letters from the community, where they apply", "Planning permission, where it is required", "Renewals and amendments"])]),
    ("docs", None, [("docs", [(None, ["Valid business license for the premises", "Completed application form, IC copy and passport photos of the applicant", "SSM and company registration papers", "Proof you may use the premises, such as the tenancy agreement with the owner’s consent", "Location plan, floor sketch plan, and photos inside and outside"])])]),
    ("steps", None, [("steps", [
      ("Get the business license first", "The application asks for a copy of the premises’s [[service-business]]."),
      ("Check the location", "We look at what is around the address before you sign a tenancy."),
      ("Submit the application", "We submit it with the documents and follow up."),
      ("Wait for the decision", "The authority decides, and may add conditions."),
      ("Pay, display and renew", "The license is issued once the fee is paid, and must be renewed before it expires.")])]),
    ("know", None, [("ticks", ["Commercial areas and shopping centres are the safer choice.", "CCTV and set opening hours help your case.", "Your concept matters. Bar or restaurant, live music or background music: each needs different licenses.", "Running entertainment without a license is an offence."])]),
   ]),
  zh=dict(name="娱乐执照",
   lead="适用于卡拉OK、现场音乐、桌球、电子游戏中心及其他娱乐场所。我们先检查地点，再准备并提交申请。",
   wa="您好 Toh’s Sign，我想申请娱乐执照。我的店址是：",
   sections=[
    ("glance", None, [
      ("p", ["在营业场所内为公众提供娱乐，就需要娱乐执照。这类场所的地点受到限制，所以地点往往决定申请能否成功。"]),
      ("rows", [("审批机构", "所属地区的执照主管机构，一般通过市政局办理"), ("一般所需时间", "数个月或更长时间")])]),
    ("who", None, [("ticks", ["卡拉OK、现场乐队、DJ、桌球、电子游戏、网吧及类似场所", "公众可参加的现场音乐、歌唱、舞蹈、游戏或放映", "场所搬迁或转手时"])]),
    ("where", "地点限制", [("p", ["娱乐场所通常必须与以下地点保持距离："]), ("ticks", ["学校", "宗教场所", "儿童游乐场", "住宅区"])]),
    ("handle", "申请包括什么", [("ticks", ["娱乐执照申请", "选址理由报告（如需要）", "社区支持信（如适用）", "规划准证（如规定需要）", "更新与修改"])]),
    ("docs", None, [("docs", [(None, ["场所的有效营业执照", "填妥的申请表格、申请人身份证副本及护照型照片", "SSM 及公司注册文件", "可使用该场所的证明，例如租约及业主同意书", "位置图、平面草图，以及场所内外照片"])])]),
    ("steps", None, [("steps", [
      ("先取得营业执照", "申请时须提供场所的[[service-business]]副本。"),
      ("检查地点", "在您签租约之前，我们先了解地址周边的环境。"),
      ("提交申请", "我们连同文件一起提交，并跟进进度。"),
      ("等待决定", "由主管机构决定，并可附加条件。"),
      ("缴费、展示与更新", "缴费后即发出执照，并须在到期前更新。")])]),
    ("know", None, [("ticks", ["商业区和购物中心是较稳妥的选择。", "安装闭路电视和设定营业时间，对申请有帮助。", "您的经营概念（酒吧还是餐厅、现场音乐还是背景音乐）会影响您需要哪些执照。", "无执照经营娱乐活动属违法行为。"])]),
   ])),

 dict(id="license-music", art="l-speaker",
  en=dict(name="Music license",
   lead="For cafés, gyms, shops and outlets that play or perform music. We find out which music copyright bodies apply to you, then prepare and submit the applications.",
   wa="Hi Toh’s Sign, I’d like to check if I need a music license. My outlet is: ",
   sections=[
    ("glance", None, [("p", ["Playing music in a business usually needs permission from the people who own the rights to it. In Malaysia, music copyright bodies give that permission on their behalf. It does not come from the council."]),
      ("rows", [("Issued by", "The music copyright bodies, which represent songwriters, record companies and performers"), ("Covers", "Playing or performing music in your outlet"), ("Separate from", "The business, liquor and entertainment licenses. One doesn’t cover the others")])]),
    ("who", None, [("ticks", ["You play background music in your café, gym or shop", "You show music videos or run karaoke", "You want a live band or DJ at your outlet, which may also need an [[license-entertainment]]"])]),
    ("handle", None, [("ticks", ["Checking how you use music, and which bodies apply", "Preparing the applications and supporting documents", "Submitting them and following up", "Renewals and changes"])]),
    ("know", None, [("ticks", ["More than one body may apply, because each represents different rights owners.", "A personal streaming subscription usually does not cover playing music in a business."])]),
   ]),
  zh=dict(name="音乐执照",
   lead="适用于播放或演奏音乐的咖啡馆、健身房、商店及其他场所。我们先确认您需要向哪些音乐版权机构申请，再准备并提交申请。",
   wa="您好 Toh’s Sign，我想了解是否需要音乐执照。我的场所是：",
   sections=[
    ("glance", None, [("p", ["在营业场所播放音乐，通常须取得版权持有人的许可。在马来西亚，由音乐版权机构代表他们发出许可，而不是由市政局发出。"]),
      ("rows", [("审批机构", "音乐版权机构，代表词曲作者、唱片公司及表演者"), ("涵盖范围", "在店内播放或演奏音乐"), ("独立于", "营业、酒类及娱乐执照。一项并不涵盖其他")])]),
    ("who", None, [("ticks", ["您在咖啡馆、健身房或商店里播放背景音乐", "您播放音乐影片或经营卡拉OK", "您想在店里安排现场乐队或 DJ，这可能还需要[[license-entertainment]]"])]),
    ("handle", None, [("ticks", ["了解您如何使用音乐，并确定涉及哪些机构", "准备申请及证明文件", "提交并跟进", "更新与修改"])]),
    ("know", None, [("ticks", ["可能涉及多个机构，因为各自代表不同的版权持有人。", "个人串流音乐订阅，通常不涵盖在营业场所播放。"])]),
   ])),

 dict(id="license-event", art="entertainment",
  en=dict(name="Event license",
   lead="For concerts, parties, roadshows, mall events and other one-off public events. We work out which licenses your event needs and apply for them.",
   wa="Hi Toh’s Sign, I’m planning an event. The date, venue and details are: ",
   sections=[
    ("glance", None, [("p", ["A short event the public can attend needs a license, even when it is held only once. Contact us early with the date, venue and event details."]),
      ("rows", [("Issued by", "Your local council"), ("If you serve alcohol", "You also need a temporary liquor license"), ("If you close a road", "You also need a [[license-road-closure]]")])]),
    ("who", None, [("ticks", ["Concerts, parties and public performances", "Roadshows, outdoor events and mall events", "Events that use tables, car parking spaces, canopies or a closed road"])]),
    ("handle", None, [("ticks", ["The event proposal for public events and performances", "Outdoor and mall event licenses", "Permission for tables, car parking and canopies outdoors", "The road closure for your event", "Temporary liquor license, if you serve alcohol"])]),
    ("docs", None, [("docs", [(None, ["Event date, venue and programme", "For a stage or tent: structure plan and an engineer’s certificate", "For shows: list of organisers and performers, and a summary of the show"])])]),
    ("know", None, [("ticks", ["Banners for the event need their own license. See [[license-banner]]."])]),
   ]),
  zh=dict(name="活动执照",
   lead="适用于演唱会、派对、路演、商场活动及其他一次性的公众活动。我们确定您的活动需要哪些执照，并代为申请。",
   wa="您好 Toh’s Sign，我正在筹办活动。日期、场地和详情是：",
   sections=[
    ("glance", None, [("p", ["公众可参加的短期活动，即使只办一次，也需要执照。请尽早把日期、场地和活动详情告诉我们。"]),
      ("rows", [("审批机构", "所属市政局"), ("如提供酒类", "还须申请临时酒类执照"), ("如需封路", "还须申请[[license-road-closure]]")])]),
    ("who", None, [("ticks", ["演唱会、派对及公众表演", "路演、户外活动及商场活动", "需要摆桌、使用停车位、搭帐篷或封路的活动"])]),
    ("handle", None, [("ticks", ["公众活动及表演的活动申请", "户外及商场活动执照", "户外摆桌、停车位及帐篷的申请", "活动封路申请", "临时酒类执照（如提供酒类）"])]),
    ("docs", None, [("docs", [(None, ["活动日期、场地及节目内容", "如搭建舞台或帐篷：结构图及工程师证明", "如属演出：主办方与表演者名单，以及内容简介"])])]),
    ("know", None, [("ticks", ["活动的横幅需要另外申请执照，请参阅[[license-banner]]。"])]),
   ])),

 # ------------------------------------------------------------------ Signs
 dict(id="service-advertisement", art="l-sign",
  en=dict(name="Signboard license",
   lead="For shopfront signs, wall signs and other permanent signs. We check the design against council requirements, apply for the license and handle renewals.",
   wa="Hi Toh’s Sign, I’d like help with a signboard license. I’ll send my sign design here.",
   sections=[
    ("glance", None, [
      ("p", ["Signboards generally need a license, including standard shopfront signs."]),
      ("rows", [("Issued by", "The licensing department of your local council"), ("Wording checked by", "Dewan Bahasa dan Pustaka (DBP). The council decides the license"),
                ("For a new shop", "Usually applied for together with the [[service-business]]")])]),
    ("who", None, [("ticks", ["You are putting up a signboard for a business premises", "You want to change, add or enlarge your signboard", "You’ve received a compound or a notice to remove your sign"])]),
    ("handle", None, [("ticks", ["Signboards, wall signs, sky signs, road signs and hoarding signs", "Checking the design and advising on changes", "Arranging drawings where needed", "Submitting the application and following up", "Renewals. The license is not one-time, and we keep track of the date"])]),
    ("docs", None, [("docs", [
      ("For every signboard", ["SSM registration documents", "Copy of the applicant’s IC or passport", "Colour design of the sign, with measurements"]),
      ("In some cases", ["Copy of the business license for the premises", "Tenancy agreement, or consent from the owner or building management", "Location plan or floor plan", "Structural drawings, for large or elevated signs"])])]),
    ("steps", None, [("steps", [
      ("Check the wording", "Bahasa Melayu must be the most prominent language on the sign."),
      ("Get the wording verified", "The design goes to DBP, which checks the language only."),
      ("Prepare the documents", "Gather the items above. Large or elevated signs may also need [[license-structural-drawings]]."),
      ("Apply to the council", "We submit the application and follow up."),
      ("Pay and collect the license", "Once approved, the fee and any deposit are paid before the license is issued."),
      ("Renew on time", "We keep track of your renewal date and remind you.")])]),
    ("know", None, [("ticks", ["Get approval before you install. Removing or redoing a sign costs more.",
      "Rules on size, position and lighting differ from place to place, so we check your design first.",
      "Putting up a sign without a license can lead to a fine or an order to remove it."])]),
   ]),
  zh=dict(name="招牌执照",
   lead="适用于店面招牌、墙面招牌及其他永久招牌。我们按市政局的要求检查设计、申请执照，并处理更新。",
   wa="您好 Toh’s Sign，我想申请招牌执照，我会在这里发送招牌设计。",
   sections=[
    ("glance", None, [
      ("p", ["招牌一般都需要执照，包括普通的店面招牌。"]),
      ("rows", [("审批机构", "所属市政局的执照部门"), ("文字审核", "国家语文出版局（DBP）；执照则由市政局决定"),
                ("新店铺", "通常与[[service-business]]一并申请")])]),
    ("who", None, [("ticks", ["为营业场所安装招牌", "您想更换、增加或放大招牌", "您收到罚单，或被通知拆除招牌"])]),
    ("handle", None, [("ticks", ["招牌、墙面招牌、高空招牌、路牌及围板广告", "检查设计并建议修改", "按需安排图纸", "提交申请并跟进", "更新。执照不是一次性的，我们会记录日期"])]),
    ("docs", None, [("docs", [
      ("所有招牌", ["SSM 注册文件", "申请人身份证或护照副本", "附尺寸的彩色招牌设计图"]),
      ("部分情况", ["场所的营业执照副本", "租约，或业主或大厦管理层的同意书", "位置图或平面图", "大型或位于高处的招牌：结构图"])])]),
    ("steps", None, [("steps", [
      ("检查文字", "招牌上必须以国文（马来文）最为显眼。"), ("审核文字", "设计图提交给 DBP，DBP 只审核语文。"),
      ("准备文件", "备齐以上文件。大型或位于高处的招牌可能还需要[[license-structural-drawings]]。"), ("向市政局申请", "我们提交申请并跟进。"),
      ("缴费并领取执照", "获批后，先缴付费用及押金（如有），才发出执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")])]),
    ("know", None, [("ticks", ["先获批准再安装。拆除或重做招牌的成本更高。", "尺寸、位置和灯光的规定因地区而异，所以我们会先检查您的设计。", "无执照安装招牌，可能被罚款或被勒令拆除。"])]),
   ])),

 dict(id="license-led-screen", art="l-screen",
  en=dict(name="LED screen license",
   lead="For digital signs and LED screens on a building or on its own structure. We arrange the drawings, apply to the council and follow up.",
   wa="Hi Toh’s Sign, I’d like help with an LED screen license. The location is: ",
   sections=[
    ("glance", None, [("p", ["An LED screen license is usually different from a normal signboard license. Digital signs tend to have stricter requirements."]),
      ("rows", [("Issued by", "The licensing department of your local council"), ("Also involved", "Dewan Bahasa dan Pustaka (DBP) for the wording, an engineer for the structure plans, and possibly the council’s building and planning departments")])]),
    ("who", None, [("ticks", ["You are installing an LED screen or other digital display outdoors", "The council has asked for drawings for your LED screen"])]),
    ("docs", None, [("docs", [
      (None, ["SSM registration documents", "Copy of the applicant’s IC or passport", "Colour design of the sign, with measurements", "Location plan", "Consent letter or rental agreement for the site",
              "Copy of the business license for the premises", "Structure plan certified by a qualified engineer", "Public liability insurance, where required"])])]),
    ("steps", None, [("steps", [
      ("Check the design", "We check it against the council’s requirements and advise on changes."), ("Get the wording verified", "The design goes to DBP, which checks the language only."),
      ("Prepare the structure plans", "A qualified engineer certifies that the structure is safe."), ("Apply to the council", "We submit the application and follow up."),
      ("Pay and collect the license", "Once approved, the fee and any deposit are paid before the license is issued.")])]),
    ("know", None, [("ticks", ["Get approval before you install.", "Brightness, size and position may be restricted, so send us the design and location early."])]),
   ]),
  zh=dict(name="LED 屏幕执照",
   lead="适用于安装在建筑物上或独立结构上的数码招牌和 LED 屏幕。我们安排图纸、向市政局申请并跟进。",
   wa="您好 Toh’s Sign，我想申请 LED 屏幕执照。地点是：",
   sections=[
    ("glance", None, [("p", ["LED 屏幕执照通常和一般招牌执照不同。数码招牌的要求往往更严格。"]),
      ("rows", [("审批机构", "所属市政局的执照部门"), ("其他相关部门", "国家语文出版局（DBP）审核文字、工程师认证结构图，并可能涉及市政局的建筑及规划部门")])]),
    ("who", None, [("ticks", ["您要在户外安装 LED 屏幕或其他数码展示", "市政局要求您提交 LED 屏幕的图纸"])]),
    ("docs", None, [("docs", [
      (None, ["SSM 注册文件", "申请人身份证或护照副本", "附尺寸的彩色招牌设计图", "位置图", "场地的同意书或租约",
              "场所的营业执照副本", "经合格工程师认证的结构图", "公共责任保险（如规定需要）"])])]),
    ("steps", None, [("steps", [
      ("检查设计", "我们按市政局的要求检查设计，并建议修改。"), ("审核文字", "设计图提交给 DBP，DBP 只审核语文。"), ("准备结构图", "由合格工程师认证结构安全。"),
      ("向市政局申请", "我们提交申请并跟进。"), ("缴费并领取执照", "获批后，先缴付费用及押金（如有），才发出执照。")])]),
    ("know", None, [("ticks", ["先获批准再安装。", "亮度、尺寸和位置可能受限制，请尽早把设计和地点发给我们。"])]),
   ])),

 dict(id="license-banner", art="l-banner",
  en=dict(name="Banner and bunting license",
   lead="For promotions, openings and events. We check where your banners may go and apply for the license before you print.",
   wa="Hi Toh’s Sign, I’d like help with a banner license. The location and dates are: ",
   sections=[
    ("glance", None, [("p", ["Banners for a short promotion generally need a license too. Temporary advertising is also regulated by the council."]),
      ("rows", [("Issued by", "Your local council"), ("Covers", "Banners, buntings and giant banners")])]),
    ("who", None, [("ticks", ["You’re running a promotion and need banners or bunting", "You want a temporary banner or other short-term display"])]),
    ("handle", None, [("ticks", ["Checking the design, wording, size and position against council requirements", "Advising on changes", "Submitting the application and following up"])]),
    ("send", "What to send us first", [("ticks", ["The banner design", "Where and when it will be displayed"])]),
    ("know", None, [("ticks", ["Banners may only go where the council allows them, so check the location before you print."])]),
   ]),
  zh=dict(name="横幅与布条执照",
   lead="适用于促销、开张及活动。在您印制之前，我们先确认横幅可以挂在哪里，并申请执照。",
   wa="您好 Toh’s Sign，我想申请横幅执照。地点和日期是：",
   sections=[
    ("glance", None, [("p", ["短期促销的横幅一般也需要执照。临时广告同样受市政局管制。"]),
      ("rows", [("审批机构", "所属市政局"), ("涵盖范围", "横幅、布条（bunting）及巨型横幅")])]),
    ("who", None, [("ticks", ["您在做促销，需要横幅或布条", "悬挂临时横幅或其他短期展示"])]),
    ("handle", None, [("ticks", ["按市政局的要求检查设计、文字、尺寸和位置", "建议修改", "提交申请并跟进"])]),
    ("send", "请先提供给我们", [("ticks", ["横幅设计", "悬挂的地点和日期"])]),
    ("know", None, [("ticks", ["横幅只能挂在市政局允许的地方，印制之前请先确认位置。"])]),
   ])),

 # ------------------------------------------------------------------ Building works
 dict(id="service-engineering", art="engineering",
  en=dict(name="Building plan approval",
   lead="For new buildings, extensions, extra floors and changes of use. We prepare the plans, submit them to the council and follow up on its comments.",
   wa="Hi Toh’s Sign, I’d like help with building plan approval. The premises and the planned works are: ",
   sections=[
    ("glance", None, [
      ("p", ["Building, altering or changing the use of premises generally needs the council’s written approval first."]),
      ("rows", [("Issued by", "The building department of your local council"),
                ("Also involved", "Bomba, the council’s planning department and the land office, depending on the works"), ("At the end", "Certificate of Completion and Compliance (CCC), issued by your architect or engineer")])]),
    ("who", None, [("ticks", ["You are putting up a building, or altering an existing one", "You add foundations, an extra storey, a mezzanine floor, or a new or larger roof", "You want to use the building for a different purpose", "Previous owners made unapproved changes, and now your license is stuck"])]),
    ("handle", None, [("ticks", ["Plans for extensions, mezzanine floors, partitions, awnings, ramps and exhaust fans", "Houses, shop units and factory units", "Layout and submission plans for a license application", "Submitting the drawings, and following up on comments and amendments", "Connecting the approval to your license application"])]),
    ("docs", None, [("docs", [
      ("What you provide", ["Copy of the land title, or the sale and purchase agreement", "Tenancy agreement and the owner’s consent letter, if you are a tenant", "Company registration details of the owner and the tenant", "Latest assessment tax bill",
                            "Current photos of the building, inside and outside", "Copy of the building’s CF or CCC", "Consent from the building management, for strata property"]),
      ("What your architect or engineer prepares", ["Building plans", "Structural plans and calculations", "Application form and cover letter", "Fire safety and planning submissions, where the works need them"])])]),
    ("steps", None, [("steps", [
      ("Check whether approval is needed", "Some minor changes may not need it, but structural or layout changes usually do."),
      ("Appoint a qualified person", "Plans must be submitted by a qualified person, such as a professional architect or engineer."),
      ("Prepare the drawings", "You supply the ownership, tenancy and company papers. The plans are drawn up and certified."),
      ("Submit to the council", "The plans go to the local council, and to other agencies where needed."),
      ("Answer the council’s comments", "If the council asks for changes, the plans are amended and resubmitted."),
      ("Start work", "Work starts only after approval, and must follow the approved plans."),
      ("Finish and certify", "Once the building is complete and safe, your architect or engineer issues the CCC. Don’t occupy it before then.")])]),
    ("know", None, [("ticks", ["For works inside an existing shop, office or house, see [[license-renovation]].", "Mezzanines and extensions often cause licensing problems, so check before you add one.",
      "Changing the layout can affect an existing license, and unapproved works can block one later.", "Building without approval can bring a fine, and you may have to undo the work."])]),
   ]),
  zh=dict(name="建筑图审批",
   lead="适用于新建筑、扩建、加层及更改用途。我们准备图纸、提交给市政局，并跟进其意见。",
   wa="您好 Toh’s Sign，我想申请建筑图审批。场所和工程内容是：",
   sections=[
    ("glance", None, [
      ("p", ["兴建、更改建筑物或改变用途，一般都必须先取得市政局的书面批准。"]),
      ("rows", [("审批机构", "所属市政局的建筑部门"), ("其他相关部门", "视工程而定：消防局（Bomba）、市政局规划部门、土地局"),
                ("完工时", "由您的建筑师或工程师签发完工与合规证书（CCC）")])]),
    ("who", None, [("ticks", ["兴建建筑物，或更改现有建筑物", "增建地基、加建楼层或夹层，或新建、扩大屋顶", "把建筑物改作其他用途", "前业主做了未经批准的改动，导致您的执照卡住"])]),
    ("handle", None, [("ticks", ["扩建、夹层、隔间、遮阳篷、斜坡及排风扇的图纸", "住宅、店铺单位及工厂单位", "执照申请所需的格局图和申请图则", "提交图纸，并跟进意见和修改", "把批准衔接到您的执照申请"])]),
    ("docs", None, [("docs", [
      ("由您提供", ["地契副本，或买卖合约", "如果您是租户：租约及业主同意书", "业主及租户的公司注册资料", "最新的门牌税单", "建筑物内外的近照", "建筑物的 CF 或 CCC 副本", "分层产业：管理层的同意书"]),
      ("由建筑师或工程师准备", ["建筑图", "结构图及结构计算书", "申请表格及申请函", "如工程需要：消防及规划呈交文件"])])]),
    ("steps", None, [("steps", [
      ("确认是否需要批准", "有些小改动可能不需要，但结构或格局改动通常需要。"), ("委任合格人士", "图纸必须由合格人士呈交，例如专业建筑师或工程师。"),
      ("准备图纸", "您提供产权、租约及公司文件；图纸由合格人士绘制并认证。"), ("呈交市政局", "图纸呈交地方政府，并按需要呈交其他部门。"),
      ("回应市政局意见", "如市政局要求修改，须修改图纸并重新呈交。"), ("动工", "获批后才可动工，并须按获批图纸施工。"),
      ("完工与认证", "工程完成并且安全后，由建筑师或工程师签发 CCC。取得 CCC 前请勿使用。")])]),
    ("know", None, [("ticks", ["如属现有店面、办公室或住宅内部的工程，请参阅[[license-renovation]]。", "夹层和扩建常常引起执照问题，加建之前先检查。",
      "更改格局可能影响现有执照，未经批准的工程日后也可能卡住执照。", "未经批准施工可能被罚款，也可能须把工程还原。"])]),
   ])),

 dict(id="license-structural-drawings", art="w-docs",
  en=dict(name="Structural drawings for signs",
   lead="Large signboards, billboards and LED screens may need drawings that show the structure is safe. We prepare them and handle the submission.",
   wa="Hi Toh’s Sign, I need structural drawings for a sign. The sign type and size are: ",
   sections=[
    ("glance", None, [("p", ["Larger or elevated signs, and LED screens, may need structural drawings before the council issues the advertisement license."]),
      ("rows", [("Prepared by", "A qualified or registered engineer, who certifies the structure plans"), ("Submitted to", "Your local council. The building and planning departments may be involved")])]),
    ("who", None, [("ticks", ["The council has asked for drawings for your signboard or LED screen", "You are putting up a billboard or other advertisement structure", "Your sign is large, or fixed high on the building"])]),
    ("handle", None, [("ticks", ["Structural drawings for signboards, billboards and LED screens", "Endorsement by qualified professionals where the council requires it", "Submission, comments and amendments", "The license application that follows: [[service-advertisement]], [[license-led-screen]] or [[license-billboard]]"])]),
    ("know", None, [("ticks", ["Billboards usually need full structural plans and calculations by a registered engineer."])]),
   ]),
  zh=dict(name="招牌结构图",
   lead="大型招牌、广告牌和 LED 屏幕可能需要图纸证明结构安全。我们准备图纸并处理提交。",
   wa="您好 Toh’s Sign，我需要招牌结构图。招牌类型和尺寸是：",
   sections=[
    ("glance", None, [("p", ["较大或位于高处的招牌，以及 LED 屏幕，可能须先有结构图，市政局才会发出广告执照。"]),
      ("rows", [("由谁准备", "由合格或注册工程师认证结构图"), ("提交给", "所属市政局，并可能涉及建筑及规划部门")])]),
    ("who", None, [("ticks", ["市政局要求您提交招牌或 LED 屏幕的图纸", "安装广告牌或其他广告结构", "您的招牌较大，或安装在建筑物高处"])]),
    ("handle", None, [("ticks", ["招牌、广告牌和 LED 屏幕的结构图", "市政局要求时，由合格专业人士签署认可", "提交、跟进意见和修改", "随后的执照申请：[[service-advertisement]]、[[license-led-screen]]或[[license-billboard]]"])]),
    ("know", None, [("ticks", ["广告牌通常需要由注册工程师准备的完整结构图及计算书。"])]),
   ])),

 dict(id="license-land-conversion", art="l-land",
  en=dict(name="Land title conversion",
   lead="When the land title doesn’t allow the use you plan, the approved use has to be changed first. We prepare the application and follow it up.",
   wa="Hi Toh’s Sign, I’d like help with land title conversion. The land is at: ",
   sections=[
    ("glance", None, [("p", ["Land title conversion is an application to change the approved use of land, for example agricultural to commercial or industrial."]),
      ("rows", [("Decided by", "The State Authority, through the land office"), ("Applied for by", "The land owner")])]),
    ("who", None, [("ticks", ["You want to change the land use of your property", "Your land title doesn’t allow the use you are planning"])]),
    ("know", None, [("ticks", ["The process depends on the state.", "Building works on the land need their own approval. See [[service-engineering]]."])]),
   ]),
  zh=dict(name="地契用途转换",
   lead="如果地契不允许您计划的用途，必须先更改批准用途。我们准备申请并跟进。",
   wa="您好 Toh’s Sign，我想办理地契用途转换。土地位于：",
   sections=[
    ("glance", None, [("p", ["地契转换就是申请更改土地的批准用途，例如从农业改为商业或工业。"]),
      ("rows", [("决定机构", "州政府，通过土地局办理"), ("申请人", "土地业主")])]),
    ("who", None, [("ticks", ["您想更改房产的土地用途", "地契用途与您的计划不符"])]),
    ("know", None, [("ticks", ["程序视州属而定。", "土地上的建筑工程须另外申请批准，请参阅[[service-engineering]]。"])]),
   ])),

 # ------------------------------------------------------------------ Animals: DVS (Animal Welfare Act 2015, and the department's licensing portal)
 dict(id="license-dvs", art="l-pet",
  en=dict(name="DVS license (animals and pets)",
   lead="For pet shops, pet boarding, stables and animal shelters. The Department of Veterinary Services (DVS) licenses these activities to protect the animals. We prepare your application and follow it through.",
   wa="Hi Toh’s Sign, I’d like help with a DVS license. My activity and premises address are: ",
   docs_lead="The list depends on the activity and the animals you keep. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [("p", ["A business that sells, boards or shelters animals usually needs a license from DVS under the Animal Welfare Act 2015. It is separate from the license your council issues for the premises."]),
      ("rows", [("Issued by", "The Department of Veterinary Services (DVS)"), ("Applied for", "Online, in DVS’s own system"), ("Also needed", "A [[service-business]] from your local council"), ("Transferable", "No. The license is issued to the applicant")])]),
    ("who", None, [("ticks", ["Pet shops that sell live animals kept in cages", "Paid boarding or care for pets, such as a pet hotel", "Stables, and premises that offer horse riding", "Shelters and other places that keep stray, rescued or surrendered animals"])]),
    ("handle", None, [("ticks", ["Checking whether your activity needs the license", "Preparing the floor plan, photos and cage measurements", "Filling in the application with you and submitting it", "Answering questions from DVS", "Reminding you before the license is due for renewal"])]),
    ("docs", None, [("docs", [("About you and your business", ["Copy of the applicant’s IC", "SSM registration documents", "Your council business license, if you have it"]),
      ("About the premises", ["Floor plan", "Photos of the premises and its facilities", "Photos of the cages, with their measurements"]),
      ("About the animals", ["The types of animals, and how many of each", "How you feed them, clean the cages and check their health", "The name of the veterinarian you refer to"])])]),
    ("steps", None, [("steps", [("Free consultation", "Tell us what you do with the animals, and where."), ("Prepare the documents", "We put together the plan, the photos and the details of the animals."), ("Register and apply", "You need an account in DVS’s online system. We complete the application with you."), ("Answer DVS", "DVS may ask for more documents or changes to the form."), ("Payment and license", "Once it is approved, the official fee is paid and the license is issued.")])]),
    ("know", None, [("ticks", ["The license has to be displayed at the premises.", "DVS officers may visit from time to time to check that the conditions are being followed.", "Apply for renewal well before the license expires.", "Importing animals needs its own permit. See [[license-maqis]].", "Importing frozen or chilled meat is a different approval. See [[license-dvs-meat]]."])]),
   ]),
  zh=dict(name="DVS 执照（动物与宠物）",
   lead="适用于宠物店、宠物寄宿、马房和动物收容所。兽医服务局（DVS）为保障动物福利，对这些活动发出执照。我们为您准备申请并全程跟进。",
   wa="您好 Toh’s Sign，我想申请 DVS 执照。我的业务和场所地址是：",
   docs_lead="清单取决于业务性质和饲养的动物。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [("p", ["售卖、寄养或收容动物的业务，通常须根据《2015年动物福利法令》向 DVS 申请执照。这与市政局发出的场所执照是分开的。"]),
      ("rows", [("审批机构", "兽医服务局（DVS）"), ("申请方式", "在 DVS 的网上系统申请"), ("还需要", "所属市政局的[[service-business]]"), ("可否转让", "不可以，执照只发给申请人")])]),
    ("who", None, [("ticks", ["售卖笼养活体动物的宠物店", "收费的宠物寄宿或照顾，例如宠物酒店", "马房，以及提供骑马服务的场所", "收容流浪、获救或弃养动物的收容所及其他场所"])]),
    ("handle", None, [("ticks", ["确认您的业务是否需要此执照", "准备平面图、照片和笼子尺寸", "和您一起填写并提交申请", "回应 DVS 的提问", "执照到期前提醒您续期"])]),
    ("docs", None, [("docs", [("您与企业的资料", ["申请人身份证副本", "SSM 注册文件", "市政局营业执照（如有）"]),
      ("场所资料", ["平面图", "场所及设施的照片", "笼子的照片及尺寸"]),
      ("动物资料", ["动物的种类及各类数量", "喂食、清洁笼子和检查健康的方式", "您所咨询的兽医姓名"])])]),
    ("steps", None, [("steps", [("免费咨询", "告诉我们您的业务涉及哪些动物，以及场所地点。"), ("准备文件", "我们整理平面图、照片和动物资料。"), ("注册并申请", "您需要在 DVS 的网上系统开设账户，我们和您一起完成申请。"), ("回应 DVS", "DVS 可能要求补交文件或修改表格。"), ("付款与领取执照", "获批并缴付官方费用后，即可领取执照。")])]),
    ("know", None, [("ticks", ["执照须在场所内展示。", "DVS 官员可能不时到场，检查是否遵守执照条件。", "请在执照到期之前尽早申请续期。", "进口动物需要另外的准证，请参阅[[license-maqis]]。", "进口冷冻或冷藏肉类属于另一项批准，请参阅[[license-dvs-meat]]。"])]),
   ])),

 # ------------------------------------------------------------------ Frozen meat: DVS import approval, then a MAQIS permit for each shipment
 dict(id="license-dvs-meat", art="l-meat",
  en=dict(name="DVS import license (frozen meat)",
   lead="For businesses that import frozen or chilled meat. The Department of Veterinary Services (DVS) looks at your company, your cold storage and your supplier. We prepare the application and the permits that follow.",
   wa="Hi Toh’s Sign, I’d like help importing frozen meat. The type of meat and the country are: ",
   docs_lead="The list depends on the meat and the country it comes from. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [("p", ["Importing meat usually takes two approvals. DVS approves your company to import, then MAQIS issues a permit for each shipment."]),
      ("rows", [("Import approval", "The Department of Veterinary Services (DVS)"), ("Permit for each shipment", "MAQIS, before the goods leave the exporting country"), ("Supplier", "The overseas plant must be approved by DVS. Halal approval by JAKIM is needed too, except for pork"), ("Area", "Peninsular Malaysia and Labuan. Sabah and Sarawak use their own agencies")])]),
    ("who", None, [("ticks", ["Importers of frozen or chilled beef, buffalo, mutton, lamb or goat meat", "Importers of frozen or chilled pork", "Importers of poultry, who also need an approved supplier and permits. We check which approvals apply", "Wholesalers, cold stores and food factories that want to bring in their own meat"])]),
    ("handle", None, [("ticks", ["Checking the rules for your meat and the exporting country", "Checking that your supplier’s plant is approved", "Preparing the DVS application, with your import plan and storage details", "Applying for the MAQIS permit for each shipment", "A clear list of conditions to send to your supplier"])]),
    ("docs", None, [("docs", [("Your company", ["SSM registration documents and company profile", "Import plan for the year: type of meat, quantity, country and entry point", "Your past imports, if any", "List of buyers or distributors"]),
      ("Cold storage", ["Address and photos of the storage premises", "Freezer and chiller capacity", "Refrigerated trucks, if you have them", "Rental agreement, if the cold store is rented"]),
      ("Your supplier and each shipment", ["Name, address and establishment number of the overseas plant", "Veterinary health certificate from the exporting country", "Halal certificate, for meat other than pork", "Invoice, packing list and shipping documents"])])]),
    ("steps", None, [("steps", [("Free consultation", "Tell us the type of meat, the country and where you’ll store it."), ("Check the supplier", "Meat can come only from countries and plants that Malaysia has approved."), ("Apply to DVS", "We submit your company, storage, supplier and import plan."), ("Get the permit", "Once DVS approves, we apply for the MAQIS permit before the shipment leaves."), ("Inspection at entry", "MAQIS checks the documents and the meat, and may take samples.")])]),
    ("know", None, [("ticks", ["Don’t ship before the permit is issued. Every shipment needs its own.", "Frozen meat has to stay frozen all the way, so arrange cold transport and storage early.", "Imports from a country can be stopped at short notice, for example after a disease outbreak.", "Selling or storing the meat needs a license for the premises too. See [[service-business]] and [[license-warehouse]].", "For other animal products, plants and fish, see [[license-maqis]]."])]),
   ]),
  zh=dict(name="DVS 进口执照（冷冻肉类）",
   lead="适用于进口冷冻或冷藏肉类的企业。兽医服务局（DVS）会审查您的公司、冷藏设施和供应商。我们为您准备申请，以及之后的各项准证。",
   wa="您好 Toh’s Sign，我想进口冷冻肉类。肉类种类和来源国是：",
   docs_lead="清单取决于肉类种类和来源国。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [("p", ["进口肉类通常需要两项批准：先由 DVS 批准贵公司进口，再由 MAQIS 为每批货物发出准证。"]),
      ("rows", [("进口批准", "兽医服务局（DVS）"), ("每批货物的准证", "由 MAQIS 发出，须在货物离开出口国之前取得"), ("供应商", "海外工厂须获 DVS 批准；除猪肉外，还须获 JAKIM 清真批准"), ("适用地区", "马来西亚半岛及纳闽；沙巴和砂拉越由各自的部门负责")])]),
    ("who", None, [("ticks", ["进口冷冻或冷藏牛肉、水牛肉、绵羊肉、羔羊肉或山羊肉者", "进口冷冻或冷藏猪肉者", "进口家禽肉者同样需要获批的供应商和准证，我们会确认适用哪些批准", "想自行进口肉类的批发商、冷库和食品厂"])]),
    ("handle", None, [("ticks", ["查明您的肉类和出口国适用的规定", "确认供应商的工厂是否已获批准", "准备 DVS 申请，包括进口计划和储存资料", "为每批货物申请 MAQIS 准证", "整理清楚的条件清单，供您发给供应商"])]),
    ("docs", None, [("docs", [("公司资料", ["SSM 注册文件及公司简介", "全年进口计划：肉类种类、数量、来源国和入境口岸", "过往进口记录（如有）", "买家或分销商名单"]),
      ("冷藏设施", ["储存场所的地址和照片", "冷冻库和冷藏库的容量", "冷藏货车（如有）", "租赁合约（如租用冷库）"]),
      ("供应商及每批货物", ["海外工厂的名称、地址和注册编号", "出口国发出的兽医卫生证书", "清真证书（猪肉除外）", "发票、装箱单和运输文件"])])]),
    ("steps", None, [("steps", [("免费咨询", "告诉我们肉类种类、来源国和储存地点。"), ("确认供应商", "只能从马来西亚批准的国家和工厂进口肉类。"), ("向 DVS 申请", "我们提交公司、储存、供应商和进口计划等资料。"), ("取得准证", "DVS 批准后，我们在货物启运前申请 MAQIS 准证。"), ("入境检查", "MAQIS 检查文件和肉类，并可能抽取样本。")])]),
    ("know", None, [("ticks", ["准证发出之前请勿装运，每批货物都需要各自的准证。", "冷冻肉类必须全程保持冷冻，请及早安排冷藏运输和储存。", "某个国家的进口可能临时被暂停，例如当地爆发疫病之后。", "售卖或储存肉类的场所也需要执照，请参阅[[service-business]]和[[license-warehouse]]。", "其他动物产品、植物和鱼类，请参阅[[license-maqis]]。"])]),
   ])),

 # ------------------------------------------------------------------ FoSIM (food imports)
 dict(id="license-fosim", art="l-fosim",
  en=dict(name="FoSIM registration (food imports)",
   lead="For businesses that import food or drinks to sell. Imported food is cleared through FoSIM, the Ministry of Health’s online system. We register you and get your papers ready before the goods arrive.",
   wa="Hi Toh’s Sign, I’d like help with FoSIM. The food I import and the country are: ",
   docs_lead="The list depends on the food and the country it comes from. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [("p", ["FoSIM links the Ministry of Health with customs. It decides how closely each shipment is checked, from automatic release to holding the goods for a laboratory test."]),
      ("rows", [("Full name", "Food Safety Information System of Malaysia"), ("Run by", "The Ministry of Health"), ("Who registers", "Importers and their forwarding agents"), ("Also used for", "Registering food premises. See [[license-mesti]]")])]),
    ("who", None, [("ticks", ["Importers of packaged or processed food and drinks", "Importers of food ingredients", "Restaurants, shops and online sellers that bring in their own food products", "Forwarding agents that clear food shipments"])]),
    ("handle", None, [("ticks", ["Registering your company in FoSIM", "Checking which documents your food needs", "Checking the label against Malaysian food rules", "Working with your forwarding agent on each shipment", "Following up when a shipment is held or sampled"])]),
    ("docs", None, [("docs", [("To register", ["SSM registration documents", "Company contact details", "Details of the person in charge", "Your forwarding agent’s details, if you use one"]),
      ("For the food", ["Product name, ingredients and label", "Name and address of the manufacturer", "Invoice, packing list and shipping documents"]),
      ("For some foods", ["Original health certificate from the exporting country", "Certificate of analysis", "License or permit from another agency"])])]),
    ("steps", None, [("steps", [("Check the product", "We confirm that it counts as food, and which documents it needs."), ("Register in FoSIM", "Your company and your forwarding agent each need to be registered."), ("Declare the shipment", "The customs declaration is linked to FoSIM."), ("Checks at entry", "The system sets the level of checking. Officers may inspect the goods or take samples."), ("Release", "The goods are released once the checks are cleared.")])]),
    ("know", None, [("ticks", ["Food that fails the rules can be refused entry, sent back or destroyed, so check before you order.", "The label has to follow Malaysian food rules, not only those of the country it comes from.", "Meat, fish, fresh fruit and vegetables may need a permit first. See [[license-maqis]] and [[license-dvs-meat]].", "Health supplements may come under the medicines regulator, NPRA, instead. We check for you."])]),
   ]),
  zh=dict(name="FoSIM 登记（食品进口）",
   lead="适用于进口食品或饮料来售卖的企业。进口食品须通过卫生部的网上系统 FoSIM 放行。我们为您登记，并在货物抵达前备妥文件。",
   wa="您好 Toh’s Sign，我想咨询 FoSIM。我进口的食品和来源国是：",
   docs_lead="清单取决于食品和来源国。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [("p", ["FoSIM 连接卫生部与海关，并决定每批货物的检查程度：从自动放行，到扣留货物等待化验结果。"]),
      ("rows", [("全称", "马来西亚食品安全资讯系统（Food Safety Information System of Malaysia）"), ("管理机构", "卫生部"), ("谁须登记", "进口商及其货运代理"), ("其他用途", "食品场所登记，请参阅[[license-mesti]]")])]),
    ("who", None, [("ticks", ["进口包装或加工食品及饮料者", "进口食品原料者", "自行进口食品的餐厅、商店和网店", "为食品货物办理清关的货运代理"])]),
    ("handle", None, [("ticks", ["为贵公司在 FoSIM 登记", "查明您的食品需要哪些文件", "按马来西亚食品规定检查标签", "每批货物与您的货运代理配合", "货物被扣留或抽样时跟进"])]),
    ("docs", None, [("docs", [("登记所需", ["SSM 注册文件", "公司联络资料", "负责人资料", "货运代理资料（如有）"]),
      ("食品资料", ["产品名称、成分和标签", "制造商的名称和地址", "发票、装箱单和运输文件"]),
      ("部分食品", ["出口国发出的卫生证书正本", "化验分析证书", "其他部门发出的执照或准证"])])]),
    ("steps", None, [("steps", [("确认产品", "我们确认它是否属于食品，以及需要哪些文件。"), ("在 FoSIM 登记", "贵公司和货运代理都须登记。"), ("申报货物", "海关申报与 FoSIM 相连。"), ("入境检查", "系统决定检查程度，官员可能检查货物或抽取样本。"), ("放行", "通过检查后，货物即可放行。")])]),
    ("know", None, [("ticks", ["不符合规定的食品可能被拒绝入境、退运或销毁，订货之前请先查明。", "标签必须符合马来西亚的食品规定，而不只是来源国的规定。", "肉类、鱼类和新鲜蔬果可能须先取得准证，请参阅[[license-maqis]]和[[license-dvs-meat]]。", "保健品可能由药剂监管机构 NPRA 负责，我们会为您确认。"])]),
   ])),

 # ------------------------------------------------------------------ Everything else
 dict(id="service-compliance", art="other",
  en=dict(name="Other approvals and certifications",
   lead="Approvals that don’t have a page of their own yet, from rubber and timber to electrical goods and medical devices. Tell us your product and we’ll map out which agencies apply.",
   wa="Hi Toh’s Sign, I’d like help with regulatory approvals. My business type is: ",
   sections=[
    ("handle", None, [("rows", [
      ("Foreign ownership", "[[license-wrt]]"),
      ("Ministries and investment", "MITI, MIDA, MOF, MOTAC"), ("Health and food", "Ministry of Health, NPRA, food handling certificate"), ("Certifications", "[[license-halal]], [[license-haccp]], [[license-gmp]], [[license-mesti]]"),
      ("Import, export and customs", "[[license-import-export]], [[license-maqis]], LMW, RMK, HS code, duty-free"), ("Environment and safety", "DOE, DOSH, fire extinguisher, pest control"),
      ("Industry boards", "MPOB, MTIB, LGM (rubber), MDA, SIRIM, ST"), ("Utilities and construction", "TNB, Air Selangor, CIDB"), ("Others", "Home Ministry printing license, signboard wording (DBP)")])]),
    ("who", None, [("ticks", ["You import or export products and need permits or HS code classification", "You manufacture food, cosmetics, medical devices or electrical products", "You’re applying for government tenders or investment incentives"])]),
    ("we", "What we do for you", [("ticks", ["Identify which agencies apply", "Prepare the applications and documentation", "Submit and follow up", "Keep track of renewals"])]),
    ("know", None, [("ticks", ["One product can involve several agencies. Find out all of them before you launch or import.", "Some certifications depend on your premises and process, not only on paperwork.", "Start early if a buyer or tender has a deadline."])]),
   ]),
  zh=dict(name="其他审批与认证",
   lead="尚未有独立页面的审批，涵盖橡胶、木材、电器及医疗器材等。告诉我们您的产品，我们为您列出涉及的部门。",
   wa="您好 Toh’s Sign，我想咨询监管审批与认证。我的业务类型是：",
   sections=[
    ("handle", None, [("rows", [
      ("外资企业", "[[license-wrt]]"), ("部门与投资", "MITI、MIDA、MOF、MOTAC"), ("卫生与食品", "卫生部、NPRA、食品处理证书"), ("认证", "[[license-halal]]、[[license-haccp]]、[[license-gmp]]、[[license-mesti]]"),
      ("进出口与关税", "[[license-import-export]]、[[license-maqis]]、LMW、RMK、HS 编码、免税"), ("环境与安全", "DOE、DOSH、灭火器、虫害防治"), ("行业局", "MPOB、MTIB、LGM（橡胶）、MDA、SIRIM、ST"),
      ("公用事业与建筑", "TNB、Air Selangor、CIDB"), ("其他", "内政部印刷执照、招牌文字审核（DBP）")])]),
    ("who", None, [("ticks", ["您进口或出口产品，需要准证或 HS 编码分类", "您生产食品、化妆品、医疗器材或电器产品", "您要申请政府招标或投资奖励"])]),
    ("we", "我们为您做什么", [("ticks", ["确定涉及哪些部门", "准备申请和文件", "提交并跟进", "跟踪更新日期"])]),
    ("know", None, [("ticks", ["一种产品可能涉及多个部门。在推出或进口之前，先弄清楚所有相关部门。", "有些认证取决于您的场所和流程，不只是文件。", "如果买家或招标有截止日期，请尽早开始。"])]),
   ])),
]
PAGES += APPROVALS

# ---------------------------------------------------------------------------------------------------------------
# Additions to the pages kept in licenses_content.py: glance rows, and facts that came from the old broad pages.
# "rows" go into At a glance; "new" is a list of sections placed before "know" (or at the end).
EXTRA = {
 "factory": dict(
  en=dict(name="Factory license", rows=[("Issued by", "Your local council"), ("Also involved", "Bomba, the Department of Environment, DOSH and MIDA, depending on your operation")],
    new=[("docs", None, [("docs", [(None, ["SSM registration documents", "Tenancy agreement, or proof of ownership", "Photos of the premises, inside and outside", "Colour design of the signboard", "Approval for any renovation or extension", "Support letters from other departments, where your activity needs them"])])]),
         ("know", None, [("ticks", ["Not every unit may be used as a factory, so check the address before you sign.", "Larger manufacturers also need a license from MIDA. See [[guide-mida-manufacturing-licence]].", "Boilers, lifts and emissions have their own rules. See [[guide-dosh-cf-pressure-plant]], [[guide-dosh-cf-lifting]] and [[guide-doe-environmental]]."])])]),
  zh=dict(name="工厂执照", rows=[("审批机构", "所属市政局"), ("其他相关部门", "视营运而定：消防局（Bomba）、环境局、DOSH 及 MIDA")],
    new=[("docs", None, [("docs", [(None, ["SSM 注册文件", "租约或产权证明", "场所内外的照片", "彩色招牌设计图", "装修或扩建的批准文件", "其他部门的支持信（如您的业务需要）"])])]),
         ("know", None, [("ticks", ["并非每个单位都可用作工厂，签约之前请先查地址。", "规模较大的制造商还需要 MIDA 的执照，请参阅[[guide-mida-manufacturing-licence]]。", "锅炉、起重设备和排放各有规定，请参阅[[guide-dosh-cf-pressure-plant]]、[[guide-dosh-cf-lifting]]及[[guide-doe-environmental]]。"])])])),
 "warehouse": dict(
  en=dict(name="Warehouse license", rows=[("Issued by", "Your local council"), ("Often applied for with", "[[service-advertisement]]")]),
  zh=dict(name="仓库执照", rows=[("审批机构", "所属市政局"), ("通常一并申请", "[[service-advertisement]]")])),
 "hotel": dict(
  en=dict(name="Hotel license (MOTAC)", rows=[("Issued by", "Your local council"), ("Register with", "MOTAC, the tourism ministry"), ("Also involved", "Bomba, and the council’s planning and building departments")]),
  zh=dict(name="酒店执照（MOTAC）", rows=[("审批机构", "所属市政局"), ("登记机构", "旅游部（MOTAC）"), ("其他相关部门", "消防局（Bomba），以及市政局的规划和建筑部门")])),
 "fire-safety": dict(
  en=dict(name="Fire safety inspection (Bomba)", rows=[("Checked by", "The Fire and Rescue Department (Bomba)"), ("Often needed for", "[[service-business]], and other licenses for the premises")]),
  zh=dict(name="消防检查（Bomba）", rows=[("检查单位", "消防与拯救局（Bomba）"), ("通常用于", "[[service-business]]及场所的其他执照")])),
 "billboard": dict(
  en=dict(name="Billboard and pylon sign", rows=[("Issued by", "Your local council"), ("Also involved", "An engineer, Dewan Bahasa dan Pustaka (DBP) and, for some locations, other departments")],
    new=[("docs", None, [("docs", [
      (None, ["SSM registration documents", "Copy of the applicant’s IC or passport", "Colour design of the sign, with measurements", "Location plan", "Consent letter or rental agreement for the site", "Structure plan certified by a registered engineer", "Public liability insurance, where required"])])])]),
  zh=dict(name="广告牌与立柱招牌", rows=[("审批机构", "所属市政局"), ("其他相关部门", "工程师、国家语文出版局（DBP）；部分地点还涉及其他部门")],
    new=[("docs", None, [("docs", [
      (None, ["SSM 注册文件", "申请人身份证或护照副本", "附尺寸的彩色招牌设计图", "位置图", "场地的同意书或租约", "经注册工程师认证的结构图", "公共责任保险（如规定需要）"])])])])),
 "renovation": dict(
  en=dict(name="Renovation plan approval", rows=[("Approved by", "Your local council"), ("Also involved", "The owner or building management and, for some works, Bomba")],
    new=[("who", None, [("ticks", ["You want to renovate a shop, office or house", "Your new layout adds partitions, or changes the structure", "You are adding an awning, a mezzanine or another fixed structure"])])],
    know=["For new buildings and extensions, see [[service-engineering]]."]),
  zh=dict(name="装修图则审批", rows=[("审批机构", "所属市政局"), ("其他相关单位", "业主或大厦管理层；部分工程还涉及消防局（Bomba）")],
    new=[("who", None, [("ticks", ["您想装修店面、办公室或住宅", "新布局会加隔间，或更改结构", "您要加建遮阳棚、夹层或其他固定结构"])])],
    know=["新建筑和扩建工程，请参阅[[service-engineering]]。"])),
 "road-closure": dict(
  en=dict(name="Road closure and road use permit", rows=[("Issued by", "Your local council, or the authority in charge of the road"), ("Also involved", "The police or other agencies, depending on the road and the traffic")]),
  zh=dict(name="封路与道路使用准证", rows=[("审批机构", "所属市政局，或负责该道路的机构"), ("其他相关部门", "视道路和交通情况而定，可能涉及警方或其他机构")])),
 "cidb": dict(
  en=dict(name="CIDB contractor registration", docs_lead="The list depends on your grade. We confirm yours in the free consultation.", rows=[("Registered with", "CIDB, the Construction Industry Development Board"), ("Grades", "G1 to G7, by the size of project you may take on"), ("Valid for", "A limited period, then renewed")]),
  zh=dict(name="CIDB 承包商注册", docs_lead="清单取决于您的等级。我们会在免费咨询时确认。", rows=[("注册机构", "CIDB（建筑工业发展局）"), ("等级", "G1 至 G7，决定可承接的工程规模"), ("有效期", "有一定期限，之后须续期")])),
 "cosmetic": dict(
  en=dict(name="Cosmetic notification (NPRA)", rows=[("Notified to", "NPRA, online"), ("Submitted by", "A company in Malaysia")]),
  zh=dict(name="化妆品备案（NPRA）", rows=[("备案机构", "NPRA，网上提交"), ("提交人", "在马来西亚的公司")])),
}

# Short names for the menu, the directory and page titles of the industry pages (the full wording stays in guides_content.py).
GUIDE_NAMES = {
 "mida-manufacturing-licence": ("MIDA Manufacturing Licence and ICA10", "MIDA 制造执照与 ICA10 豁免信"),
 "certificate-of-origin": ("Certificate of Origin (MITI)", "原产地证明（MITI）"),
 "dosh-workplace": ("DOSH workplace notification (MyKKP)", "DOSH 职场责任与 MyKKP 通报"),
 "dosh-cf-pressure-plant": ("DOSH certificate: boilers and pressure vessels", "DOSH 合格证书：锅炉与压力容器"),
 "dosh-cf-lifting": ("DOSH certificate: lifts and cranes", "DOSH 合格证书：电梯与起重机"),
 "doe-environmental": ("DOE notification and approvals", "DOE 书面通知与环境审批"),
}
