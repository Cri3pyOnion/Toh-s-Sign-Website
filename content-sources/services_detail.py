"""Checked details for the four council license pages. Row numbers in the comments refer to verify_<slug>.md.
Only rows marked confirmed or council-specific are used, and council-specific items name the council."""
DETAIL = {}

DETAIL["engineering"] = {
 "en": dict(
  glance=[  # E1 E21 E24 E26 E28 E30 E17 E27 E33
   ("Malay name", "Kelulusan Pelan Bangunan (building plan approval)"),
   ("Issued by", "The building department of your local council"),
   ("Smaller works", "DBKL: Permit Kerja Kecil. Shah Alam (MBSA): Permit Bangunan / Binaan Sementara"),
   ("Also involved", "Bomba, the council’s planning department and the land office, depending on the works"),
   ("At the end", "Certificate of Completion and Compliance (CCC), issued by your architect or engineer, not the council")],
  when=["You are putting up a building, or altering an existing one",  # E1 E4
        "You add foundations, an extra storey, or a new or larger roof",  # E3
        "You want to use the building for a different purpose",  # E5
        "In Shah Alam: partitions, breaking a party wall, awnings, sheds, cabins or a steel mezzanine in existing premises",  # E31
        "You are putting up a billboard or other advertisement structure"],  # E28 E34
  fine="RM25,000",
  without="Altering a building without the council’s written permission can bring a fine of up to RM25,000, and the court can order it altered or demolished. Plans submitted after the work is done attract 5 to 20 times the normal fees.",  # E4 E8
  docs=[("What you provide", [
          "Copy of the land title, or the sale and purchase agreement",  # E24 E26 E28
          "Tenancy agreement and the owner’s consent letter, if you are a tenant",  # E26 E32
          "Company registration details of the owner and the tenant",  # E36
          "Latest assessment tax receipt for the premises",  # E26 E32
          "Current photos of the building, inside and outside, including the part you want to change",  # E24 E32
          "Copy of the building’s CF or CCC (asked for in Shah Alam)",  # E32
          "Written consent from the JMB or MC, for strata property in Kuala Lumpur"]),  # E24
        ("What your architect or engineer prepares", [
          "Building plans: site plan, key plan, floor plans, sections and elevations",  # E20
          "Structural plans and calculations",  # E13
          "Cover letter and the council’s application form",  # E26 E28 E32
          "Bomba submission, where the works need one",  # E27 E33
          "Planning approval, where the works need one",  # E26 E33
          "For billboards in Kuala Lumpur: full structural plans and calculations by a registered engineer"])],  # E28
  steps=[("Check whether approval is needed", "Building, altering or changing the use of a premise needs the council’s written permission first."),
         ("Appoint a qualified person", "Plans must be submitted by a professional architect, a professional engineer or a registered building draughtsman."),
         ("Prepare the drawings", "You supply the ownership, tenancy and company papers. The plans and calculations are drawn up and certified, and both of you sign them."),  # E12
         ("Submit to the council", "The plans go to the local council, and to other agencies where needed. DBKL takes applications online through OSC 3 Plus."),  # E11 E23 E27
         ("Answer the council’s comments", "If the council asks for changes, the plans are amended and resubmitted within the period it sets."),  # E15
         ("Start work properly", "Work must start within 12 months of approval, after four days’ written notice to the council, and must follow the approved plans."),  # E6 E13 E14
         ("Finish and certify", "Once the building matches the approved plans and is safe, your architect or engineer issues the CCC. Don’t occupy it before then.")],  # E17 E19
  notes=["Permit names, forms and document lists differ by council, so your exact list depends on where the premise is.",
         "If the land title doesn’t allow your use, the owner applies to the State Authority to change it (Tukar Syarat Tanah), through the land office."]),  # E37 E38
 "zh": dict(
  glance=[("马来文名称", "Kelulusan Pelan Bangunan（建筑图审批）"),
   ("审批机构", "所属市政局的建筑部门"),
   ("小型工程", "吉隆坡（DBKL）：Permit Kerja Kecil；莎阿南（MBSA）：Permit Bangunan / Binaan Sementara"),
   ("其他相关部门", "视工程而定：消防局（Bomba）、市政局规划部门、土地局"),
   ("完工时", "由您的建筑师或工程师签发完工与合规证书（CCC），而不是由市政局签发")],
  when=["兴建建筑物，或更改现有建筑物", "增建地基、加建楼层，或新建、扩大屋顶", "把建筑物改作其他用途",
        "莎阿南：在现有场所加隔间、打通共用墙，或加建遮阳棚、棚屋、小屋或钢结构夹层", "安装广告牌或其他广告结构"],
  fine="RM25,000",
  without="未经市政局书面批准就更改建筑物，最高可罚款 RM25,000，法庭也可下令更改或拆除。完工后才补交图纸，费用为正常收费的 5 至 20 倍。",
  docs=[("由您提供", ["地契副本，或买卖合约", "如果您是租户：租约及业主同意书", "业主及租户的公司注册资料", "该场所最新的门牌税收据",
          "建筑物内外的近照，包括要更改的部分", "建筑物的 CF 或 CCC 副本（莎阿南要求）", "吉隆坡的分层产业：JMB 或 MC 的书面同意"]),
        ("由建筑师或工程师准备", ["建筑图：地盘图、索引图、平面图、剖面图及立面图", "结构图及结构计算书", "申请函及市政局申请表格",
          "如工程需要：消防局（Bomba）呈交文件", "如工程需要：规划批准", "吉隆坡的广告牌：由注册工程师准备的完整结构图及计算书"])],
  steps=[("确认是否需要批准", "兴建、更改建筑物或改变用途，都必须先取得市政局的书面批准。"),
         ("委任合格人士", "图纸必须由专业建筑师、专业工程师或注册建筑绘图员呈交。"),
         ("准备图纸", "您提供产权、租约及公司文件；图纸与计算书由合格人士绘制并认证，双方签署。"),
         ("呈交市政局", "图纸呈交地方政府，并按需要呈交其他部门。DBKL 通过 OSC 3 Plus 系统接受网上申请。"),
         ("回应市政局意见", "如市政局要求修改，须在指定期限内修改图纸并重新呈交。"),
         ("依规定开工", "获批后 12 个月内必须开工，开工前四天书面通知市政局，并按获批图纸施工。"),
         ("完工与认证", "工程符合获批图纸并且安全后，由建筑师或工程师签发 CCC。取得 CCC 前请勿使用。")],
  notes=["各市政局的准证名称、表格及文件清单不同，您的确切清单取决于场所所在地。",
         "如果地契用途不符，业主须通过土地局向州政府申请更改（Tukar Syarat Tanah）。"]),
}

