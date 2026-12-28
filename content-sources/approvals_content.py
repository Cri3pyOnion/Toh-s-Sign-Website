"""Pages for food, trade and import approvals, one per approval, in English and Chinese.
Written from the official rules in force on 28 December 2026 (JAKIM, MOH, KPDN, Customs, MAQIS). Recheck the figures from time to time.
Same format as detail_content.py; official fees are left out. FAQ_APPROVALS joins FAQ in faq_content.py."""

APPROVALS = [
 # ------------------------------------------------------------------ HALAL
 dict(id="license-halal", art="l-food",
  en=dict(name="Halal certification",
   lead="For food, restaurants, cosmetics and other products that will carry the Malaysian halal logo. We prepare your documents, your records and your team for the audit.",
   wa="Hi Toh’s Sign, I’d like help with halal certification. My product or business is: ",
   docs_lead="The list depends on the scheme you apply under. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Halal certification confirms that a product, premises or service meets Malaysian halal requirements. It is voluntary, but you need it to use the Malaysian halal logo.", "The halal authority deals directly with the applicant, so the application stays in your company’s name. We get everything ready for it."]),
      ("rows", [("Malay name", "Sijil Pengesahan Halal Malaysia (SPHM)"), ("Issued by", "JAKIM, or the Islamic religious authority of your state"), ("Apply through", "MYeHALAL, online"), ("Usual time", "JAKIM’s target is 30 working days for eligible applications"), ("Valid for", "Two years for food products and food premises. Three years for cosmetics, pharmaceuticals, consumer goods, logistics, contract manufacturing and medical devices. One year for slaughterhouses")]),
      ("fine", ("RM5,000,000", "For a company that falsely describes its food or goods as halal. A person faces up to RM1,000,000, up to three years in jail, or both."))]),
    ("who", None, [("ticks", ["Food and drink makers, repackers, central kitchens and brand owners", "Restaurants, cafés, bakeries, canteens, caterers, hotels, kiosks and food trucks", "Makers of cosmetics, pharmaceuticals, consumer goods and medical devices", "Contract manufacturers, slaughterhouses, and transport, warehouse and retail operators"])]),
    ("before", "Before you can apply", [("ticks", ["The business has been fully operating for at least three months, or one month at the new site after a move.", "SSM registration, the council license and, for food, the Ministry of Health premises registration are valid.", "Only halal products are handled there, and you apply for every product or menu still made there.", "You have the Muslim staff required. A restaurant or café needs at least one permanent Malaysian Muslim worker in every shift. A medium or large factory needs at least two in processing.", "A halal control system is running, with at least three months of records. Larger companies also need a Halal Executive and an internal halal committee.", "Food handlers are trained and have a valid typhoid vaccination."])]),
    ("handle", None, [("ticks", ["Checking whether your product, menu, name and premises are eligible", "Choosing the right scheme", "Preparing the documents and the raw material list", "Setting up the halal records and control system", "Getting your team ready for the audit, and helping you answer any findings", "Reminding you before the renewal window opens"])]),
    ("docs", None, [("docs", [
      ("Company", ["SSM certificate", "Council license, or a support letter from a government agency", "Ministry of Health premises registration, for food", "Latest financial statements", "IC copies and employment letters of your Muslim staff"]),
      ("Product or menu", ["Halal certificates or specifications for every raw material", "Processing flow chart", "Product labels", "Contract manufacturing agreement, if another factory makes it", "DNA test certificate, for capsules, gelatin, collagen and marshmallow"])])]),
    ("steps", None, [("steps", [("Check eligibility", "We look at the product, the name, the premises and the staffing first."), ("Open the MYeHALAL account", "The account belongs to your company."), ("Apply under the right scheme", "The supporting documents must follow within five working days."), ("Pay the fee letter", "It must be paid within 14 working days, or the application is rejected."), ("Audit", "At least two officers visit the premises and may take samples."), ("Fix any findings", "They must be corrected by the date the officers give."), ("Panel decision", "The certificate is issued within five working days of the approval.")])]),
    ("know", None, [("ticks", ["Names such as bak kut teh, bacon, ham, beer or char siew cannot be certified, and the word “halal” cannot be part of a name.", "Premises that also serve non-halal food, or a hotel with a kitchen that serves pork, are not eligible.", "New products, menus or outlets cannot be added in a renewal. They need their own application.", "The halal rules were updated on 1 April 2026."])]),
   ]),
  zh=dict(name="Halal 清真认证",
   lead="适用于要使用马来西亚清真标志的食品、餐厅、化妆品及其他产品。我们协助您备妥文件和记录，并让团队为审核做好准备。",
   wa="您好 Toh’s Sign，我想咨询 Halal 清真认证。我的产品或业务是：",
   docs_lead="清单取决于您申请的类别。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["清真认证确认产品、场所或服务符合马来西亚的清真要求。认证属自愿性质，但必须取得认证才可使用马来西亚清真标志。", "清真主管机构只与申请人直接往来，所以申请以贵公司的名义提出，我们负责把一切准备妥当。"]),
      ("rows", [("马来文名称", "Sijil Pengesahan Halal Malaysia（SPHM）"), ("审批机构", "JAKIM，或您所在州属的宗教机构"), ("申请平台", "MYeHALAL 网上系统"), ("一般所需时间", "符合条件的申请，JAKIM 的目标为 30 个工作日"), ("有效期", "食品及餐饮场所两年；化妆品、药品、消费品、物流、代工及医疗器材三年；屠宰场一年")]),
      ("fine", ("RM5,000,000", "适用于虚假声称食品或货品为清真的公司。个人可罚款最高 RM1,000,000、监禁最长三年，或两者兼施。"))]),
    ("who", None, [("ticks", ["食品与饮料制造商、重新包装商、中央厨房及品牌持有人", "餐厅、咖啡馆、烘焙店、食堂、餐饮承办商、酒店、小食亭及餐车", "化妆品、药品、消费品及医疗器材制造商", "代工厂、屠宰场，以及运输、仓储和零售业者"])]),
    ("before", "申请前须符合的条件", [("ticks", ["业务已全面营运至少三个月；若搬迁，则在新地点营运至少一个月。", "SSM 注册、市政局执照，以及食品业所需的卫生部场所登记均有效。", "场所内只处理清真产品，并须为仍在该处生产的所有产品或菜单提出申请。", "聘有所需的穆斯林员工。餐厅或咖啡馆每班至少一名马来西亚籍穆斯林长期员工；中型或大型工厂的加工部门至少两名。", "清真管控制度已在运作，并有至少三个月的记录。较大型公司还需要清真执行员及内部清真委员会。", "食品处理员已受训，并持有有效的伤寒疫苗接种。"])]),
    ("handle", None, [("ticks", ["检查产品、菜单、名称和场所是否符合资格", "选择正确的申请类别", "准备文件和原料清单", "建立清真记录与管控制度", "协助团队准备审核，并回应审核发现", "在续期期限开始前提醒您"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["SSM 证书", "市政局执照，或政府部门的支持信", "卫生部场所登记（食品业）", "最新财务报表", "穆斯林员工的身份证副本及雇佣证明信"]),
      ("产品或菜单", ["每种原料的清真证书或规格说明", "加工流程图", "产品标签", "代工协议（如由其他工厂生产）", "DNA 检测证书（胶囊、明胶、胶原蛋白及棉花糖）"])])]),
    ("steps", None, [("steps", [("检查资格", "我们先查看产品、名称、场所和人手。"), ("开设 MYeHALAL 户口", "户口属于贵公司。"), ("按正确类别申请", "证明文件须在五个工作日内提交。"), ("缴付费用通知", "须在 14 个工作日内缴付，否则申请会被拒绝。"), ("现场审核", "至少两名官员到场检查，并可能抽取样本。"), ("改正审核发现", "须在官员指定的日期前改正。"), ("评审小组决定", "获批后五个工作日内发出证书。")])]),
    ("know", None, [("ticks", ["名称含肉骨茶、培根、火腿、啤酒或叉烧等字眼的产品不能认证，名称中也不能使用“halal”一词。", "同时供应非清真食物的场所，或设有猪肉厨房的酒店，不符合资格。", "续期时不能加入新产品、菜单或分店，须另外申请。", "清真认证的规定已于 2026 年 4 月 1 日更新。"])]),
   ])),

 # ------------------------------------------------------------------ HACCP
 dict(id="license-haccp", art="l-haccp",
  en=dict(name="HACCP certification",
   lead="For food makers whose buyers, supermarkets or export markets ask for proof of food safety. We prepare the manual, the records and the application.",
   wa="Hi Toh’s Sign, I’d like help with HACCP certification. My food product is: ",
   docs_lead="This is the list for the Ministry of Health scheme. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["HACCP shows that you have found the food safety hazards in your process and control them at the critical points. It is certified for each product or food category, not for the whole company."]),
      ("rows", [("Full name", "Hazard Analysis and Critical Control Point"), ("Issued by", "The Ministry of Health, or an accredited private certification body"), ("Standard", "MS 1480"), ("Valid for", "Three years under the Ministry of Health scheme, with at least one surveillance audit"), ("Comes with it", "Ministry of Health HACCP holders are also recognised for GMP and MeSTI, with no separate audit")])]),
    ("who", None, [("ticks", ["Food factories whose buyers or supermarkets ask for it", "Food exporters whose market requires it, or who need health certificates", "Central kitchens that want a recognised food safety system"])]),
    ("handle", None, [("ticks", ["Checking which certification route your buyer or export market accepts", "Preparing the HACCP manual and hazard analysis", "Setting up the records you need before the audit", "Preparing and following up the application", "Helping you answer the audit findings", "Keeping track of surveillance and renewal dates"])]),
    ("docs", None, [("docs", [
      ("Company", ["Ministry of Health premises registration", "SSM registration", "Council license", "Audited accounts, or a bank statement if the company is under a year old", "Ministry of Health license first, for bottled water, mineral water or ice"]),
      ("Food safety", ["Signed and dated HACCP manual", "Process flow chart and product descriptions", "Hazard analysis and HACCP plan", "At least three months of records showing the system in use"])])]),
    ("steps", None, [("steps", [("Build the system", "We prepare the manual, and your team keeps records for at least three months."), ("Apply through FoSIM", "This is the Ministry of Health’s online system. Missing documents must be sent within 14 working days."), ("Pay the quotation", "It must be paid within one month."), ("Document audit", "The auditors check the manual first."), ("On-site audit", "It must take place during real production. A mock run is not accepted."), ("Reply to the findings", "You reply within two weeks."), ("Decision", "The committee decides, then the certificate is issued.")])]),
    ("know", None, [("ticks", ["MS 1480 was updated in October 2025. Accredited certificates to the 2019 version are accepted until 24 October 2027.", "Apply to renew at least six months before the certificate expires. After that you start again.", "Moving the premises ends a Ministry of Health certificate."])]),
   ]),
  zh=dict(name="HACCP 认证",
   lead="适用于买家、超市或出口市场要求食品安全证明的食品制造商。我们准备手册、记录和申请。",
   wa="您好 Toh’s Sign，我想咨询 HACCP 认证。我的食品产品是：",
   docs_lead="以下为卫生部认证计划的清单。我们会在免费咨询时确认您的清单。",
   sections=[
    ("glance", None, [
      ("p", ["HACCP 证明您已找出生产流程中的食品安全危害，并在关键点加以控制。认证按产品或食品类别发出，并非涵盖整家公司。"]),
      ("rows", [("全称", "危害分析与关键控制点（Hazard Analysis and Critical Control Point）"), ("审批机构", "卫生部，或获认可的私人认证机构"), ("标准", "MS 1480"), ("有效期", "卫生部计划为三年，期间至少一次监督审核"), ("一并取得", "持有卫生部 HACCP 认证者，同时获承认符合 GMP 及 MeSTI，无须另外审核")])]),
    ("who", None, [("ticks", ["买家或超市要求认证的食品工厂", "出口市场有此要求，或需要卫生证书的食品出口商", "希望建立获认可食品安全制度的中央厨房"])]),
    ("handle", None, [("ticks", ["确认您的买家或出口市场接受哪一种认证途径", "准备 HACCP 手册和危害分析", "建立审核前所需的记录", "准备并跟进申请", "协助您回应审核发现", "跟踪监督审核和续期日期"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["卫生部场所登记", "SSM 注册", "市政局执照", "经审计的账目；公司成立未满一年则提供银行月结单", "瓶装水、矿泉水或冰块须先取得卫生部执照"]),
      ("食品安全", ["已签名并注明日期的 HACCP 手册", "加工流程图及产品说明", "危害分析及 HACCP 计划", "至少三个月的制度运作记录"])])]),
    ("steps", None, [("steps", [("建立制度", "我们准备手册，您的团队保存至少三个月的记录。"), ("通过 FoSIM 申请", "这是卫生部的网上系统。欠缺的文件须在 14 个工作日内补交。"), ("缴付报价费用", "须在一个月内缴付。"), ("文件审核", "审核员先检查手册。"), ("现场审核", "必须在实际生产时进行，不接受模拟生产。"), ("回应审核发现", "须在两个星期内回复。"), ("决定", "委员会作出决定后发出证书。")])]),
    ("know", None, [("ticks", ["MS 1480 已于 2025 年 10 月更新。按 2019 年版本发出的认可证书，可沿用至 2027 年 10 月 24 日。", "须在证书到期前至少六个月申请续期，过期则须重新申请。", "搬迁场所后，卫生部的证书即告失效。"])]),
   ])),

 # ------------------------------------------------------------------ GMP
 dict(id="license-gmp", art="l-gmp",
  en=dict(name="GMP certification (food)",
   lead="For food factories that want recognised proof of clean, controlled production. We prepare the manual, the records and the application.",
   wa="Hi Toh’s Sign, I’d like help with GMP certification for food. My product is: ",
   docs_lead="This is the list for the Ministry of Health scheme. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["GMP covers how the whole premises are run: the building, cleaning, pest control, staff hygiene, storage and transport."]),
      ("rows", [("Full name", "Good Manufacturing Practice"), ("Issued by", "The Ministry of Health, or an accredited private certification body"), ("Standard", "MS 1514"), ("Valid for", "Three years under the Ministry of Health scheme, with at least one surveillance audit")])]),
    ("who", None, [("ticks", ["Food factories that want recognised proof of hygiene controls", "Makers whose buyers or supermarkets ask for GMP", "Businesses preparing for [[license-haccp]]"])]),
    ("handle", None, [("ticks", ["Checking the premises against the GMP requirements", "Preparing the GMP manual", "Setting up cleaning, pest control, training and traceability records", "Preparing and following up the application", "Helping you answer the audit findings", "Keeping track of surveillance and renewal dates"])]),
    ("docs", None, [("docs", [
      ("Company", ["Ministry of Health premises registration", "SSM registration", "Council license", "Audited accounts, or a bank statement if the company is under a year old"]),
      ("Hygiene and production", ["GMP manual", "Premises layout", "Cleaning, maintenance, pest control and waste records", "Staff training and hygiene records", "Traceability and recall plan", "At least three months of records showing the system in use"])])]),
    ("steps", None, [("steps", [("Check the premises", "We compare your layout and routines with the requirements."), ("Build the system", "We prepare the manual, and your team keeps records for at least three months."), ("Apply through FoSIM", "This is the Ministry of Health’s online system."), ("Pay the quotation", "It must be paid within one month."), ("Audit", "The auditors check the manual, then visit during real production."), ("Reply to the findings", "You reply within two weeks."), ("Decision", "The committee decides, then the certificate is issued.")])]),
    ("know", None, [("ticks", ["Cosmetics, medicines and supplements follow a different GMP under NPRA. See [[license-cosmetic]].", "Apply to renew at least six months before the certificate expires."])]),
   ]),
  zh=dict(name="GMP 认证（食品）",
   lead="适用于希望证明生产过程清洁、受控的食品工厂。我们准备手册、记录和申请。",
   wa="您好 Toh’s Sign，我想咨询食品 GMP 认证。我的产品是：",
   docs_lead="以下为卫生部认证计划的清单。我们会在免费咨询时确认您的清单。",
   sections=[
    ("glance", None, [
      ("p", ["GMP 涵盖整个场所的运作方式：建筑、清洁、虫害防治、员工卫生、储存及运输。"]),
      ("rows", [("全称", "良好生产规范（Good Manufacturing Practice）"), ("审批机构", "卫生部，或获认可的私人认证机构"), ("标准", "MS 1514"), ("有效期", "卫生部计划为三年，期间至少一次监督审核")])]),
    ("who", None, [("ticks", ["希望取得卫生管控认可证明的食品工厂", "买家或超市要求 GMP 的制造商", "准备申请[[license-haccp]]的企业"])]),
    ("handle", None, [("ticks", ["按 GMP 要求检查场所", "准备 GMP 手册", "建立清洁、虫害防治、培训及追溯记录", "准备并跟进申请", "协助您回应审核发现", "跟踪监督审核和续期日期"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["卫生部场所登记", "SSM 注册", "市政局执照", "经审计的账目；公司成立未满一年则提供银行月结单"]),
      ("卫生与生产", ["GMP 手册", "场所平面图", "清洁、维修、虫害防治及废物处理记录", "员工培训及卫生记录", "追溯与回收计划", "至少三个月的制度运作记录"])])]),
    ("steps", None, [("steps", [("检查场所", "我们把您的布局和日常作业与要求对照。"), ("建立制度", "我们准备手册，您的团队保存至少三个月的记录。"), ("通过 FoSIM 申请", "这是卫生部的网上系统。"), ("缴付报价费用", "须在一个月内缴付。"), ("审核", "审核员先检查手册，再于实际生产时到场检查。"), ("回应审核发现", "须在两个星期内回复。"), ("决定", "委员会作出决定后发出证书。")])]),
    ("know", None, [("ticks", ["化妆品、药品和保健品适用 NPRA 的另一套 GMP，请参阅[[license-cosmetic]]。", "须在证书到期前至少六个月申请续期。"])]),
   ])),

 # ------------------------------------------------------------------ MeSTI
 dict(id="license-mesti", art="l-mesti",
  en=dict(name="MeSTI and food premises registration",
   lead="For anyone who makes, packs or sells food. We register the premises with the Ministry of Health and prepare food makers for MeSTI.",
   wa="Hi Toh’s Sign, I’d like help with MeSTI or food premises registration. My food business is: ",
   docs_lead="This is the list for MeSTI. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Any premises that manufacture food must have a food safety assurance programme. MeSTI is the Ministry of Health’s entry-level way to meet that rule. HACCP and GMP also meet it.", "Premises registration is separate. Factories, caterers, restaurants, stalls and vehicles selling ready-to-eat food all need it."]),
      ("rows", [("Malay name", "Makanan Selamat Tanggungjawab Industri (MeSTI)"), ("Issued by", "The Ministry of Health"), ("Apply through", "FoSIM, the Ministry of Health’s online system"), ("Usual time", "13 days for MeSTI, or 7 days on the fast track, not counting any coaching period"), ("Valid for", "Three years for MeSTI, checked at least once a year. Three years for premises registration")]),
      ("fine", ("RM10,000", "For manufacturing food without a food safety assurance programme, or for not registering a food premises. The other penalty is up to two years in jail."))]),
    ("who", None, [("ticks", ["MeSTI: small and medium food makers, packers and repackers", "Premises registration: food factories, caterers, central kitchens, restaurants, canteens, stalls and food trucks", "Home-based catering also has to register its premises"])]),
    ("handle", None, [("ticks", ["Food premises registration and renewal", "Checking your premises against the ten areas MeSTI looks at", "Preparing the forms, flow chart and records", "Submitting and following up the application", "Helping you correct the audit findings", "Keeping track of training, vaccination and renewal dates"])]),
    ("docs", None, [("docs", [(None, ["Ministry of Health premises registration slip", "SSM certificate", "Council license", "Processing flow chart", "List of products and brands", "Names and addresses of contract manufacturers, if any", "HACCP or GMP certificate, if you have one", "Ministry of Health license, for bottled water or ice"])])]),
    ("steps", "How MeSTI works", [("steps", [("Register the premises", "The company, the premises and the products go into FoSIM first."), ("Submit the application", "We send it with the supporting documents."), ("Audit", "The State Health Department agrees a date and visits."), ("Coaching, if you are not ready", "The department can coach you for up to six months."), ("Correct the findings", "This must be done within three months of the audit."), ("Approval", "The MeSTI committee at the Ministry of Health approves the certificate.")])]),
    ("know", None, [("ticks", ["Food handlers must complete recognised training and be vaccinated, and the employer must keep the records.", "Since 1 December 2026, anyone who runs or supervises mass catering also needs a food service supervision training certificate.", "Renew MeSTI within the three months before it expires, and the premises registration at least 30 days before.", "A move ends the MeSTI certificate. Tell the ministry about a new company name, a major renovation or a new process."])]),
   ]),
  zh=dict(name="MeSTI 与食品场所登记",
   lead="适用于制造、包装或售卖食品的业者。我们为场所向卫生部登记，并协助食品制造商准备 MeSTI。",
   wa="您好 Toh’s Sign，我想咨询 MeSTI 或食品场所登记。我的食品业务是：",
   docs_lead="以下为 MeSTI 的清单。我们会在免费咨询时确认您的清单。",
   sections=[
    ("glance", None, [
      ("p", ["所有制造食品的场所都必须有食品安全保证计划。MeSTI 是卫生部为符合此规定而设的入门级认证；HACCP 和 GMP 同样符合要求。", "场所登记则是另一项手续。工厂、餐饮承办商、餐厅、摊位，以及售卖即食食品的车辆都需要登记。"]),
      ("rows", [("马来文名称", "Makanan Selamat Tanggungjawab Industri（MeSTI）"), ("审批机构", "卫生部"), ("申请平台", "FoSIM，卫生部的网上系统"), ("一般所需时间", "MeSTI 为 13 天，快速通道为 7 天，不包括辅导期"), ("有效期", "MeSTI 为三年，每年至少检查一次；场所登记为三年")]),
      ("fine", ("RM10,000", "适用于没有食品安全保证计划而制造食品，或没有登记食品场所。或监禁最长两年。"))]),
    ("who", None, [("ticks", ["MeSTI：中小型食品制造商、包装商及重新包装商", "场所登记：食品工厂、餐饮承办商、中央厨房、餐厅、食堂、摊位及餐车", "在家经营的餐饮承办也必须登记场所"])]),
    ("handle", None, [("ticks", ["食品场所登记及续期", "按 MeSTI 的十个检查范围检查您的场所", "准备表格、流程图和记录", "提交并跟进申请", "协助您改正审核发现", "跟踪培训、疫苗接种及续期日期"])]),
    ("docs", None, [("docs", [(None, ["卫生部场所登记单", "SSM 证书", "市政局执照", "加工流程图", "产品及品牌清单", "代工厂的名称和地址（如有）", "HACCP 或 GMP 证书（如有）", "瓶装水或冰块的卫生部执照"])])]),
    ("steps", "MeSTI 申请流程", [("steps", [("登记场所", "先在 FoSIM 登记公司、场所和产品。"), ("提交申请", "我们连同证明文件一起提交。"), ("审核", "州卫生局商定日期后到场检查。"), ("辅导（如尚未准备好）", "卫生局可提供最长六个月的辅导。"), ("改正审核发现", "须在审核后三个月内完成。"), ("批准", "由卫生部的 MeSTI 委员会批准证书。")])]),
    ("know", None, [("ticks", ["食品处理员必须完成获认可的培训并接种疫苗，雇主须保存记录。", "自 2026 年 12 月 1 日起，经营或监督大型餐饮供应（mass catering）的人员，还须持有餐饮服务监督培训证书。", "MeSTI 须在到期前三个月内续期；场所登记则须在到期前至少 30 天续期。", "搬迁后 MeSTI 证书即告失效。公司改名、大规模装修或采用新工序，都须通知卫生部。"])]),
   ])),

 # ------------------------------------------------------------------ WRT
 dict(id="license-wrt", art="l-trade",
  en=dict(name="WRT approval for foreign owners",
   lead="For foreign-owned companies that want to sell in Malaysia, from wholesale and retail to e-commerce. We check that your activity is open to foreign owners, then prepare the application to KPDN.",
   wa="Hi Toh’s Sign, I’d like help with WRT approval. Our business activity and shareholding are: ",
   docs_lead="KPDN’s list depends on your activity. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["WRT stands for wholesale, retail and trade. KPDN expects a foreign-owned business to have this approval before it starts trading.", "It does not replace the council license. You still need the [[service-business]] for your premises."]),
      ("rows", [("Decided by", "The Distributive Trade Committee of KPDN, the Ministry of Domestic Trade and Cost of Living"), ("Counts as foreign", "Foreign individuals, including permanent residents, foreign companies, and local companies where they hold more than 50% of the voting rights"), ("Company", "Must be incorporated in Malaysia"), ("Valid for", "Up to three years"), ("Renew", "Three months before it expires, or it counts as a new application")])]),
    ("who", None, [("ticks", ["Foreign-owned wholesalers, retailers, distributors, franchises and direct sellers", "Foreign-owned online shops and e-commerce businesses", "Foreign owners buying into, merging with or taking over a trading business", "Approved businesses that open, move or expand an outlet"])]),
    ("capital", "Minimum capital", [("p", ["This is the company’s shareholders’ funds, including paid-up capital."]), ("rows", [("Hypermarket", "RM50 million"), ("Superstore", "RM25 million"), ("Department store", "RM20 million"), ("Specialty store", "RM1 million"), ("Convenience store", "RM1 million"), ("Distribution centre", "RM1 million"), ("Other formats, including e-commerce", "RM1 million")])]),
    ("closed", "Not open to foreign owners", [("ticks", ["Supermarkets and mini markets", "Provision shops and general vendors", "News agents and miscellaneous goods stores", "Medical halls", "Fuel stations", "Permanent wet market and pavement stores", "Textile, food and beverage, and jewellery shops that are not exclusive"])]),
    ("handle", None, [("ticks", ["Checking your activity, format and shareholding against the guideline", "Company registration and capital, if you are starting new", "Preparing the application form, business plan and documents", "Submitting and following up the application", "The council license and signboard license for the same premises", "Renewals, new outlets and moves"])]),
    ("docs", None, [("docs", [
      ("Company", ["SSM company, director and shareholder details", "Stamped share transfer forms, if shareholders changed", "Audited accounts for the last three years, if the company has been trading", "Tax and EPF registration or recent filings", "Details of foreign staff"]),
      ("Business", ["Company profile or business plan, with a product catalogue", "Council license, or the stamped tenancy or purchase agreement if there is no license yet", "Colour photos of the premises and products", "Recent sales transactions, if already trading", "Product licenses, where they apply", "For a restaurant: the menu, and the chef’s qualifications or experience"])])]),
    ("steps", None, [("steps", [("Check the activity", "Some trades are closed to foreign owners, so this comes first."), ("Set up the company", "It must be incorporated here, with enough capital for its format."), ("Prepare the documents", "KPDN processes complete applications only."), ("Submit to KPDN", "We prepare the form and follow up."), ("Committee decision", "The Distributive Trade Committee decides."), ("Council and product licenses", "These are separate, and we can handle them together.")])]),
    ("know", None, [("ticks", ["Convenience stores and hypermarkets have extra shareholding rules.", "Licensed manufacturers that sell only what their own production line makes are exempt.", "KPDN can refuse new outlets and withdraw earlier approvals when the guideline is not followed.", "The government is reviewing the guideline, so check with us before you set your capital."])]),
   ]),
  zh=dict(name="WRT 批准（外资贸易）",
   lead="适用于要在马来西亚销售的外资公司，涵盖批发、零售和电子商务。我们先确认您的业务是否开放给外资，再准备向 KPDN 提出申请。",
   wa="您好 Toh’s Sign，我想咨询 WRT 批准。我们的业务和股权结构是：",
   docs_lead="KPDN 的清单视业务而定。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["WRT 指批发、零售与贸易。KPDN 要求外资企业在开始营业前取得此项批准。", "它不能代替市政局执照，您的场所仍需要[[service-business]]。"]),
      ("rows", [("决定机构", "国内贸易及生活成本部（KPDN）的分销贸易委员会"), ("何谓外资", "外国个人（包括永久居民）、外国公司，以及由他们持有超过 50% 投票权的本地公司"), ("公司", "必须在马来西亚注册成立"), ("有效期", "最长三年"), ("续期", "须在到期前三个月申请，否则视为新申请")])]),
    ("who", None, [("ticks", ["外资批发商、零售商、分销商、特许经营及直销业者", "外资网店及电子商务企业", "收购、合并或接管贸易业务的外国业主", "已获批准、要开设、搬迁或扩充分店的企业"])]),
    ("capital", "最低资本", [("p", ["以公司的股东资金计算，包括实缴资本。"]), ("rows", [("霸级市场（Hypermarket）", "RM5000 万"), ("大型超市（Superstore）", "RM2500 万"), ("百货公司", "RM2000 万"), ("专卖店", "RM100 万"), ("便利店", "RM100 万"), ("分销中心", "RM100 万"), ("其他形式，包括电子商务", "RM100 万")])]),
    ("closed", "不开放给外资的行业", [("ticks", ["超级市场及迷你市场", "杂货店及一般小贩", "报刊店及杂货零售店", "药材店", "油站", "固定的巴刹摊位及路边摊", "非专营的纺织品、餐饮及珠宝店"])]),
    ("handle", None, [("ticks", ["按指南检查您的业务、经营形式和股权", "公司注册及资本安排（如属新设公司）", "准备申请表格、商业计划和文件", "提交并跟进申请", "同一场所的市政局执照和招牌执照", "续期、开设分店及搬迁"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["SSM 公司、董事及股东资料", "已盖印花的股份转让表格（如股东有变动）", "最近三年经审计的账目（如公司已营业）", "税务及公积金（EPF）登记或近期申报", "外籍员工资料"]),
      ("业务资料", ["公司简介或商业计划，附产品目录", "市政局执照；如尚未取得，则提供已盖印花的租约或买卖合约", "场所及产品的彩色照片", "近期交易记录（如已营业）", "相关产品执照", "餐厅：菜单，以及厨师的资历或经验"])])]),
    ("steps", None, [("steps", [("确认业务范围", "部分行业不开放给外资，所以这一步先做。"), ("成立公司", "须在本地注册，并符合该经营形式的资本要求。"), ("准备文件", "KPDN 只处理文件齐全的申请。"), ("向 KPDN 提交", "我们准备表格并跟进。"), ("委员会决定", "由分销贸易委员会作出决定。"), ("市政局及产品执照", "须另外申请，我们可以一并处理。")])]),
    ("know", None, [("ticks", ["便利店和霸级市场另有股权规定。", "持有制造执照、只销售自家生产线产品的制造商获得豁免。", "不遵守指南者，KPDN 可拒绝其开设新分店，并撤回先前的批准。", "政府正在检讨此指南，确定资本额之前请先向我们查询。"])]),
   ])),

 # ------------------------------------------------------------------ Import and export
 dict(id="license-import-export", art="l-truck",
  en=dict(name="Import and export permits",
   lead="For businesses bringing goods into Malaysia or sending them out. We check whether your product needs a permit and which agency issues it, then apply before it ships.",
   wa="Hi Toh’s Sign, I’d like help with an import or export permit. My product and country are: ",
   docs_lead="Each agency has its own list. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Most goods move freely, but the goods named in the customs prohibition orders need a permit first. Which agency issues it depends on the product and its HS code."]),
      ("rows", [("Also called", "AP, approved permit. In Malay, permit import or permit eksport"), ("Issued by", "The agency in charge of the product, such as MITI, KPDN, MAQIS or SIRIM"), ("Apply through", "ePermit, online"), ("Usual time", "MITI’s stated time is two to five working days for a complete application. Other agencies differ"), ("When", "Before the goods arrive. The permit must be shown at the time of import")]),
      ("fine", ("RM500,000", "For importing or exporting prohibited goods, or up to 20 times the value of the goods if that is higher. It can also bring up to five years in jail, or both."))]),
    ("who", None, [("ticks", ["Importers of goods on the controlled list", "Exporters of controlled goods, such as sugar, cement, minerals or scrap metal", "Businesses not sure of the HS code of their product", "Anyone whose shipment is being held for a missing permit"])]),
    ("agencies", "Which agency issues what", [("rows", [("MITI", "Motor vehicles, iron and steel, heavy machinery, listed chemicals and new vehicle batteries"), ("KPDN", "Sugar and optical disc machines"), ("MAQIS", "Plants, animals and their products. See [[license-maqis]]"), ("SIRIM", "Communications equipment"), ("CIDB", "Cement and some building materials"), ("Malaysian Timber Industry Board", "Logs, sawn timber and plywood"), ("Ministry of Health", "Listed chemicals, nicotine and medicine-making machines"), ("Department of Environment", "Chemicals controlled by international agreements"), ("Department of Atomic Energy", "Radioactive materials and related equipment")])]),
    ("handle", None, [("ticks", ["Finding the right HS code, and a customs ruling when it is unclear", "Checking whether a permit is needed, and from which agency", "Registering you for ePermit", "Preparing and submitting the application", "Other licenses that must come before the permit"])]),
    ("docs", None, [("docs", [
      ("For most applications", ["Application letter", "Product catalogue or specifications", "Invoice", "HS code, or the customs classification letter", "SSM registration"]),
      ("For some products", ["Certificate of origin", "Test report or standards certificate", "For used machinery: photo of the chassis plate and the export certificate"])])]),
    ("steps", None, [("steps", [("Confirm the HS code", "Customs can give a ruling if it is unclear."), ("Check the customs orders", "They show whether the product is banned, needs a permit or needs a standards certificate."), ("Get any earlier license", "Licenses required by other laws must be shown first."), ("Register for ePermit", "The company needs its own account."), ("Apply with the documents", "The agency reviews and decides."), ("Ship and clear customs", "The permit must be ready when the goods arrive.")])]),
    ("know", None, [("ticks", ["Electronic waste cannot be imported at all since 1 April 2026.", "New rechargeable vehicle batteries need a MITI permit since 1 January 2026.", "The controlled list changes several times a year, so check again before every new product.", "Exporting under a trade agreement? See [[guide-certificate-of-origin]]."])]),
   ]),
  zh=dict(name="进出口准证",
   lead="适用于把货物运入或运出马来西亚的企业。我们查明您的产品是否需要准证、由哪个部门发出，并在装运前办妥申请。",
   wa="您好 Toh’s Sign，我想咨询进口或出口准证。我的产品和国家是：",
   docs_lead="各部门的清单不同。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["大多数货物可自由进出口，但海关禁令中列明的货物必须先取得准证。由哪个部门发出，取决于产品及其 HS 编码。"]),
      ("rows", [("其他名称", "AP（approved permit）；马来文为 permit import 或 permit eksport"), ("审批机构", "负责该产品的部门，例如 MITI、KPDN、MAQIS 或 SIRIM"), ("申请平台", "ePermit 网上系统"), ("一般所需时间", "文件齐全的申请，MITI 公布的时间为两至五个工作日；其他部门各有不同"), ("何时申请", "货物抵达之前。进口时必须出示准证")]),
      ("fine", ("RM500,000", "适用于进口或出口受禁货物；若货值的 20 倍更高，则以该数额为上限。还可监禁最长五年，或两者兼施。"))]),
    ("who", None, [("ticks", ["进口受管制货物的企业", "出口受管制货物的企业，例如糖、水泥、矿物或废金属", "不确定产品 HS 编码的企业", "货物因欠缺准证而被扣留者"])]),
    ("agencies", "各部门负责的产品", [("rows", [("MITI", "汽车、钢铁、重型机械、列明的化学品及全新车用电池"), ("KPDN", "糖及光碟制造机器"), ("MAQIS", "植物、动物及其产品，请参阅[[license-maqis]]"), ("SIRIM", "通讯设备"), ("CIDB", "水泥及部分建筑材料"), ("马来西亚木材工业局", "原木、锯木及胶合板"), ("卫生部", "列明的化学品、尼古丁及制药机器"), ("环境局", "受国际公约管制的化学品"), ("原子能局", "放射性物质及相关设备")])]),
    ("handle", None, [("ticks", ["查明正确的 HS 编码；如不明确，申请海关裁定", "确认是否需要准证，以及由哪个部门发出", "为您注册 ePermit", "准备并提交申请", "办理准证之前必须取得的其他执照"])]),
    ("docs", None, [("docs", [
      ("大多数申请", ["申请信", "产品目录或规格", "发票", "HS 编码或海关分类信", "SSM 注册"]),
      ("部分产品", ["原产地证明", "测试报告或标准认证", "二手机械：车架铭牌照片及出口证明"])])]),
    ("steps", None, [("steps", [("确认 HS 编码", "如不明确，海关可作出裁定。"), ("查阅海关禁令", "确认产品属于禁止、需要准证，还是需要标准认证。"), ("先取得其他执照", "其他法律规定的执照必须先行出示。"), ("注册 ePermit", "公司须有自己的户口。"), ("连同文件申请", "由负责部门审核并作出决定。"), ("装运及清关", "货物抵达时准证必须已备妥。")])]),
    ("know", None, [("ticks", ["自 2026 年 4 月 1 日起，电子废料一律禁止进口。", "自 2026 年 1 月 1 日起，全新的可充电车用电池须有 MITI 准证。", "受管制清单每年多次更新，每次引进新产品前请再查一次。", "按贸易协定出口？请参阅[[guide-certificate-of-origin]]。"])]),
   ])),

 # ------------------------------------------------------------------ MAQIS
 dict(id="license-maqis", art="l-maqis",
  en=dict(name="MAQIS permit (plants, animals and fish)",
   lead="For importing or exporting plants, animals, meat, fish and farm produce. We check the conditions for your product and country, and get the permit before it ships.",
   wa="Hi Toh’s Sign, I’d like help with a MAQIS permit. My product and country are: ",
   docs_lead="The list depends on the product and the country. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["MAQIS controls what comes in and goes out to keep pests and diseases away. It issues the permit, then inspects the goods at the entry point."]),
      ("rows", [("Full name", "Malaysian Quarantine and Inspection Services Department"), ("Covers", "Plants, animals, meat, fish, farm produce, soil and microorganisms"), ("Area", "Peninsular Malaysia and Labuan. Sabah and Sarawak use their own state agencies"), ("Usual time", "MAQIS’s target is within 24 hours for the permit. Allow more time when another department must assess the product first"), ("Valid for", "About one to three months, depending on the product and transport")]),
      ("fine", ("RM100,000", "For importing or exporting without a permit, or for breaking its conditions. It can also bring up to six years in jail, or both."))]),
    ("who", None, [("ticks", ["Importers of fruit, vegetables, seeds, plants, timber or fertiliser samples", "Importers of meat, poultry, eggs, dairy or live animals", "Importers of fresh, frozen or live fish", "Exporters of the same goods", "Owners bringing in a dog or cat"])]),
    ("handle", None, [("ticks", ["Checking whether your product needs a permit, and its conditions", "Registering you in the MAQIS and ePermit systems", "Getting the supporting approvals from the veterinary, agriculture or fisheries department", "Applying for the permit", "A clear list of conditions to send to your supplier"])]),
    ("docs", None, [("docs", [
      ("For every shipment", ["Import permit", "Invoice and packing list", "Bill of lading", "Customs form K1"]),
      ("By product", ["Plants: phytosanitary certificate from the exporting country", "Animals and meat: veterinary health certificate", "Meat, other than pork: halal certificate from JAKIM or a body it recognises", "Fish: fish health certificate, and the LKIM license", "Protected species: CITES permit"])])]),
    ("steps", None, [("steps", [("Check the conditions", "They depend on the product and the country it comes from."), ("Register", "You need an account in MAQIS’s system and in ePermit."), ("Get supporting approvals", "Some products are assessed by another department first."), ("Apply for the permit", "Once approved, it is paid for and printed online."), ("Send the conditions to your supplier", "Their certificates must match the permit."), ("Inspection at entry", "MAQIS checks the documents and the goods, then you clear customs.")])]),
    ("know", None, [("ticks", ["Permits for animals and fish cannot be extended, and a permit cannot be passed to someone else.", "For a dog or cat, book the quarantine space before you apply.", "Some plants must stay in quarantine after they arrive.", "Processed food also goes through FoSIM, the Ministry of Health’s system."])]),
   ]),
  zh=dict(name="MAQIS 动植物检疫准证",
   lead="适用于进口或出口植物、动物、肉类、鱼类和农产品。我们查明您的产品和国家适用的条件，并在装运前取得准证。",
   wa="您好 Toh’s Sign，我想咨询 MAQIS 准证。我的产品和国家是：",
   docs_lead="清单取决于产品和国家。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["MAQIS 管制进出口，以防止病虫害传入。该局发出准证，并在入境口岸检查货物。"]),
      ("rows", [("全称", "马来西亚检疫与检验局（Malaysian Quarantine and Inspection Services）"), ("涵盖范围", "植物、动物、肉类、鱼类、农产品、泥土及微生物"), ("适用地区", "马来西亚半岛及纳闽；沙巴和砂拉越由各自的州部门负责"), ("一般所需时间", "MAQIS 的准证目标为 24 小时内；若须先由其他部门评估，请预留更多时间"), ("有效期", "约一至三个月，视产品和运输方式而定")]),
      ("fine", ("RM100,000", "适用于无准证进出口或违反准证条件。还可监禁最长六年，或两者兼施。"))]),
    ("who", None, [("ticks", ["进口水果、蔬菜、种子、植物、木材或肥料样本者", "进口肉类、家禽、蛋类、乳制品或活体动物者", "进口新鲜、冷冻或活鱼者", "出口上述货物者", "携带猫狗入境的主人"])]),
    ("handle", None, [("ticks", ["确认产品是否需要准证及其条件", "为您注册 MAQIS 及 ePermit 系统", "向兽医局、农业局或渔业局取得相关批准", "申请准证", "整理清楚的条件清单，供您发给供应商"])]),
    ("docs", None, [("docs", [
      ("每批货物", ["进口准证", "发票及装箱单", "提单", "海关 K1 表格"]),
      ("按产品", ["植物：出口国的植物检疫证书", "动物及肉类：兽医卫生证书", "猪肉以外的肉类：JAKIM 或其认可机构的清真证书", "鱼类：鱼类卫生证书及 LKIM 执照", "受保护物种：CITES 准证"])])]),
    ("steps", None, [("steps", [("查明条件", "视产品及来源国而定。"), ("注册", "须在 MAQIS 系统和 ePermit 各开设户口。"), ("取得相关批准", "部分产品须先由其他部门评估。"), ("申请准证", "获批后在网上缴费并打印。"), ("把条件发给供应商", "供应商的证书必须与准证相符。"), ("入境检查", "MAQIS 检查文件和货物，之后办理清关。")])]),
    ("know", None, [("ticks", ["动物和鱼类的准证不能延期，准证也不可转让他人。", "携带猫狗入境，须先预订检疫位，再提出申请。", "部分植物抵达后须接受隔离检疫。", "加工食品还须通过卫生部的 FoSIM 系统。"])]),
   ])),
]

