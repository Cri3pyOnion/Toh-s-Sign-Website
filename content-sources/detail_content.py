"""Wording for the license pages that used to share one broad page, now one page per license (English and Chinese).
Built from the firm's service text, its knowledge base and the checked council details (verify_*.md). No fees or prices.

Each page: id (file name), art, en/zh with name, lead, wa and sections.
A section is (id, heading, [(kind, items), ...]); heading None takes the standard heading for that id.
Kinds: p, ticks, steps [(title, text)], rows [(label, text)], fine (figure, text), docs [(group, [items])], faq [(q, a)], h3.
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
      ("rows", [("Malay name", "Lesen Premis Perniagaan. With the signboard included it is a composite license, Lesen Komposit"),
                ("Issued by", "The licensing department of your local council, such as DBKL, MBPJ, MBSA or MBSJ"),
                ("Also involved", "SSM, Dewan Bahasa dan Pustaka (signboard wording), the council’s planning and building departments and, for some trades, Bomba or the Department of Environment")]),
      ("fine", ("RM2,000", "In Kuala Lumpur, running a business from premises without a license can bring a fine of up to RM2,000, up to one year in jail, or both, plus up to RM200 a day if it continues after conviction."))]),
    ("who", None, [("ticks", ["Before you start trading", "When you open another outlet or move to a new address", "When you add a new business activity", "When the company name, ownership or signboard changes",
                              "Every time the license is due for renewal. In Kuala Lumpur, apply within the 60 days before it expires"])]),
    ("handle", None, [("ticks", ["New licenses for shop units, offices and stores", "Renewals, with a reminder when it’s time", "Amendments: change of business activity, owner or premises details", "Checking the premises before you commit to it",
                                 "Preparing the application, submitting it to the council and following up with officers", "Coordinating inspections and other required approvals",
                                 "Applications that were rejected, are stuck, or that you started yourself"])]),
    ("docs", None, [("docs", [
      ("About you and your business", ["Copy of the IC (or passport) of the owner or directors", "SSM registration documents showing the business and its owners or directors", "Passport-size photo of the applicant (Shah Alam and Subang Jaya)"]),
      ("About the premises", ["Colour photos of the premises, outside and inside. DBKL asks for two of each, 4R size", "Tenancy agreement, or proof of ownership (Selangor councils)", "Floor plan with measurements (Selangor councils)",
                             "Location plan, and the building’s CF or CCC (Shah Alam and Subang Jaya)", "Latest assessment tax bill and receipt (Shah Alam)", "Approval for any partitions, awnings or renovations (Petaling Jaya, Shah Alam and Subang Jaya)"]),
      ("About your signboard", ["Colour signboard design with measurements, verified by Dewan Bahasa dan Pustaka", "Photo of where the signboard will go"]),
      ("Only for some trades", ["Approval from the agency for your trade, such as a clinic, tuition centre, nursery or money changer", "Development Order in Kuala Lumpur, for lot land, detached buildings or a change of use"])])]),
    ("steps", None, [("steps", [
      ("Check the premises", "Confirm which council the address falls under, and that the building may be used for your activity."),
      ("Gather the documents", "Collect the items above, including any letter your trade needs, before applying."),
      ("Submit the application", "DBKL and MBPJ take applications online through their eLesen systems. The premises and signboard go in together."),
      ("The council checks the file", "Incomplete applications are sent back. An acknowledgement slip lets you track the case, but it is not a license."),
      ("Inspection and decision", "The council may inspect the premises. A committee then approves, rejects or defers the application."),
      ("Pay and display", "Once approved, pay the license fee and display the license at the premises at all times."),
      ("Renew on time", "We keep track of your renewal date and remind you.")])]),
    ("know", None, [
      ("ticks", ["Check the address before signing the tenancy.",
                 "Don’t renovate first. Some layout changes need approval before a license can be issued.",
                 "A license usually doesn’t transfer to you from the previous tenant. In Kuala Lumpur it is also tied to one address and can’t be moved with you.",
                 "A license covers only the activities printed on it. In Kuala Lumpur, running another activity at the premises is an offence.",
                 "DBKL’s stated reasons for refusal include unapproved renovations, fire-safety shortfalls and noise. It helps to sort these out first. See [[license-fire-safety]].",
                 "Selling alcohol, public entertainment and signboards need their own licenses. A business license alone doesn’t cover them."])]),
   ]),
  zh=dict(name="营业场所执照",
   lead="适用于店铺、办公室和商店。我们代您向所属市政局申请、跟进官员，并办理更新。",
   wa="您好 Toh’s Sign，我想办理营业场所执照。我的场所地址是：",
   sections=[
    ("glance", None, [
      ("rows", [("马来文名称", "Lesen Premis Perniagaan（营业场所执照）；连同招牌一起申请时称为综合执照 Lesen Komposit"),
                ("审批机构", "所属市政局的执照部门，例如 DBKL、MBPJ、MBSA 或 MBSJ"),
                ("其他相关部门", "SSM、国家语文出版局（招牌文字）、市政局的规划与建筑部门；部分行业还涉及消防局（Bomba）或环境局")]),
      ("fine", ("RM2,000", "在吉隆坡，无执照经营场所，一经定罪可罚款最高 RM2,000、监禁最长一年，或两者兼施；定罪后仍继续违规，每天可另罚最高 RM200。"))]),
    ("who", None, [("ticks", ["在场所开始营业之前", "开设分店或搬迁到新地址时", "增加新的营业项目时", "公司名称、股权或招牌有更改时", "每次执照到期更新时。在吉隆坡，须在到期前 60 天内申请"])]),
    ("handle", None, [("ticks", ["店铺单位、办公室及商店的新执照", "执照更新，并在到期前提醒您", "执照修改：更改业务性质、业主或场所资料", "在您做决定之前，先检查场所",
                                 "准备申请、向市政局提交，并跟进官员", "协调检查及其他所需审批", "接手被拒、卡住，或您自己已开始的申请"])]),
    ("docs", None, [("docs", [
      ("业主与公司资料", ["业主或董事的身份证（或护照）副本", "SSM 注册文件，列明公司资料及业主或董事", "申请人护照型照片（莎阿南及梳邦再也）"]),
      ("场所资料", ["场所内外的彩色照片。DBKL 要求内外各两张，4R 尺寸", "租约或产权证明（雪兰莪市政局）", "附尺寸的平面图（雪兰莪市政局）", "位置图，以及建筑物的 CF 或 CCC（莎阿南及梳邦再也）",
                    "最新的门牌税单及收据（莎阿南）", "隔间、遮阳棚或装修的批准文件（八打灵再也、莎阿南及梳邦再也）"]),
      ("招牌资料", ["附尺寸的彩色招牌设计图，并经国家语文出版局审核", "招牌安装位置的照片"]),
      ("只适用于部分行业", ["所属行业的主管部门批准，例如诊所、补习中心、托儿所或货币兑换商", "吉隆坡：独立地段、独立式建筑或更改用途时，须有发展准令（Development Order）"])])]),
    ("steps", None, [("steps", [
      ("检查场所", "确认地址属于哪个市政局，以及建筑物是否可用于您的行业。"), ("准备文件", "申请前先备齐以上文件，包括行业所需的批准信。"),
      ("提交申请", "DBKL 和 MBPJ 通过 eLesen 系统接受网上申请，场所与招牌一并提交。"), ("市政局审核文件", "资料不全的申请会被退回。收件回执可用来查询进度，但并不是执照。"),
      ("检查与决定", "市政局可能到场检查，再由委员会批准、拒绝或展延申请。"), ("缴费与展示", "获批后缴付执照费，并在场所内长期展示执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")])]),
    ("know", None, [
      ("ticks", ["签租约之前先查地址。",
                 "不要先装修。有些格局改动必须先获批准，才能发出执照。",
                 "前租户的执照通常不能转给您。在吉隆坡，执照也只适用于一个地址，不能随您搬迁。",
                 "执照只涵盖所列明的营业项目。在吉隆坡，在场所内经营其他项目属于违法。",
                 "DBKL 列出的拒批原因包括未经批准的装修、消防安全不足及噪音，建议先处理好再申请。请参阅[[license-fire-safety]]。",
                 "卖酒、公众娱乐和招牌各需要自己的执照，单凭营业执照并不涵盖。"])]),
   ])),

 # ------------------------------------------------------------------ Food, drink and entertainment
 dict(id="license-liquor", art="l-bottle",
  en=dict(name="Liquor license",
   lead="For restaurants, bars and shops that sell alcohol. We prepare the application, collect every department’s support letter and follow up until the license is issued.",
   wa="Hi Toh’s Sign, I’d like help with a liquor license. My outlet is at: ",
   sections=[
    ("glance", None, [
      ("p", ["A liquor license lets premises sell alcohol, to drink there or to take away. It is granted only after several departments have each given their support, so most of the work is getting those approvals in the right order."]),
      ("rows", [("Malay name", "Lesen Minuman Keras"), ("Decided by", "The Excise Licensing Board for your area. You apply through DBKL in Kuala Lumpur, or for Klang at the District and Land Office"),
                ("Also involved", "Health department, local council, Bomba, Customs and the police"), ("Usual time", "Three to six months or longer for a new license")]),
      ("fine", ("RM50,000", "In Kuala Lumpur, selling liquor without a license can bring a fine of up to RM50,000."))]),
    ("who", None, [("ticks", ["You sell or serve alcohol in a restaurant, pub, bar or café, by retail or by wholesale", "You serve alcohol at a one-off event in Kuala Lumpur, which needs a temporary license", "The business is moving or changing hands"])]),
    ("handle", "Approvals we obtain for you", [("ticks", ["Health department approval", "Support letter from the local council", "Fire and Rescue Department (Bomba) support letter", "Royal Malaysian Customs support letter", "Police support letter, which is reviewed by three to four police departments before it is issued", "Renewals and amendments"])]),
    ("docs", None, [("docs", [
      ("For every application", ["Copy of the business license for the premises", "IC copy and passport photos of the applicant. DBKL asks for four photos", "SSM and company documents. DBKL asks for Forms 24 and 49 for companies", "Photos of the premises inside and outside, including where the liquor is sold"]),
      ("For the public notice", ["Kuala Lumpur: twelve newspaper cuttings of your application notice, and an A0 notice shown at the premises", "Klang: an 8 ft x 4 ft notice banner at the premises, with the council’s banner permit"])])]),
    ("steps", None, [("steps", [
      ("Get the business license first", "The application asks for a copy of the premises’s [[service-business]]."),
      ("Check the premises", "We confirm the outlet and its location can be licensed for alcohol. In Kuala Lumpur, liquor premises must be 100 metres from housing and must not face a school, hospital, police station or place of worship."),
      ("Publish the notice", "In Kuala Lumpur a new application is advertised in Chinese, Tamil, Malay and English newspapers and shown at the premises. In Klang it goes on a banner."),
      ("Submit the application", "It goes to DBKL’s licensing counter in Kuala Lumpur, or in Klang to the District and Land Office."),
      ("Collect the support letters", "We apply to each department and follow up on their inspections. DBKL’s applicants attend a Customs and police interview within 14 days of applying."),
      ("Wait for the decision", "The Excise Licensing Board decides, and may add conditions."),
      ("Pay, display and renew", "The license is issued once the fee is paid. DBKL’s renewals must be filed at least four weeks before expiry.")])]),
    ("know", None, [("ticks", ["Since 1 October 2021, DBKL no longer allows new liquor licenses at sundry shops, convenience stores or Chinese medicine shops. Retail is limited to supermarkets and hypermarkets.",
      "A bar without entertainment (a bar counter, but no singing or live band) is its own license category.",
      "Opening past midnight needs a separate license.",
      "The government license fee, the deposit and the newspaper notice are paid separately from our service."])]),
   ]),
  zh=dict(name="酒类执照",
   lead="适用于售卖酒类的餐厅、酒吧和商店。我们准备申请文件，取得各部门的支持信，并跟进至执照发出。",
   wa="您好 Toh’s Sign，我想申请酒类执照。我的店址是：",
   sections=[
    ("glance", None, [
      ("p", ["酒类执照让营业场所可以售卖酒类，包括堂食和外带。当局要等多个部门各自给予支持后才会批准，所以大部分工作是按顺序取得这些批准。"]),
      ("rows", [("马来文名称", "Lesen Minuman Keras"), ("决定机构", "所属地区的国产税执照局（Lembaga Pelesenan Eksais）。吉隆坡向 DBKL 申请，巴生则向县土地局申请"),
                ("其他相关部门", "卫生局、市政局、消防局（Bomba）、关税局及警方"), ("一般所需时间", "新执照三至六个月或更长时间")]),
      ("fine", ("RM50,000", "在吉隆坡，无执照售酒可罚款最高 RM50,000。"))]),
    ("who", None, [("ticks", ["在餐厅、酒馆、酒吧或咖啡馆售卖或提供酒类，或零售、批发酒类", "在吉隆坡的一次性活动中提供酒类，须申请临时执照", "生意搬迁或转手时"])]),
    ("handle", "我们为您取得的批准", [("ticks", ["卫生局批准", "市政局支持信", "消防与拯救局（Bomba）支持信", "皇家关税局支持信", "警方支持信，须经三至四个警察部门审核才会发出", "更新与修改"])]),
    ("docs", None, [("docs", [
      ("所有申请", ["场所的营业执照副本", "申请人身份证副本及护照型照片。DBKL 要求四张", "SSM 及公司文件。DBKL 要求公司提供 Form 24 及 Form 49", "场所内外照片，包括售酒区域"]),
      ("公告所需", ["吉隆坡：十二份申请通告的剪报，以及在场所展示的 A0 通告", "巴生：在场所悬挂 8 尺 x 4 尺的通告布条，并须有市政局的布条准证"])])]),
    ("steps", None, [("steps", [
      ("先取得营业执照", "申请时须提供场所的[[service-business]]副本。"),
      ("检查场所", "确认店面和地点可以申请酒类执照。在吉隆坡，售酒场所须距离住宅区 100 米，并且不可面向学校、医院、警察局或宗教场所。"),
      ("刊登通告", "在吉隆坡，新申请须刊登于华文、淡米尔文、马来文和英文报章，并在场所展示通告；巴生则须悬挂布条。"),
      ("提交申请", "吉隆坡向 DBKL 执照柜台提交；巴生向县土地局提交。"),
      ("取得支持信", "我们向各部门提出申请，并跟进他们的检查。DBKL 的申请人须在申请后 14 天内出席关税局及警方的面试。"),
      ("等待决定", "由国产税执照局决定，并可附加条件。"),
      ("缴费、展示与更新", "缴费后即发出执照。DBKL 的执照须在到期前至少四星期申请更新。")])]),
    ("know", None, [("ticks", ["自2021年10月1日起，DBKL 不再批准杂货店、便利店及中药店的新酒类执照，零售只限超级市场及霸级市场。",
      "没有娱乐的酒吧（有吧台，但没有唱歌或现场乐队）属于独立的执照类别。",
      "营业时间超过午夜十二点，需要另外申请执照。",
      "政府执照费、押金和报章通告费用，不包含在我们的服务费内。"])]),
   ])),

 dict(id="license-entertainment", art="l-music",
  en=dict(name="Entertainment license",
   lead="For karaoke, live music, snooker, video game centres and other entertainment outlets. We check the location first, then prepare and submit the application.",
   wa="Hi Toh’s Sign, I’d like help with an entertainment license. My outlet is at: ",
   sections=[
    ("glance", None, [
      ("p", ["An entertainment license is needed wherever the public is entertained on your premises. Councils are strict about where these outlets may open, so the location decides most cases."]),
      ("rows", [("Malay name", "Lesen Hiburan"), ("Issued by", "DBKL in Kuala Lumpur, and your local council in Selangor"), ("Usual time", "Six to nine months or longer, because it is an entertainment activity")]),
      ("fine", ("RM50,000", "In Kuala Lumpur, entertainment without a license can bring a fine of RM10,000 to RM50,000, up to five years in jail, or both."))]),
    ("who", None, [("ticks", ["Karaoke, live bands, DJs, snooker, video games, cyber cafés and similar outlets", "Live music, singing, dancing, games or screenings the public can attend", "New venues. In Kuala Lumpur the premises must already have its business license", "Outlets that are moving or changing hands"])]),
    ("where", "Where it is restricted", [("p", ["Under state entertainment rules and council guidelines, entertainment outlets must keep a distance from:"]), ("ticks", ["Schools, usually at least 100 to 200 metres", "Places of worship", "Children’s playgrounds", "Sensitive residential areas"])]),
    ("handle", "What the application includes", [("ticks", ["The entertainment license application", "A report that justifies the chosen location", "Support letters from the community, where they apply", "Planning permission (KM), which is needed whenever an entertainment license is involved", "Renewals and amendments"])]),
    ("docs", None, [("docs", [(None, ["Valid business license for the premises", "Completed application form, IC copy and passport photos of the applicant", "SSM and company registration papers", "Proof you may use the premises, such as the tenancy agreement with the owner’s consent", "Location plan, floor sketch plan, and photos inside and outside"])])]),
    ("steps", None, [("steps", [
      ("Get the business license first", "The application asks for a copy of the premises’s [[service-business]]."),
      ("Check the location", "We compare the address with the distance rules and prepare a location proposal, before you sign a tenancy."),
      ("Submit the application", "It goes to DBKL’s licensing counter in Kuala Lumpur, or to your local council in Selangor."),
      ("Wait for the decision", "In Kuala Lumpur DBKL decides, and may add conditions."),
      ("Pay, display and renew", "The license is issued once the fee is paid.")])]),
    ("know", None, [("ticks", ["Commercial areas and shopping centres are the safer choice.", "CCTV and set opening hours help your case.", "Your concept matters. Bar or restaurant, live music or background music: each needs different licenses.", "Each council publishes its own checklist for entertainment. We’ll confirm the one that applies to your premises."])]),
   ]),
  zh=dict(name="娱乐执照",
   lead="适用于卡拉OK、现场音乐、桌球、电子游戏中心及其他娱乐场所。我们先检查地点，再准备并提交申请。",
   wa="您好 Toh’s Sign，我想申请娱乐执照。我的店址是：",
   sections=[
    ("glance", None, [
      ("p", ["只要在营业场所内为公众提供娱乐，就需要娱乐执照。市政局对这类场所的地点要求严格，所以地点往往决定申请能否成功。"]),
      ("rows", [("马来文名称", "Lesen Hiburan"), ("审批机构", "吉隆坡由 DBKL 发出，雪兰莪由所属市政局发出"), ("一般所需时间", "由于属于娱乐性质，一般需要六至九个月或更长时间")]),
      ("fine", ("RM50,000", "在吉隆坡，无执照举办娱乐活动可罚款 RM10,000 至 RM50,000、监禁最长五年，或两者兼施。"))]),
    ("who", None, [("ticks", ["卡拉OK、现场乐队、DJ、桌球、电子游戏、网吧及类似场所", "公众可参加的现场音乐、歌唱、舞蹈、游戏或放映", "开设新场所。在吉隆坡，场所必须先有营业执照", "场所搬迁或转手时"])]),
    ("where", "地点限制", [("p", ["根据州娱乐条例和市政局准则，娱乐场所必须与以下地点保持距离："]), ("ticks", ["学校，一般至少 100 至 200 米", "宗教场所", "儿童游乐场", "敏感住宅区"])]),
    ("handle", "申请包括什么", [("ticks", ["娱乐执照申请", "选址理由报告", "社区支持信（如适用）", "规划准证（KM）：只要涉及娱乐执照，都需要申请", "更新与修改"])]),
    ("docs", None, [("docs", [(None, ["场所的有效营业执照", "填妥的申请表格、申请人身份证副本及护照型照片", "SSM 及公司注册文件", "可使用该场所的证明，例如租约及业主同意书", "位置图、平面草图，以及场所内外照片"])])]),
    ("steps", None, [("steps", [
      ("先取得营业执照", "申请时须提供场所的[[service-business]]副本。"),
      ("检查地点", "在您签租约之前，我们按距离规定核对地址，并准备选址评估。"),
      ("提交申请", "吉隆坡向 DBKL 执照柜台提交；雪兰莪向所属市政局提交。"),
      ("等待决定", "吉隆坡由 DBKL 决定，并可附加条件。"),
      ("缴费、展示与更新", "缴费后即发出执照。")])]),
    ("know", None, [("ticks", ["商业区和购物中心是较稳妥的选择。", "安装闭路电视和设定营业时间，对申请有帮助。", "您的经营概念（酒吧还是餐厅、现场音乐还是背景音乐）会影响您需要哪些执照。", "各市政局的娱乐执照清单不同，我们会为您确认适用的清单。"])]),
   ])),

 dict(id="license-music", art="l-speaker",
  en=dict(name="Music license",
   lead="For cafés, gyms, shops and outlets that play or perform music. We check whether your use of music needs a license, then prepare and submit the application.",
   wa="Hi Toh’s Sign, I’d like to check if I need a music license. My outlet is: ",
   sections=[
    ("glance", None, [("p", ["Playing music in commercial premises may require a music license, depending on how it’s used."]),
      ("rows", [("Covers", "Playing or performing music in your outlet"), ("Separate from", "The business, liquor and entertainment licenses. One doesn’t cover the others")])]),
    ("who", None, [("ticks", ["You play background music in your café, gym or shop", "You want a live band, DJ or karaoke at your outlet, which also needs an [[license-entertainment]]"])]),
    ("handle", None, [("ticks", ["Checking how you use music, and which licenses apply", "Preparing the application and supporting documents", "Submitting it and following up", "Renewals and amendments"])]),
    ("send", "What to send us first", [("ticks", ["Your concept, and whether the music is live or in the background", "Your opening hours", "The premises address"])]),
   ]),
  zh=dict(name="音乐执照",
   lead="适用于播放或演奏音乐的咖啡馆、健身房、商店及其他场所。我们先确认您的使用方式是否需要执照，再准备并提交申请。",
   wa="您好 Toh’s Sign，我想了解是否需要音乐执照。我的场所是：",
   sections=[
    ("glance", None, [("p", ["在商业场所播放音乐，视使用方式而定，可能需要音乐执照。"]),
      ("rows", [("涵盖范围", "在店内播放或演奏音乐"), ("独立于", "营业、酒类及娱乐执照。一项并不涵盖其他")])]),
    ("who", None, [("ticks", ["您在咖啡馆、健身房或商店里播放背景音乐", "您想在店里安排现场乐队、DJ 或卡拉OK，这同时需要[[license-entertainment]]"])]),
    ("handle", None, [("ticks", ["了解您如何使用音乐，并确定需要哪些执照", "准备申请及证明文件", "提交并跟进", "更新与修改"])]),
    ("send", "请先提供给我们", [("ticks", ["您的经营概念，以及是现场音乐还是背景音乐", "营业时间", "店址"])]),
   ])),

 dict(id="license-event", art="entertainment",
  en=dict(name="Event license",
   lead="For concerts, parties, roadshows, mall events and other one-off public events. We work out which licenses your event needs and apply for them.",
   wa="Hi Toh’s Sign, I’m planning an event. The date, venue and details are: ",
   sections=[
    ("glance", None, [("p", ["A short event the public can attend needs a license, even when it is held only once. Contact us early with the date, venue and event details."]),
      ("rows", [("Issued by", "DBKL in Kuala Lumpur, and your local council in Selangor"), ("If you serve alcohol", "A one-off event in Kuala Lumpur needs a temporary liquor license"), ("If you close a road", "In Kuala Lumpur, closing a public road for an event needs a separate permit"), ("If a foreign artist performs", "See [[license-artist-permit]]")])]),
    ("who", None, [("ticks", ["Concerts, parties and public performances", "Roadshows, outdoor events and mall events", "Events that use tables, car parking spaces, canopies or a closed road"])]),
    ("handle", None, [("ticks", ["The event proposal for public events and performances", "Outdoor and mall event licenses", "Permission for tables, car parking and canopies outdoors", "The road closure for your event", "Temporary liquor license, if you serve alcohol"])]),
    ("docs", None, [("docs", [(None, ["For a stage or tent: structure plan and an engineer’s certificate", "For shows: organiser and performer list, synopsis and song list", "For foreign artists in Kuala Lumpur: PUSPAL approval first"])])]),
    ("know", None, [("ticks", ["Banners for the event need their own license. See [[license-banner]]."])]),
   ]),
  zh=dict(name="活动执照",
   lead="适用于演唱会、派对、路演、商场活动及其他一次性的公众活动。我们确定您的活动需要哪些执照，并代为申请。",
   wa="您好 Toh’s Sign，我正在筹办活动。日期、场地和详情是：",
   sections=[
    ("glance", None, [("p", ["公众可参加的短期活动，即使只办一次，也需要执照。请尽早把日期、场地和活动详情告诉我们。"]),
      ("rows", [("审批机构", "吉隆坡由 DBKL 发出，雪兰莪由所属市政局发出"), ("如提供酒类", "在吉隆坡的一次性活动，须申请临时酒类执照"), ("如需封路", "在吉隆坡为活动封闭公共道路，须另外申请准证"), ("如有外国艺人演出", "请参阅[[license-artist-permit]]")])]),
    ("who", None, [("ticks", ["演唱会、派对及公众表演", "路演、户外活动及商场活动", "需要摆桌、使用停车位、搭帐篷或封路的活动"])]),
    ("handle", None, [("ticks", ["公众活动及表演的活动申请", "户外及商场活动执照", "户外摆桌、停车位及帐篷的申请", "活动封路申请", "临时酒类执照（如提供酒类）"])]),
    ("docs", None, [("docs", [(None, ["如搭建舞台或帐篷：结构图及工程师证明", "如属演出：主办方与表演者名单、内容简介及歌单", "吉隆坡的外国艺人演出：须先取得 PUSPAL 批准"])])]),
    ("know", None, [("ticks", ["活动的横幅需要另外申请执照，请参阅[[license-banner]]。"])]),
   ])),

 # ------------------------------------------------------------------ Signs
 dict(id="service-advertisement", art="l-sign",
  en=dict(name="Signboard license",
   lead="For shopfront signs, wall signs and other permanent signs. We check the design against council requirements, apply for the license and handle renewals.",
   wa="Hi Toh’s Sign, I’d like help with a signboard license. I’ll send my sign design here.",
   sections=[
    ("glance", None, [
      ("p", ["In most councils a signboard needs a license, including standard shopfront signs."]),
      ("rows", [("Malay name", "Lesen Iklan (advertisement license)"), ("Issued by", "The licensing department of your local council"), ("Checked first by", "Dewan Bahasa dan Pustaka (DBP), which verifies the wording. The council decides the license"),
                ("Petaling Jaya", "The shop signboard is part of the composite business license, not a separate application"),
                ("Without it", "Council by-laws prohibit displaying an advertisement without a license. A council can also cancel a license when its conditions are broken, as Petaling Jaya’s conditions state")])]),
    ("who", None, [("ticks", ["You are putting up a signboard for a business premises", "You want to change, add or enlarge your signboard", "You are changing the design of an approved sign (Petaling Jaya and Kuala Langat)", "You’ve received a compound or a notice to remove your sign"])]),
    ("handle", None, [("ticks", ["Signboards, wall signs, sky signs, road signs and hoarding signs", "Checking the design and advising on changes", "Arranging drawings where needed", "Submitting the application and following up", "Renewals. The license is not one-time, and we keep track of the date"])]),
    ("docs", None, [("docs", [
      ("For every signboard", ["SSM registration papers with owner or director details", "Copy of the applicant’s IC or passport", "Colour design of the sign, verified by DBP", "Photo of where the sign will go, and a location plan"]),
      ("Only in some cases", ["Kuala Lumpur: copy of the valid business license for the premises", "Petaling Jaya: stamped tenancy agreement, floor plan with measurements, and photos inside and outside", "Approval from the agency for your trade, such as a clinic, tuition centre, nursery or money changer"])])]),
    ("steps", None, [("steps", [
      ("Check the wording", "Bahasa Melayu must come first in size, colour and position. Registered trademarks and company names can stay as they are."),
      ("Get DBP verification", "The design is submitted to DBP online. DBP checks the language only."),
      ("Prepare the documents", "Gather the items above. Large or elevated signs may also need [[license-structural-drawings]]."),
      ("Apply to the council", "In Kuala Lumpur and Petaling Jaya this is done online through eLesen."),
      ("Pay and collect the license", "Once approved, the fee and any deposit are paid before the license is issued."),
      ("Renew on time", "We keep track of your renewal date and remind you.")])]),
    ("know", None, [("ticks", ["Get approval before you install. Removing or redoing a sign costs more.",
      "In Petaling Jaya, Bahasa Malaysia lettering must be 30% larger than other languages on the sign."])]),
   ]),
  zh=dict(name="招牌执照",
   lead="适用于店面招牌、墙面招牌及其他永久招牌。我们按市政局的要求检查设计、申请执照，并处理更新。",
   wa="您好 Toh’s Sign，我想申请招牌执照，我会在这里发送招牌设计。",
   sections=[
    ("glance", None, [
      ("p", ["在大多数市政局，招牌都需要执照，包括一般的店面招牌。"]),
      ("rows", [("马来文名称", "Lesen Iklan（广告执照）"), ("审批机构", "所属市政局的执照部门"), ("事先审核", "国家语文出版局（DBP）审核文字，执照则由市政局决定"),
                ("八打灵再也", "店铺招牌属于综合营业执照的一部分，不单独申请"),
                ("没有执照的后果", "市政局条例禁止无执照展示广告。违反执照条件时，市政局也可取消执照，八打灵再也的条件已列明这一点")])]),
    ("who", None, [("ticks", ["为营业场所安装招牌", "您想更换、增加或放大招牌", "更改已获批招牌的设计（八打灵再也及瓜拉冷岳）", "您收到罚单，或被通知拆除招牌"])]),
    ("handle", None, [("ticks", ["招牌、墙面招牌、高空招牌、路牌及围板广告", "检查设计并建议修改", "按需安排图纸", "提交申请并跟进", "更新。执照不是一次性的，我们会记录日期"])]),
    ("docs", None, [("docs", [
      ("所有招牌", ["SSM 注册文件，列明业主或董事资料", "申请人身份证或护照副本", "经 DBP 审核的彩色招牌设计图", "安装位置的照片及位置图"]),
      ("只适用于部分情况", ["吉隆坡：场所的有效营业执照副本", "八打灵再也：已盖印花的租约、附尺寸的平面图，以及场所内外照片", "所属行业的主管部门批准，例如诊所、补习中心、托儿所或货币兑换商"])])]),
    ("steps", None, [("steps", [
      ("检查文字", "国文（马来文）在大小、颜色及位置上必须最显眼。已注册的商标及公司名称可保持原样。"), ("取得 DBP 审核", "设计图通过网上提交给 DBP。DBP 只审核语文。"),
      ("准备文件", "备齐以上文件。大型或位于高处的招牌可能还需要[[license-structural-drawings]]。"), ("向市政局申请", "吉隆坡及八打灵再也通过 eLesen 系统网上申请。"),
      ("缴费并领取执照", "获批后，先缴付费用及押金（如有），才发出执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")])]),
    ("know", None, [("ticks", ["先获批准再安装。拆除或重做招牌的成本更高。", "在八打灵再也，招牌上的马来文字体必须比其他语文大 30%。"])]),
   ])),

 dict(id="license-led-screen", art="l-screen",
  en=dict(name="LED screen license",
   lead="For digital signs and LED screens on a building or on its own structure. We arrange the drawings, apply to the council and follow up.",
   wa="Hi Toh’s Sign, I’d like help with an LED screen license. The location is: ",
   sections=[
    ("glance", None, [("p", ["An LED screen license is usually different from a normal signboard license. Digital signs tend to have stricter requirements."]),
      ("rows", [("Malay name", "Lesen Iklan (advertisement license)"), ("Issued by", "The licensing department of your local council"), ("Also involved", "Dewan Bahasa dan Pustaka (DBP) for the wording, an engineer for the structure plans, and possibly the council’s building and planning departments")])]),
    ("who", None, [("ticks", ["You are installing an LED screen or other digital display outdoors", "The council has asked for drawings for your LED screen"])]),
    ("docs", None, [("docs", [
      ("For the sign", ["SSM registration papers with owner or director details", "Copy of the applicant’s IC or passport", "Colour design of the sign, verified by DBP", "Photo of where the sign will go, and a location plan", "Consent letter or rental agreement for the site"]),
      ("In Kuala Lumpur", ["Copy of the valid business license for the premises", "Land title copy certified by a Commissioner for Oaths, and the latest quit rent or assessment receipt", "Structure plan certified by a qualified engineer", "Public liability insurance for structures 40 feet or longer"])])]),
    ("steps", None, [("steps", [
      ("Check the design", "We check it against the council’s requirements and advise on changes."), ("Get DBP verification", "The design is submitted to DBP online. DBP checks the language only."),
      ("Prepare the structure plans", "LED screens need engineer-certified structure plans."), ("Apply to the council", "In Kuala Lumpur and Petaling Jaya this is done online through eLesen."),
      ("Pay and collect the license", "Once approved, the fee and any deposit are paid before the license is issued.")])]),
    ("know", None, [("ticks", ["Get approval before you install."])]),
   ]),
  zh=dict(name="LED 屏幕执照",
   lead="适用于安装在建筑物上或独立结构上的数码招牌和 LED 屏幕。我们安排图纸、向市政局申请并跟进。",
   wa="您好 Toh’s Sign，我想申请 LED 屏幕执照。地点是：",
   sections=[
    ("glance", None, [("p", ["LED 屏幕执照通常和一般招牌执照不同。数码招牌的要求往往更严格。"]),
      ("rows", [("马来文名称", "Lesen Iklan（广告执照）"), ("审批机构", "所属市政局的执照部门"), ("其他相关部门", "国家语文出版局（DBP）审核文字、工程师认证结构图，并可能涉及市政局的建筑及规划部门")])]),
    ("who", None, [("ticks", ["您要在户外安装 LED 屏幕或其他数码展示", "市政局要求您提交 LED 屏幕的图纸"])]),
    ("docs", None, [("docs", [
      ("招牌资料", ["SSM 注册文件，列明业主或董事资料", "申请人身份证或护照副本", "经 DBP 审核的彩色招牌设计图", "安装位置的照片及位置图", "场地的同意书或租约"]),
      ("吉隆坡", ["场所的有效营业执照副本", "经宣誓官认证的地契副本，以及最新的地税或门牌税收据", "经合格工程师认证的结构图", "长度 40 尺或以上的结构，须有公共责任保险"])])]),
    ("steps", None, [("steps", [
      ("检查设计", "我们按市政局的要求检查设计，并建议修改。"), ("取得 DBP 审核", "设计图通过网上提交给 DBP。DBP 只审核语文。"), ("准备结构图", "LED 屏幕须有工程师认证的结构图。"),
      ("向市政局申请", "吉隆坡及八打灵再也通过 eLesen 系统网上申请。"), ("缴费并领取执照", "获批后，先缴付费用及押金（如有），才发出执照。")])]),
    ("know", None, [("ticks", ["先获批准再安装。"])]),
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
    ("send", "What to send us first", [("ticks", ["The banner design", "A photo of the premises and the location"])]),
    ("know", None, [("ticks", ["Banners in Kuala Lumpur must not be hung between trees, lamp posts or overhead bridges."])]),
   ]),
  zh=dict(name="横幅与布条执照",
   lead="适用于促销、开张及活动。在您印制之前，我们先确认横幅可以挂在哪里，并申请执照。",
   wa="您好 Toh’s Sign，我想申请横幅执照。地点和日期是：",
   sections=[
    ("glance", None, [("p", ["短期促销的横幅一般也需要执照。临时广告同样受市政局管制。"]),
      ("rows", [("审批机构", "所属市政局"), ("涵盖范围", "横幅、布条（bunting）及巨型横幅")])]),
    ("who", None, [("ticks", ["您在做促销，需要横幅或布条", "悬挂临时横幅或其他短期展示"])]),
    ("handle", None, [("ticks", ["按市政局的要求检查设计、文字、尺寸和位置", "建议修改", "提交申请并跟进"])]),
    ("send", "请先提供给我们", [("ticks", ["横幅设计", "场所照片和位置"])]),
    ("know", None, [("ticks", ["在吉隆坡，横幅不可悬挂在树木、灯柱或天桥之间。"])]),
   ])),

 # ------------------------------------------------------------------ Building works
 dict(id="service-engineering", art="engineering",
  en=dict(name="Building plan approval",
   lead="For new buildings, extensions, extra floors and changes of use. We prepare the plans, submit them to the council and follow up on its comments.",
   wa="Hi Toh’s Sign, I’d like help with building plan approval. The premises and the planned works are: ",
   sections=[
    ("glance", None, [
      ("p", ["Building, altering or changing the use of premises needs the council’s written permission first."]),
      ("rows", [("Malay name", "Kelulusan Pelan Bangunan"), ("Issued by", "The building department of your local council"),
                ("Also involved", "Bomba, the council’s planning department and the land office, depending on the works"), ("At the end", "Certificate of Completion and Compliance (CCC), issued by your architect or engineer, not the council")]),
      ("fine", ("RM25,000", "Altering a building without the council’s written permission can bring a fine of up to RM25,000, and the court can order it altered or demolished. Plans submitted after the work is done attract 5 to 20 times the normal fees."))]),
    ("who", None, [("ticks", ["You are putting up a building, or altering an existing one", "You add foundations, an extra storey, a mezzanine floor, or a new or larger roof", "You want to use the building for a different purpose", "Previous owners made unapproved changes, and now your license is stuck"])]),
    ("handle", None, [("ticks", ["Plans for extensions, mezzanine floors, partitions, awnings, ramps and exhaust fans", "Houses, shop units and factory units", "Layout and submission plans for a license application", "Submitting the drawings, and following up on comments and amendments", "Connecting the approval to your license application"])]),
    ("docs", None, [("docs", [
      ("What you provide", ["Copy of the land title, or the sale and purchase agreement", "Tenancy agreement and the owner’s consent letter, if you are a tenant", "Company registration details of the owner and the tenant", "Latest assessment tax receipt for the premises",
                            "Current photos of the building, inside and outside, including the part you want to change", "Copy of the building’s CF or CCC (asked for in Shah Alam)", "Written consent from the JMB or MC, for strata property in Kuala Lumpur"]),
      ("What your architect or engineer prepares", ["Building plans: site plan, key plan, floor plans, sections and elevations", "Structural plans and calculations", "Cover letter and the council’s application form", "Bomba submission, where the works need one", "Planning approval, where the works need one"])])]),
    ("steps", None, [("steps", [
      ("Check whether approval is needed", "Some minor changes may not need it, but structural or layout changes usually do."),
      ("Appoint a qualified person", "Plans must be submitted by a professional architect, a professional engineer or a registered building draughtsman."),
      ("Prepare the drawings", "You supply the ownership, tenancy and company papers. The plans and calculations are drawn up and certified, and both of you sign them."),
      ("Submit to the council", "The plans go to the local council, and to other agencies where needed. DBKL takes applications online through OSC 3 Plus."),
      ("Answer the council’s comments", "If the council asks for changes, the plans are amended and resubmitted within the period it sets."),
      ("Start work properly", "Work must start within 12 months of approval, after four days’ written notice to the council, and must follow the approved plans."),
      ("Finish and certify", "Once the building matches the approved plans and is safe, your architect or engineer issues the CCC. Don’t occupy it before then.")])]),
    ("know", None, [("ticks", ["For works inside an existing shop, office or house, see [[license-renovation]].", "Mezzanines and extensions often cause licensing problems, so check before you add one.",
      "Plans and licenses work together. Changing the layout can affect an existing license, and unapproved works can block one later.", "Permit names, forms and document lists differ by council, so your exact list depends on where the premises are."])]),
   ]),
  zh=dict(name="建筑图审批",
   lead="适用于新建筑、扩建、加层及更改用途。我们准备图纸、提交给市政局，并跟进其意见。",
   wa="您好 Toh’s Sign，我想申请建筑图审批。场所和工程内容是：",
   sections=[
    ("glance", None, [
      ("p", ["兴建、更改建筑物或改变用途，都必须先取得市政局的书面批准。"]),
      ("rows", [("马来文名称", "Kelulusan Pelan Bangunan"), ("审批机构", "所属市政局的建筑部门"), ("其他相关部门", "视工程而定：消防局（Bomba）、市政局规划部门、土地局"),
                ("完工时", "由您的建筑师或工程师签发完工与合规证书（CCC），而不是由市政局签发")]),
      ("fine", ("RM25,000", "未经市政局书面批准就更改建筑物，最高可罚款 RM25,000，法庭也可下令更改或拆除。完工后才补交图纸，费用为正常收费的 5 至 20 倍。"))]),
    ("who", None, [("ticks", ["兴建建筑物，或更改现有建筑物", "增建地基、加建楼层或夹层，或新建、扩大屋顶", "把建筑物改作其他用途", "前业主做了未经批准的改动，导致您的执照卡住"])]),
    ("handle", None, [("ticks", ["扩建、夹层、隔间、遮阳篷、斜坡及排风扇的图纸", "住宅、店铺单位及工厂单位", "执照申请所需的格局图和申请图则", "提交图纸，并跟进意见和修改", "把批准衔接到您的执照申请"])]),
    ("docs", None, [("docs", [
      ("由您提供", ["地契副本，或买卖合约", "如果您是租户：租约及业主同意书", "业主及租户的公司注册资料", "该场所最新的门牌税收据", "建筑物内外的近照，包括要更改的部分", "建筑物的 CF 或 CCC 副本（莎阿南要求）", "吉隆坡的分层产业：JMB 或 MC 的书面同意"]),
      ("由建筑师或工程师准备", ["建筑图：地盘图、索引图、平面图、剖面图及立面图", "结构图及结构计算书", "申请函及市政局申请表格", "如工程需要：消防局（Bomba）呈交文件", "如工程需要：规划批准"])])]),
    ("steps", None, [("steps", [
      ("确认是否需要批准", "有些小改动可能不需要，但结构或格局改动通常需要。"), ("委任合格人士", "图纸必须由专业建筑师、专业工程师或注册建筑绘图员呈交。"),
      ("准备图纸", "您提供产权、租约及公司文件；图纸与计算书由合格人士绘制并认证，双方签署。"), ("呈交市政局", "图纸呈交地方政府，并按需要呈交其他部门。DBKL 通过 OSC 3 Plus 系统接受网上申请。"),
      ("回应市政局意见", "如市政局要求修改，须在指定期限内修改图纸并重新呈交。"), ("依规定开工", "获批后 12 个月内必须开工，开工前四天书面通知市政局，并按获批图纸施工。"),
      ("完工与认证", "工程符合获批图纸并且安全后，由建筑师或工程师签发 CCC。取得 CCC 前请勿使用。")])]),
    ("know", None, [("ticks", ["如属现有店面、办公室或住宅内部的工程，请参阅[[license-renovation]]。", "夹层和扩建常常引起执照问题，加建之前先检查。",
      "图则和执照相互关联。更改格局可能影响现有执照，未经批准的工程日后也可能卡住执照。", "各市政局的准证名称、表格及文件清单不同，您的确切清单取决于场所所在地。"])]),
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
    ("know", None, [("ticks", ["For billboards in Kuala Lumpur, the council asks for full structural plans and calculations by a registered engineer."])]),
   ]),
  zh=dict(name="招牌结构图",
   lead="大型招牌、广告牌和 LED 屏幕可能需要图纸证明结构安全。我们准备图纸并处理提交。",
   wa="您好 Toh’s Sign，我需要招牌结构图。招牌类型和尺寸是：",
   sections=[
    ("glance", None, [("p", ["较大或位于高处的招牌，以及 LED 屏幕，可能须先有结构图，市政局才会发出广告执照。"]),
      ("rows", [("由谁准备", "由合格或注册工程师认证结构图"), ("提交给", "所属市政局，并可能涉及建筑及规划部门")])]),
    ("who", None, [("ticks", ["市政局要求您提交招牌或 LED 屏幕的图纸", "安装广告牌或其他广告结构", "您的招牌较大，或安装在建筑物高处"])]),
    ("handle", None, [("ticks", ["招牌、广告牌和 LED 屏幕的结构图", "市政局要求时，由合格专业人士签署认可", "提交、跟进意见和修改", "随后的执照申请：[[service-advertisement]]、[[license-led-screen]]或[[license-billboard]]"])]),
    ("know", None, [("ticks", ["吉隆坡的广告牌：市政局要求由注册工程师准备的完整结构图及计算书。"])]),
   ])),

 dict(id="license-land-conversion", art="l-land",
  en=dict(name="Land title conversion",
   lead="When the land title doesn’t allow the use you plan, the approved use has to be changed first. We prepare the application and follow it up.",
   wa="Hi Toh’s Sign, I’d like help with land title conversion. The land is at: ",
   sections=[
    ("glance", None, [("p", ["Land title conversion is an application to change the approved use of land, for example agricultural to commercial or industrial."]),
      ("rows", [("Malay name", "Tukar Syarat Tanah"), ("Decided by", "The State Authority, through the land office"), ("Applied for by", "The land owner")])]),
    ("who", None, [("ticks", ["You want to change the land use of your property", "Your land title doesn’t allow the use you are planning"])]),
    ("know", None, [("ticks", ["The process depends on the state.", "Building works on the land need their own approval. See [[service-engineering]]."])]),
   ]),
  zh=dict(name="地契用途转换",
   lead="如果地契不允许您计划的用途，必须先更改批准用途。我们准备申请并跟进。",
   wa="您好 Toh’s Sign，我想办理地契用途转换。土地位于：",
   sections=[
    ("glance", None, [("p", ["地契转换就是申请更改土地的批准用途，例如从农业改为商业或工业。"]),
      ("rows", [("马来文名称", "Tukar Syarat Tanah"), ("决定机构", "州政府，通过土地局办理"), ("申请人", "土地业主")])]),
    ("who", None, [("ticks", ["您想更改房产的土地用途", "地契用途与您的计划不符"])]),
    ("know", None, [("ticks", ["程序视州属而定。", "土地上的建筑工程须另外申请批准，请参阅[[service-engineering]]。"])]),
   ])),

 # ------------------------------------------------------------------ Everything else
 dict(id="service-compliance", art="other",
  en=dict(name="Other approvals and certifications",
   lead="Approvals that don’t have a page of their own yet, from pet shops and rubber to electrical goods and medical devices. Tell us your product and we’ll map out which agencies apply.",
   wa="Hi Toh’s Sign, I’d like help with regulatory approvals. My business type is: ",
   sections=[
    ("handle", None, [("rows", [
      ("Company and trade", "[[license-wrt]], [[license-company-registration]], [[license-trademark]]"),
      ("Ministries and investment", "MITI, MIDA, MOF, MOTAC"), ("Health and food", "MOH (KKM), NPRA, FoSIM, food handling certificate"), ("Certifications", "[[license-halal]], [[license-haccp]], [[license-gmp]], [[license-mesti]]"),
      ("Import, export and customs", "[[license-import-export]], [[license-maqis]], LMW, RMK, HS code, duty-free"), ("Environment and safety", "DOE, DOSH (JKKP), fire extinguisher, pest control"),
      ("Industry boards", "DVS (meat, dairy, pet industry), MPOB, MTIB, LGM (rubber), MDA, SIRIM, ST"), ("Utilities and construction", "TNB, Air Selangor, CIDB"), ("Others", "KDN printing license, Dewan Bahasa dan Pustaka")])]),
    ("who", None, [("ticks", ["You import or export products and need permits or HS code classification", "You manufacture food, cosmetics, medical devices or electrical products", "You’re applying for government tenders or investment incentives", "You run a pet shop, meat or dairy business that needs DVS approval"])]),
    ("we", "What we do for you", [("ticks", ["Identify which agencies apply", "Prepare the applications and documentation", "Submit and follow up", "Keep track of renewals"])]),
    ("know", None, [("ticks", ["One product can involve several agencies. Find out all of them before you launch or import.", "Some certifications depend on your premises and process, not only on paperwork.", "Start early if a buyer or tender has a deadline."])]),
   ]),
  zh=dict(name="其他审批与认证",
   lead="尚未有独立页面的审批，涵盖宠物店、橡胶、电器及医疗器材等。告诉我们您的产品，我们为您列出涉及的部门。",
   wa="您好 Toh’s Sign，我想咨询监管审批与认证。我的业务类型是：",
   sections=[
    ("handle", None, [("rows", [
      ("公司与贸易", "[[license-wrt]]、[[license-company-registration]]、[[license-trademark]]"), ("部门与投资", "MITI、MIDA、MOF、MOTAC"), ("卫生与食品", "MOH（KKM）、NPRA、FoSIM、食品处理证书"), ("认证", "[[license-halal]]、[[license-haccp]]、[[license-gmp]]、[[license-mesti]]"),
      ("进出口与关税", "[[license-import-export]]、[[license-maqis]]、LMW、RMK、HS 编码、免税"), ("环境与安全", "DOE、DOSH（JKKP）、灭火器、虫害防治"), ("行业局", "DVS（肉类、乳制品、宠物业）、MPOB、MTIB、LGM（橡胶）、MDA、SIRIM、ST"),
      ("公用事业与建筑", "TNB、Air Selangor、CIDB"), ("其他", "KDN 印刷执照、Dewan Bahasa dan Pustaka")])]),
    ("who", None, [("ticks", ["您进口或出口产品，需要准证或 HS 编码分类", "您生产食品、化妆品、医疗器材或电器产品", "您要申请政府招标或投资奖励", "您经营宠物店、肉类或乳制品生意，需要 DVS 批准"])]),
    ("we", "我们为您做什么", [("ticks", ["确定涉及哪些部门", "准备申请和文件", "提交并跟进", "跟踪更新日期"])]),
    ("know", None, [("ticks", ["一种产品可能涉及多个部门。在推出或进口之前，先弄清楚所有相关部门。", "有些认证取决于您的场所和流程，不只是文件。", "如果买家或招标有截止日期，请尽早开始。"])]),
   ])),
]
PAGES += APPROVALS

# ---------------------------------------------------------------------------------------------------------------
# Additions to the pages kept in licenses_content.py: glance rows, and facts that came from the old broad pages.
# "rows" go into At a glance; "add" is {section id: [blocks to append]}; "new" is a list of sections placed before "know" (or at the end).
EXTRA = {
 "factory": dict(
  en=dict(name="Factory license", rows=[("Issued by", "Your local council. It is the same council license as a shop’s, under its manufacturing or industrial category"), ("Also involved", "Bomba, the Department of Environment, DOSH, MIDA and MITI, depending on your operation"),
      ("Without it", "In Kuala Lumpur, a fine of up to RM2,000, up to one year in jail, or both")],
    new=[("docs", None, [("p", ["The council also asks for the owner, premises and signboard documents listed on the [[service-business]] page."]), ("docs", [(None, ["Bomba or Department of Environment letters, if you store or process flammable or hazardous materials", "Development Order in Kuala Lumpur, for lot land, detached buildings or a change of use", "Waste contractor’s appointment letter in Petaling Jaya, for making, processing or packing"])])]),
         ("know", None, [("ticks", ["Larger manufacturers also need a license from MIDA. See [[guide-mida-manufacturing-licence]].", "Boilers, lifts and emissions have their own rules. See [[guide-dosh-cf-pressure-plant]], [[guide-dosh-cf-lifting]] and [[guide-doe-environmental]]."])])]),
  zh=dict(name="工厂执照", rows=[("审批机构", "所属市政局。与店铺同样由市政局发出，归入制造或工业类别"), ("其他相关部门", "视营运而定：消防局（Bomba）、环境局、DOSH、MIDA 及 MITI"), ("没有执照的后果", "在吉隆坡，可罚款最高 RM2,000、监禁最长一年，或两者兼施")],
    new=[("docs", None, [("p", ["市政局同时要求业主、场所及招牌资料，清单请看[[service-business]]页面。"]), ("docs", [(None, ["如储存或处理易燃或危险物品：消防局或环境局的信件", "吉隆坡：独立地段、独立式建筑或更改用途时，须有发展准令（Development Order）", "八打灵再也：从事制造、加工或包装，须有废物处理承包商的委任信"])])]),
         ("know", None, [("ticks", ["规模较大的制造商还需要 MIDA 的执照，请参阅[[guide-mida-manufacturing-licence]]。", "锅炉、起重设备和排放各有规定，请参阅[[guide-dosh-cf-pressure-plant]]、[[guide-dosh-cf-lifting]]及[[guide-doe-environmental]]。"])])])),
 "warehouse": dict(
  en=dict(name="Warehouse license", rows=[("Issued by", "Your local council"), ("Applied for with", "The signboard license")]),
  zh=dict(name="仓库执照", rows=[("审批机构", "所属市政局"), ("一并申请", "招牌执照")])),
 "hotel": dict(
  en=dict(name="Hotel license", rows=[("Decided by", "The council’s Business and Health Control Committee"), ("Also involved", "Ministry of Tourism Malaysia and the Selangor State Mufti Department"), ("Valid for", "One year when every condition is met, or six months while approvals are pending")]),
  zh=dict(name="酒店执照", rows=[("决定机构", "市政局的商业与卫生管制委员会"), ("其他相关部门", "马来西亚旅游部及雪兰莪州宗教司署"), ("有效期", "符合所有条件为一年；其他批准尚未完成时为六个月")])),
 "fire-safety": dict(
  en=dict(name="Fire safety inspection (Bomba)", rows=[("Checked by", "The Fire and Rescue Department (Bomba)"), ("Needed for", "The [[service-business]] of a shop lot")]),
  zh=dict(name="消防检查（Bomba）", rows=[("检查单位", "消防与拯救局（Bomba）"), ("用于", "店面的[[service-business]]")])),
 "artist-permit": dict(
  en=dict(name="Foreign artist events", rows=[("Artist approved by", "PUSPAL"), ("Event licensed by", "The local council")]),
  zh=dict(name="外国艺人活动", rows=[("艺人审批", "PUSPAL"), ("活动执照", "地方政府")])),
 "billboard": dict(
  en=dict(name="Billboard and pylon sign", rows=[("Issued by", "Your local council: the location and structure first, then the license"), ("Also involved", "Planning consultant, engineer, Bomba and Dewan Bahasa dan Pustaka (DBP)")],
    new=[("docs", None, [("docs", [
      ("For the sign", ["SSM registration papers with owner or director details", "Copy of the applicant’s IC or passport", "Colour design of the sign, verified by DBP", "Photo of where the sign will go, and a location plan", "Consent letter or rental agreement for the site"]),
      ("In Kuala Lumpur", ["Copy of the valid business license for the premises", "Land title copy certified by a Commissioner for Oaths, and the latest quit rent or assessment receipt", "Structure plan certified by a qualified engineer", "Public liability insurance for structures 40 feet or longer"])])])]),
  zh=dict(name="广告牌与立柱招牌", rows=[("审批机构", "所属市政局：先批准位置和结构，再发出执照"), ("其他相关部门", "规划顾问、工程师、消防局（Bomba）及国家语文出版局（DBP）")],
    new=[("docs", None, [("docs", [
      ("招牌资料", ["SSM 注册文件，列明业主或董事资料", "申请人身份证或护照副本", "经 DBP 审核的彩色招牌设计图", "安装位置的照片及位置图", "场地的同意书或租约"]),
      ("吉隆坡", ["场所的有效营业执照副本", "经宣誓官认证的地契副本，以及最新的地税或门牌税收据", "经合格工程师认证的结构图", "长度 40 尺或以上的结构，须有公共责任保险"])])])])),
 "renovation": dict(
  en=dict(name="Renovation plan approval", rows=[("Approved by", "The building department of your local council, with the fire department"), ("Smaller works", "DBKL: Permit Kerja Kecil. Shah Alam (MBSA): Permit Bangunan / Binaan Sementara")],
    new=[("who", None, [("ticks", ["You want to renovate a shop, office or house", "Your new layout adds partitions, or changes the structure", "In Shah Alam: partitions, breaking a party wall, awnings, sheds, cabins or a steel mezzanine in existing premises"])])],
    know=["Altering a building without permission can also bring a fine. See [[service-engineering]]."]),
  zh=dict(name="装修图则审批", rows=[("审批机构", "所属市政局的建筑部门，并由消防部门审核"), ("小型工程", "吉隆坡（DBKL）：Permit Kerja Kecil；莎阿南（MBSA）：Permit Bangunan / Binaan Sementara")],
    new=[("who", None, [("ticks", ["您想装修店面、办公室或住宅", "新布局会加隔间，或更改结构", "莎阿南：在现有场所加隔间、打通共用墙，或加建遮阳棚、棚屋、小屋或钢结构夹层"])])],
    know=["未经批准更改建筑物也可能被罚款，请参阅[[service-engineering]]。"])),
 "road-closure": dict(
  en=dict(name="Road closure and road use permit", rows=[("Malay names", "Permit kerja-kerja kecil (minor works) and permit guna jalan (road use)"), ("Issued by", "Your local council")]),
  zh=dict(name="封路与道路使用准证", rows=[("马来文名称", "Permit kerja-kerja kecil（小型工程）及 permit guna jalan（道路使用）"), ("审批机构", "所属市政局")])),
 "cidb": dict(
  en=dict(name="CIDB contractor registration", rows=[("Registered with", "CIDB"), ("Grades", "G1 to G7, by the size of project you may take on")]),
  zh=dict(name="CIDB 承包商注册", rows=[("注册机构", "CIDB"), ("等级", "G1 至 G7，决定可承接的工程规模")])),
 "company-registration": dict(
  en=dict(name="Company registration (SSM)", rows=[("Registered with", "SSM"), ("Types we register", "Sole proprietorship, partnership and Sdn Bhd")]),
  zh=dict(name="公司注册（SSM）", rows=[("注册机构", "SSM"), ("可办理类型", "独资、合伙及 Sdn Bhd")])),
 "trademark": dict(
  en=dict(name="Trademark registration", rows=[("Search", "About one to two weeks"), ("Examination", "Usually 12 to 18 months or longer"), ("Valid for", "10 years, and can be renewed")]),
  zh=dict(name="商标注册", rows=[("检索", "大约一至两周"), ("审查", "一般 12 至 18 个月或更长时间"), ("有效期", "10 年，可以续期")])),
 "cosmetic": dict(
  en=dict(name="Cosmetic notification (NPRA)", rows=[("Notified to", "NPRA, through its Quest3+ system"), ("Submitted by", "A Cosmetic Notification Holder (CNH) registered in Malaysia")]),
  zh=dict(name="化妆品备案（NPRA）", rows=[("备案机构", "NPRA，通过 Quest3+ 系统"), ("提交人", "在马来西亚注册的化妆品备案持有人（CNH）")])),
}

# Short names for the menu, the directory and page titles of the industry pages (the full wording stays in guides_content.py).
GUIDE_NAMES = {
 "mida-manufacturing-licence": ("MIDA Manufacturing Licence and ICA10", "MIDA 制造执照与 ICA10 豁免信"),
 "mida-machinery-exemption": ("Machinery duty and tax exemption", "机械进口税与销售税豁免"),
 "certificate-of-origin": ("Certificate of Origin (MITI)", "原产地证明（MITI）"),
 "dosh-workplace": ("DOSH workplace notification (MyKKP)", "DOSH 职场责任与 MyKKP 通报"),
 "dosh-cf-pressure-plant": ("DOSH certificate: boilers and pressure vessels", "DOSH 合格证书：锅炉与压力容器"),
 "dosh-cf-lifting": ("DOSH certificate: lifts and cranes", "DOSH 合格证书：电梯与起重机"),
 "doe-environmental": ("DOE notification and approvals", "DOE 书面通知与环境审批"),
}