DETAIL["business"] = {
 "en": dict(
  glance=[  # D1 D2 P1 A1 S2 G10 D28 P14 G2 G4 G12 G13
   ("Malay name", "Lesen Premis Perniagaan. With the signboard included it is a composite license, Lesen Komposit"),
   ("Issued by", "The licensing department of your local council, such as DBKL, MBPJ, MBSA or MBSJ"),
   ("Factories", "The same council license, under its manufacturing or industrial category"),
   ("Also involved", "SSM, Dewan Bahasa dan Pustaka (signboard wording), the council’s planning and building departments and, for some trades, Bomba or the Department of Environment")],
  when=["Before you start trading or manufacturing at a premise",  # G11 D18
        "When you open another outlet or move to a new address",  # D12
        "When you add a new business activity",  # D11 P11
        "When the company name, ownership or signboard changes",  # D21 P11
        "Every time the license is due for renewal. In Kuala Lumpur, apply within the 60 days before it expires"],  # D22
  fine="RM2,000",
  without="In Kuala Lumpur, running a business from a premise without a license can bring a fine of up to RM2,000, up to one year in jail, or both, plus up to RM200 a day if it continues after conviction.",  # D18 D25
  docs=[("About you and your business", [
          "Copy of the IC (or passport) of the owner or directors",  # G1
          "SSM registration documents showing the business and its owners or directors",  # G2
          "Passport-size photo of the applicant (Shah Alam and Subang Jaya)"]),  # G9
        ("About the premise", [
          "Colour photos of the premise, outside and inside. DBKL asks for two of each, 4R size",  # G3 D5
          "Tenancy agreement, or proof of ownership (Selangor councils)",  # G5
          "Floor plan with measurements (Selangor councils)",  # G6
          "Location plan, and the building’s CF or CCC (Shah Alam and Subang Jaya)",  # G7 G8
          "Latest assessment tax bill and receipt (Shah Alam)",  # A2
          "Approval for any partitions, awnings or renovations (Petaling Jaya, Shah Alam and Subang Jaya)"]),  # A2 A3 S7 P11
        ("About your signboard", [
          "Colour signboard design with measurements, verified by Dewan Bahasa dan Pustaka",  # G4
          "Photo of where the signboard will go"]),  # G4
        ("Only for some trades and factories", [
          "Approval from the agency for your trade, such as a clinic, tuition centre, nursery or money changer",  # G12 D6
          "Bomba or Department of Environment letters, if you store or process flammable or hazardous materials",  # G13
          "Development Order in Kuala Lumpur, for lot land, detached buildings or a change of use",  # D6 D13
          "Waste contractor’s appointment letter in Petaling Jaya, for making, processing or packing"])],  # P5
  steps=[("Check the premise", "Confirm which council the address falls under, and that the building may be used for your activity."),  # D3 D13 D18
         ("Gather the documents", "Collect the items above, including any letter your trade needs, before applying."),
         ("Submit the application", "DBKL and MBPJ take applications online through their eLesen systems. The premise and signboard go in together."),  # D4 P1 P6 G10
         ("The council checks the file", "Incomplete applications are sent back. An acknowledgement slip lets you track the case, but it is not a license."),  # P7 P8 S5
         ("Inspection and decision", "The council may inspect the premise. A committee then approves, rejects or defers the application."),  # S5 P8 D14
         ("Pay and display", "Once approved, pay the license fee and display the license at the premise at all times."),  # P6 D9 L5
         ("Renew on time", "We keep track of your renewal date and remind you.")],
  notes=["A license covers only the activities printed on it. In Kuala Lumpur, running another activity at the premise is an offence.",  # D24
         "DBKL’s stated reasons for refusal include unapproved renovations, fire-safety shortfalls and noise. It helps to sort these out first.",  # D14
         "In Kuala Lumpur a license is tied to one address and can’t be moved with you."]),  # D12
 "zh": dict(
  glance=[("马来文名称", "Lesen Premis Perniagaan（营业场所执照）；连同招牌一起申请时称为综合执照 Lesen Komposit"),
   ("审批机构", "所属市政局的执照部门，例如 DBKL、MBPJ、MBSA 或 MBSJ"),
   ("工厂", "同样由市政局发出，归入制造或工业类别"),
   ("其他相关部门", "SSM、国家语文出版局（招牌文字）、市政局的规划与建筑部门；部分行业还涉及消防局（Bomba）或环境局")],
  when=["在场所开始营业或生产之前", "开设分店或搬迁到新地址时", "增加新的营业项目时", "公司名称、股权或招牌有更改时", "每次执照到期更新时。在吉隆坡，须在到期前 60 天内申请"],
  fine="RM2,000",
  without="在吉隆坡，无执照经营场所，一经定罪可罚款最高 RM2,000、监禁最长一年，或两者兼施；定罪后仍继续违规，每天可另罚最高 RM200。",
  docs=[("业主与公司资料", ["业主或董事的身份证（或护照）副本", "SSM 注册文件，列明公司资料及业主或董事", "申请人护照型照片（莎阿南及梳邦再也）"]),
        ("场所资料", ["场所内外的彩色照片。DBKL 要求内外各两张，4R 尺寸", "租约或产权证明（雪兰莪市政局）", "附尺寸的平面图（雪兰莪市政局）", "位置图，以及建筑物的 CF 或 CCC（莎阿南及梳邦再也）",
          "最新的门牌税单及收据（莎阿南）", "隔间、遮阳棚或装修的批准文件（八打灵再也、莎阿南及梳邦再也）"]),
        ("招牌资料", ["附尺寸的彩色招牌设计图，并经国家语文出版局审核", "招牌安装位置的照片"]),
        ("只适用于部分行业及工厂", ["所属行业的主管部门批准，例如诊所、补习中心、托儿所或货币兑换商", "如储存或处理易燃或危险物品：消防局或环境局的信件",
          "吉隆坡：独立地段、独立式建筑或更改用途时，须有发展准令（Development Order）", "八打灵再也：从事制造、加工或包装，须有废物处理承包商的委任信"])],
  steps=[("检查场所", "确认地址属于哪个市政局，以及建筑物是否可用于您的行业。"), ("准备文件", "申请前先备齐以上文件，包括行业所需的批准信。"),
         ("提交申请", "DBKL 和 MBPJ 通过 eLesen 系统接受网上申请，场所与招牌一并提交。"), ("市政局审核文件", "资料不全的申请会被退回。收件回执可用来查询进度，但并不是执照。"),
         ("检查与决定", "市政局可能到场检查，再由委员会批准、拒绝或展延申请。"), ("缴费与展示", "获批后缴付执照费，并在场所内长期展示执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")],
  notes=["执照只涵盖所列明的营业项目。在吉隆坡，在场所内经营其他项目属于违法。", "DBKL 列出的拒批原因包括未经批准的装修、消防安全不足及噪音，建议先处理好再申请。", "在吉隆坡，执照只适用于一个地址，不能随您搬迁。"]),
}