FAQ_APPROVALS = {
 "license-halal": ([
   ("Is halal certification compulsory?", "No, it is voluntary. But you cannot describe food as halal if it does not meet the legal definition, and you need the certificate to use the Malaysian halal logo."),
   ("Can I apply as soon as I open?", "No. The business must have been fully operating for at least three months."),
   ("Do I need Muslim staff?", "Yes. A restaurant or café needs at least one permanent Malaysian Muslim worker in every shift. Factories depend on size."),
   ("Can I write “Muslim friendly” instead?", "No. JAKIM has told businesses without a certificate not to use wording such as “Muslim friendly” or “Buffet Ramadan”."),
   ("When do I renew?", "Between six and three months before the certificate expires. Once it expires, you apply as new.")],
  [("清真认证是强制的吗？", "不是，属自愿性质。但如果食品不符合法律定义，就不能称为清真；要使用马来西亚清真标志，也必须取得证书。"),
   ("刚开业就可以申请吗？", "不可以。业务必须已全面营运至少三个月。"),
   ("需要聘请穆斯林员工吗？", "需要。餐厅或咖啡馆每班至少一名马来西亚籍穆斯林长期员工；工厂则视规模而定。"),
   ("可以改写“Muslim friendly”吗？", "不可以。JAKIM 已要求没有证书的商家不要使用“Muslim friendly”或“Buffet Ramadan”等字眼。"),
   ("什么时候续期？", "在证书到期前六个月至三个月之间。过期后须重新申请。")]),
 "license-haccp": ([
   ("Is HACCP compulsory?", "Not as a certificate. Food manufacturers must have a food safety assurance programme, and HACCP is one way to meet that. See [[license-mesti]]."),
   ("Should I go to the Ministry of Health or a private body?", "It depends on what your buyer or export market accepts. We check that first."),
   ("How soon can I be audited?", "You need at least three months of records first, and the audit has to see real production."),
   ("Do I still need MeSTI?", "Not separately. Ministry of Health HACCP holders are recognised for MeSTI without another audit."),
   ("My certificate says MS 1480:2019. Is it still valid?", "Accredited 2019 certificates are accepted until 24 October 2027. Plan the change before then.")],
  [("HACCP 是强制的吗？", "证书本身不是。但食品制造商必须有食品安全保证计划，而 HACCP 是符合要求的方式之一。请参阅[[license-mesti]]。"),
   ("应该向卫生部还是私人机构申请？", "视您的买家或出口市场接受哪一种而定，我们会先确认。"),
   ("多久可以接受审核？", "须先有至少三个月的记录，而且审核时必须看到实际生产。"),
   ("还需要申请 MeSTI 吗？", "不需要另外申请。持有卫生部 HACCP 认证者，无须再审核即获承认符合 MeSTI。"),
   ("我的证书写的是 MS 1480:2019，还有效吗？", "按 2019 年版本发出的认可证书可沿用至 2027 年 10 月 24 日，请在此之前安排转换。")]),
 "license-gmp": ([
   ("Is food GMP compulsory?", "The certificate is not. Food manufacturers must have a food safety assurance programme, and GMP is one way to meet that. See [[license-mesti]]."),
   ("What is the difference between GMP and HACCP?", "GMP covers the whole premises. HACCP covers the hazards of each product or food category, and builds on GMP."),
   ("Is it valid for my skincare or supplement line?", "No. Those follow a separate GMP under NPRA."),
   ("How long does it last?", "Three years under the Ministry of Health scheme, with at least one surveillance audit.")],
  [("食品 GMP 是强制的吗？", "证书本身不是。但食品制造商必须有食品安全保证计划，而 GMP 是符合要求的方式之一。请参阅[[license-mesti]]。"),
   ("GMP 和 HACCP 有什么不同？", "GMP 涵盖整个场所；HACCP 针对每种产品或食品类别的危害，并以 GMP 为基础。"),
   ("适用于我的护肤品或保健品吗？", "不适用。这些产品须遵守 NPRA 的另一套 GMP。"),
   ("有效期是多久？", "卫生部计划为三年，期间至少一次监督审核。")]),
 "license-mesti": ([
   ("Is MeSTI compulsory?", "A food safety assurance programme is compulsory for food manufacturers. MeSTI is the Ministry of Health’s entry-level way to meet it."),
   ("I run a restaurant. Do I need MeSTI?", "Generally not, unless you also manufacture food. You still need premises registration, trained food handlers and vaccination."),
   ("I cook at home to sell. Do I have to register?", "Home-based catering has to register with the Ministry of Health. Tell us what you make and we’ll confirm what applies."),
   ("What if I’m not ready for the audit?", "The department can coach you for up to six months, and you have three months to correct the findings."),
   ("Do my staff still need a medical check-up?", "The food hygiene rules stopped asking for it on 1 December 2026. Training and vaccination are still required.")],
  [("MeSTI 是强制的吗？", "食品制造商必须有食品安全保证计划，而 MeSTI 是卫生部为此而设的入门级认证。"),
   ("我经营餐厅，需要 MeSTI 吗？", "一般不需要，除非您同时制造食品。但仍需要场所登记、受训的食品处理员和疫苗接种。"),
   ("我在家煮食售卖，需要登记吗？", "在家经营的餐饮承办必须向卫生部登记。告诉我们您制作什么，我们会确认适用的要求。"),
   ("还没准备好接受审核怎么办？", "卫生局可提供最长六个月的辅导，而审核发现须在三个月内改正。"),
   ("员工还需要体检吗？", "食品卫生条例自 2026 年 12 月 1 日起不再要求体检，但培训和疫苗接种仍然需要。")]),
 "license-wrt": ([
   ("Can a foreigner own 100%?", "For specialty stores, distribution centres and other formats, the guideline sets no general limit. Hypermarkets and convenience stores have shareholding rules."),
   ("Do I need it for an online shop?", "Yes, if the company is foreign-owned. The guideline covers online businesses."),
   ("Can a foreign company open a restaurant?", "Only an exclusive food and beverage concept. Ordinary restaurants are on the closed list, so talk to us about the concept first."),
   ("I already have approval. Do I need it again for a second outlet?", "Yes. New outlets, moves and expansions all need approval."),
   ("Can I register the company first?", "Yes, and it has to be incorporated here before you apply. See [[license-company-registration]].")],
  [("外国人可以持有 100% 股权吗？", "对于专卖店、分销中心和其他形式，指南没有设定一般上限；霸级市场和便利店则有股权规定。"),
   ("经营网店也需要吗？", "如果公司属外资，就需要。指南涵盖网上业务。"),
   ("外国公司可以开餐厅吗？", "只限专营特色的餐饮概念。一般餐厅属于不开放的行业，请先和我们讨论您的概念。"),
   ("我已有批准，开第二家分店还要再申请吗？", "需要。开设新分店、搬迁和扩充都须申请批准。"),
   ("可以先注册公司吗？", "可以，而且申请前公司必须已在本地注册。请参阅[[license-company-registration]]。")]),
 "license-import-export": ([
   ("Does everything I import need a permit?", "No, only goods on the controlled list or covered by another law. Send us the product and we’ll check."),
   ("Can I apply after the goods arrive?", "No. The permit must be shown at the time of import, so get it before the goods ship."),
   ("Which agency do I apply to?", "It depends on the product and its HS code. One shipment can involve more than one agency."),
   ("What if I’m not sure of the HS code?", "Customs can give a ruling before you import. We can prepare that for you."),
   ("Can I import used electronics for recycling?", "No. Electronic waste has been banned since 1 April 2026.")],
  [("所有进口货物都需要准证吗？", "不是，只有受管制清单上的货物，或受其他法律管制的货物才需要。把产品发给我们，我们帮您查。"),
   ("货物抵达后才申请可以吗？", "不可以。进口时必须出示准证，所以须在装运前取得。"),
   ("应该向哪个部门申请？", "取决于产品及其 HS 编码。一批货物可能涉及多个部门。"),
   ("不确定 HS 编码怎么办？", "可在进口前向海关申请裁定，我们可以替您准备。"),
   ("可以进口二手电子产品回收吗？", "不可以。自 2026 年 4 月 1 日起禁止进口电子废料。")]),
 "license-maqis": ([
   ("Does every food product need a MAQIS permit?", "No. Some low-risk products are exempt, and processed food goes through the Ministry of Health’s system. Send us the product and we’ll check."),
   ("Can my forwarding agent apply?", "Yes, agents can register in the system too."),
   ("My permit is about to expire. Can I extend it?", "Not for animals or fish. You need a new permit, so time it with your shipment."),
   ("Do exports need a permit too?", "Yes, for the goods MAQIS covers."),
   ("Is this the same as an AP?", "No. An AP controls how much may come in. The MAQIS permit controls pests, diseases and halal requirements. Rice still needs an AP.")],
  [("所有食品都需要 MAQIS 准证吗？", "不是。部分低风险产品获豁免，加工食品则通过卫生部的系统办理。把产品发给我们，我们帮您查。"),
   ("我的货运代理可以代为申请吗？", "可以，代理也能在系统中注册。"),
   ("准证快到期了，可以延期吗？", "动物和鱼类不可以，须重新申请，所以请配合装运时间。"),
   ("出口也需要准证吗？", "需要，凡属 MAQIS 管辖的货物都要。"),
   ("这和 AP 一样吗？", "不一样。AP 管制进口数量，MAQIS 准证则管制病虫害及清真要求。大米仍需要 AP。")]),
}