DETAIL["entertainment"] = {
 "en": dict(
  glance=[  # E17 E30 L12 E1 E6 E29 L5 L18 L28 L21 L31 E24
   ("Malay name", "Lesen Hiburan (entertainment) and Lesen Minuman Keras (liquor)"),
   ("Entertainment", "Issued by DBKL in Kuala Lumpur, and by your local council in Selangor"),
   ("Liquor", "Decided by the Excise Licensing Board for your area. You apply through DBKL in Kuala Lumpur, or for Klang at the District and Land Office"),
   ("Also involved", "Customs and the police for liquor, and PUSPAL for foreign artists")],
  when=["You plan live music, singing, dancing, games, screenings or a short event the public can attend",  # E2 E17
        "You are opening a new venue. In Kuala Lumpur the premise must already have its business license",  # E17
        "You sell or serve alcohol in a restaurant, pub, bar or café, by retail or by wholesale",  # L1 L12
        "You serve alcohol at a one-off event in Kuala Lumpur, which needs a temporary license",  # L27
        "The business is moving or changing hands"],  # E11 L19
  fine="RM50,000",
  without="In Kuala Lumpur, entertainment without a license can bring a fine of RM10,000 to RM50,000, up to five years in jail, or both. Selling liquor without a license can bring a fine of up to RM50,000.",  # E4 L11
  docs=[("Entertainment license", [
          "Valid business license for the premise",  # E17
          "Completed application form, IC copy and passport photos of the applicant",  # E31
          "SSM and company registration papers",  # E31
          "Proof you may use the premise, such as the tenancy agreement with the owner’s consent",  # E31
          "Location plan, floor sketch plan, and photos inside and outside",  # E31
          "For a stage or tent: structure plan and an engineer’s certificate",  # E32
          "For shows: organiser and performer list, synopsis and song list",  # E33 E8
          "For foreign artists in Kuala Lumpur: PUSPAL approval first"]),  # E24
        ("Liquor license", [
          "Copy of the business license for the premise",  # L16 L29
          "IC copy and passport photos of the applicant. DBKL asks for four photos",  # L16
          "SSM and company documents. DBKL asks for Forms 24 and 49 for companies",  # L16
          "Photos of the premise inside and outside, including where the liquor is sold",  # L16
          "Kuala Lumpur: twelve newspaper cuttings of your application notice, and an A0 notice shown at the premise",  # L17
          "Klang: an 8 ft x 4 ft notice banner at the premise, with the council’s banner permit"])],  # L30
  steps=[("Get the business license first", "Both applications ask for a copy of the premise’s business license."),
         ("Check that the premise qualifies", "In Kuala Lumpur, liquor premises must be 100 metres from housing and must not face a school, hospital, police station or place of worship."),  # L22
         ("Give public notice", "For liquor, the application is announced in the newspapers and at the premise in Kuala Lumpur, or on a banner in Klang."),  # L17 L30
         ("Submit the application", "It goes to DBKL’s licensing counter in Kuala Lumpur, or for liquor in Klang to the District and Land Office."),  # L18 L28
         ("Attend the screening", "DBKL’s liquor applicants attend a Customs and police interview within 14 days of applying."),  # L21
         ("Wait for the decision", "The Excise Licensing Board decides on liquor, and DBKL on entertainment in Kuala Lumpur. Either may add conditions."),  # E6 L5 L6
         ("Pay, display and renew", "The license is issued once the fee is paid. DBKL’s liquor renewals must be filed at least four weeks before expiry.")],  # E9 E12 L20
  notes=["In Kuala Lumpur the liquor applicant must be 21 or older and non-Muslim.",  # L14
         "Since 1 October 2021, DBKL no longer allows new liquor licenses at sundry shops, convenience stores or Chinese medicine shops. Retail is limited to supermarkets and hypermarkets.",  # L23
         "In Kuala Lumpur, don’t advertise the event or sell tickets before the entertainment license is granted. It is a separate offence.",  # E14
         "Each council publishes its own checklist for entertainment. We’ll confirm the one that applies to your premise."]),
 "zh": dict(
  glance=[("马来文名称", "Lesen Hiburan（娱乐执照）与 Lesen Minuman Keras（酒类执照）"), ("娱乐执照", "吉隆坡由 DBKL 发出，雪兰莪由所属市政局发出"),
   ("酒类执照", "由所属地区的国产税执照局（Lembaga Pelesenan Eksais）决定。吉隆坡向 DBKL 申请，巴生则向县土地局申请"), ("其他相关部门", "酒类涉及关税局及警方；外国艺人演出涉及 PUSPAL")],
  when=["举办公众可参加的现场音乐、歌唱、舞蹈、游戏、放映或短期活动", "开设新场所。在吉隆坡，场所必须先有营业执照", "在餐厅、酒馆、酒吧或咖啡馆售卖或提供酒类，或零售、批发酒类", "在吉隆坡的一次性活动中提供酒类，须申请临时执照", "生意搬迁或转手时"],
  fine="RM50,000",
  without="在吉隆坡，无执照举办娱乐活动可罚款 RM10,000 至 RM50,000、监禁最长五年，或两者兼施；无执照售酒可罚款最高 RM50,000。",
  docs=[("娱乐执照", ["场所的有效营业执照", "填妥的申请表格、申请人身份证副本及护照型照片", "SSM 及公司注册文件", "可使用该场所的证明，例如租约及业主同意书", "位置图、平面草图，以及场所内外照片",
          "如搭建舞台或帐篷：结构图及工程师证明", "如属演出：主办方与表演者名单、内容简介及歌单", "吉隆坡的外国艺人演出：须先取得 PUSPAL 批准"]),
        ("酒类执照", ["场所的营业执照副本", "申请人身份证副本及护照型照片。DBKL 要求四张", "SSM 及公司文件。DBKL 要求公司提供 Form 24 及 Form 49", "场所内外照片，包括售酒区域",
          "吉隆坡：十二份申请通告的剪报，以及在场所展示的 A0 通告", "巴生：在场所悬挂 8 尺 x 4 尺的通告布条，并须有市政局的布条准证"])],
  steps=[("先取得营业执照", "两种申请都需要场所的营业执照副本。"), ("检查场所是否符合条件", "在吉隆坡，售酒场所须距离住宅区 100 米，并且不可面向学校、医院、警察局或宗教场所。"),
         ("刊登公告", "申请酒类执照时，吉隆坡须在报章刊登并在场所展示通告；巴生则须悬挂布条。"), ("提交申请", "吉隆坡向 DBKL 执照柜台提交；巴生的酒类申请向县土地局提交。"),
         ("出席面试", "DBKL 的酒类申请人须在申请后 14 天内出席关税局及警方的面试。"), ("等待决定", "酒类由国产税执照局决定；吉隆坡的娱乐执照由 DBKL 决定。两者都可附加条件。"),
         ("缴费、展示与更新", "缴费后即发出执照。DBKL 的酒类执照须在到期前至少四星期申请更新。")],
  notes=["在吉隆坡，酒类执照申请人必须年满 21 岁，且为非穆斯林。", "自2021年10月1日起，DBKL 不再批准杂货店、便利店及中药店的新酒类执照，零售只限超级市场及霸级市场。",
         "在吉隆坡，娱乐执照获批前请勿宣传活动或售票，否则属另一项违法行为。", "各市政局的娱乐执照清单不同，我们会为您确认适用的清单。"]),
}

DETAIL["advertisement"] = {
 "en": dict(
  glance=[  # A01 A27 A19 A21 A20 A30
   ("Malay name", "Lesen Iklan (advertisement license)"),
   ("Issued by", "The licensing department of your local council"),
   ("Checked first by", "Dewan Bahasa dan Pustaka (DBP), which verifies the wording. The council decides the license"),
   ("Large structures", "Also need engineer-certified structure plans, and may involve the council’s building and planning departments"),
   ("Petaling Jaya", "The shop signboard is part of the composite business license, not a separate application")],
  when=["You are putting up a signboard for a business premise",  # A02 A03
        "You are putting up a billboard, LED screen or other outdoor display",  # A03 A08
        "You want a temporary banner or other short-term display",  # A03 A13
        "You are changing the design of an approved sign (Petaling Jaya and Kuala Langat)",  # A35 A44
        "You are closing a public road for an event in Kuala Lumpur, which needs a separate permit"],  # A48
  without="Council by-laws prohibit displaying an advertisement without a license. A council can also cancel a license when its conditions are broken, as Petaling Jaya’s conditions state.",  # A49 A36
  docs=[("Shop signboard", [
          "SSM registration papers with owner or director details",  # A05 A28
          "Copy of the applicant’s IC or passport",  # A05 A28
          "Colour design of the sign, verified by DBP",  # A05 A29
          "Photo of where the sign will go, and a location plan",  # A05
          "Kuala Lumpur: copy of the valid business license for the premise",  # A06
          "Petaling Jaya: stamped tenancy agreement, floor plan with measurements, and photos inside and outside",  # A28
          "Approval from the agency for your trade, such as a clinic, tuition centre, nursery or money changer"]),  # A07
        ("Billboards and LED screens", [
          "Everything listed for a shop signboard",
          "Kuala Lumpur: land title copy certified by a Commissioner for Oaths, and the latest quit rent or assessment receipt",  # A08
          "Kuala Lumpur: structure plan certified by a qualified engineer",  # A08
          "Consent letter or rental agreement for the site",  # DBKL page, re-read 2026-12-23
          "Kuala Lumpur: public liability insurance for structures 40 feet or longer"])],  # A46
  steps=[("Check the wording", "Bahasa Melayu must come first in size, colour and position. Registered trademarks and company names can stay as they are."),  # A22 A23 A29
         ("Get DBP verification", "The design is submitted to DBP online. DBP checks the language only."),  # A20 A26
         ("Prepare the documents", "Billboards and LED screens also need engineer-certified structure plans."),  # A08
         ("Apply to the council", "In Kuala Lumpur and Petaling Jaya this is done online through eLesen."),  # A17 A31
         ("Pay and collect the license", "Once approved, the fee and any deposit are paid before the license is issued."),  # A34
         ("Renew on time", "We keep track of your renewal date and remind you.")],
  notes=["DBKL does not allow commercial bunting anywhere in Kuala Lumpur.",  # A12, re-read 2026-12-23
         "Banners in Kuala Lumpur must not be hung between trees, lamp posts or overhead bridges.",  # A13, re-read 2026-12-23
         "In Petaling Jaya, Bahasa Malaysia lettering must be 30% larger than other languages on the sign."]),  # A29
 "zh": dict(
  glance=[("马来文名称", "Lesen Iklan（广告执照）"), ("审批机构", "所属市政局的执照部门"), ("事先审核", "国家语文出版局（DBP）审核文字，执照则由市政局决定"),
   ("大型结构", "另须工程师认证的结构图，并可能涉及市政局的建筑及规划部门"), ("八打灵再也", "店铺招牌属于综合营业执照的一部分，不单独申请")],
  when=["为营业场所安装招牌", "安装广告牌、LED 屏幕或其他户外展示", "悬挂临时横幅或其他短期展示", "更改已获批招牌的设计（八打灵再也及瓜拉冷岳）", "在吉隆坡为活动封路，须另外申请准证"],
  without="市政局条例禁止无执照展示广告。违反执照条件时，市政局也可取消执照，八打灵再也的条件已列明这一点。",
  docs=[("店铺招牌", ["SSM 注册文件，列明业主或董事资料", "申请人身份证或护照副本", "经 DBP 审核的彩色招牌设计图", "安装位置的照片及位置图", "吉隆坡：场所的有效营业执照副本",
          "八打灵再也：已盖印花的租约、附尺寸的平面图，以及场所内外照片", "所属行业的主管部门批准，例如诊所、补习中心、托儿所或货币兑换商"]),
        ("广告牌与 LED 屏幕", ["店铺招牌所需的全部文件", "吉隆坡：经宣誓官认证的地契副本，以及最新的地税或门牌税收据", "吉隆坡：经合格工程师认证的结构图", "场地的同意书或租约", "吉隆坡：长度 40 尺或以上的结构，须有公共责任保险"])],
  steps=[("检查文字", "国文（马来文）在大小、颜色及位置上必须最显眼。已注册的商标及公司名称可保持原样。"), ("取得 DBP 审核", "设计图通过网上提交给 DBP。DBP 只审核语文。"),
         ("准备文件", "广告牌及 LED 屏幕另须工程师认证的结构图。"), ("向市政局申请", "吉隆坡及八打灵再也通过 eLesen 系统网上申请。"),
         ("缴费并领取执照", "获批后，先缴付费用及押金（如有），才发出执照。"), ("准时更新", "我们会记录您的更新日期并提醒您。")],
  notes=["DBKL 不允许在吉隆坡任何地方悬挂商业布条（bunting）。", "在吉隆坡，横幅不可悬挂在树木、灯柱或天桥之间。", "在八打灵再也，招牌上的马来文字体必须比其他语文大 30%。"]),
}
