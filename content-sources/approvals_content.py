"""Pages for food, trade and import approvals, one per approval, in English and Chinese.
General wording only, checked against the official guidance (JAKIM, MOH, KPDN, Customs, MAQIS): no fines, deadlines, form numbers or thresholds.
Same format as detail_content.py. FAQ_APPROVALS joins FAQ in faq_content.py."""

APPROVALS = [
 # ------------------------------------------------------------------ HALAL
 dict(id="license-halal", art="l-food",
  en=dict(name="Halal certification",
   lead="For food, restaurants, cosmetics and other products that will carry the Malaysian halal logo. We help you prepare the documents, the records and your team. Your company makes the application.",
   wa="Hi Toh’s Sign, I’d like help preparing for halal certification. My product or business is: ",
   docs_lead="The list depends on what you are certifying. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Halal certification confirms that a product, premises or service meets Malaysian halal requirements. It is voluntary, but you need it to use the Malaysian halal logo.", "JAKIM deals only with the applicant, so the application and the account stay in your company’s name. We help you get everything ready."]),
      ("rows", [("Issued by", "JAKIM, or the Islamic religious authority of your state"), ("Applied for by", "Your company, online"), ("Our part", "Helping you prepare")])]),
    ("who", None, [("ticks", ["Food and drink makers, and brand owners", "Restaurants, cafés, bakeries, caterers and central kitchens", "Makers of cosmetics, medicines and consumer goods", "Slaughterhouses, and transport and storage operators"])]),
    ("before", "Before you apply", [("ticks", ["The business is registered, licensed and already operating.", "The ingredients and suppliers can be shown to be halal.", "No non-halal food is handled on the same premises.", "You have the Muslim staff the scheme asks for.", "Food handlers are trained and vaccinated."])]),
    ("handle", "How we help you prepare", [("ticks", ["Checking whether your product, menu and premises look suitable", "Preparing the documents and the list of ingredients", "Setting up the halal records", "Getting your team ready for the audit", "Helping you answer the audit findings", "Reminding you before renewal"])]),
    ("docs", None, [("docs", [
      ("Company", ["SSM registration documents", "Business license from the local council", "Food premises registration, for food", "Details of your Muslim staff"]),
      ("Product or menu", ["List of ingredients and suppliers", "Halal certificates or specifications for the ingredients", "Processing flow chart", "Product labels or menu"])])]),
    ("steps", None, [("steps", [("Check readiness", "We look at the product, the premises and the staffing first."), ("Prepare the file", "We put the documents and records together with you."), ("Your company applies", "You submit the application through JAKIM’s online system and pay the fee."), ("Audit", "Officers visit the premises and may take samples."), ("Fix any findings", "We help you prepare the corrections and your reply."), ("Decision", "The halal authority decides, and issues the certificate if you are approved.")])]),
    ("know", None, [("ticks", ["Names linked to non-halal food or drinks usually cannot be certified.", "Premises that also serve non-halal food are generally not eligible.", "New products, menus or outlets may need their own application.", "The certificate has to be renewed before it expires."])]),
   ]),
  zh=dict(name="Halal 清真认证",
   lead="适用于要使用马来西亚清真标志的食品、餐厅、化妆品及其他产品。我们协助您准备文件、记录和团队，申请则由贵公司提出。",
   wa="您好 Toh’s Sign，我想准备申请 Halal 清真认证。我的产品或业务是：",
   docs_lead="清单取决于您要认证的项目。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["清真认证确认产品、场所或服务符合马来西亚的清真要求。认证属自愿性质，但必须取得认证才可使用马来西亚清真标志。", "JAKIM 只与申请人往来，所以申请和户口都以贵公司的名义办理，我们协助您做好准备。"]),
      ("rows", [("审批机构", "JAKIM，或您所在州属的宗教机构"), ("申请人", "贵公司，在网上申请"), ("我们的角色", "协助您准备")])]),
    ("who", None, [("ticks", ["食品与饮料制造商及品牌持有人", "餐厅、咖啡馆、烘焙店、餐饮承办商及中央厨房", "化妆品、药品及消费品制造商", "屠宰场，以及运输和仓储业者"])]),
    ("before", "申请之前", [("ticks", ["企业已注册、持有执照，并已在营运。", "能证明原料和供应商符合清真要求。", "同一场所内不处理非清真食品。", "聘有认证所要求的穆斯林员工。", "食品处理员已受训并接种疫苗。"])]),
    ("handle", "我们如何协助您准备", [("ticks", ["检查产品、菜单和场所是否合适", "准备文件和原料清单", "建立清真记录", "协助团队准备审核", "协助您回应审核发现", "在续期之前提醒您"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["SSM 注册文件", "市政局的营业执照", "食品场所登记（食品业）", "穆斯林员工的资料"]),
      ("产品或菜单", ["原料及供应商清单", "原料的清真证书或规格说明", "加工流程图", "产品标签或菜单"])])]),
    ("steps", None, [("steps", [("检查准备情况", "我们先查看产品、场所和人手。"), ("准备资料", "我们和您一起整理文件和记录。"), ("由贵公司申请", "您通过 JAKIM 的网上系统提交申请并缴费。"), ("现场审核", "官员到场检查，并可能抽取样本。"), ("改正审核发现", "我们协助您准备改正措施和回复。"), ("决定", "由清真主管机构作出决定，获批后发出证书。")])]),
    ("know", None, [("ticks", ["与非清真食品或饮料相关的名称，通常不能认证。", "同时供应非清真食物的场所，一般不符合资格。", "新增产品、菜单或分店，可能须另外申请。", "证书须在到期前续期。"])]),
   ])),

 # ------------------------------------------------------------------ HACCP
 dict(id="license-haccp", art="l-haccp",
  en=dict(name="HACCP certification (food safety)",
   lead="For food makers whose buyers, supermarkets or export markets ask for proof of food safety. We prepare the manual, the records and the application.",
   wa="Hi Toh’s Sign, I’d like help with HACCP certification. My food product is: ",
   docs_lead="The list depends on who certifies you. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["HACCP shows that you have found the food safety hazards in your process and control them at the points that matter most."]),
      ("rows", [("Full name", "Hazard Analysis and Critical Control Point"), ("Issued by", "The Ministry of Health, or an accredited private certification body"), ("Valid for", "A limited period, with checks in between")])]),
    ("who", None, [("ticks", ["Food factories whose buyers or supermarkets ask for it", "Food exporters whose market requires it", "Central kitchens that want a recognised food safety system"])]),
    ("handle", None, [("ticks", ["Checking which certification your buyer or export market accepts", "Preparing the HACCP manual and hazard analysis", "Setting up the records you need before the audit", "Preparing and following up the application", "Helping you answer the audit findings", "Keeping track of renewal dates"])]),
    ("docs", None, [("docs", [
      ("Company", ["Food premises registration", "SSM registration documents", "Business license from the local council"]),
      ("Food safety", ["HACCP manual", "Process flow chart and product descriptions", "Hazard analysis and HACCP plan", "Records that show the system in use"])])]),
    ("steps", None, [("steps", [("Check the route", "We confirm which certification your buyer or market accepts."), ("Build the system", "We prepare the manual, and your team starts keeping records."), ("Apply", "We submit the application with the documents."), ("Audit", "The auditors check the manual and see the production for themselves."), ("Reply to the findings", "We help you correct what they raise."), ("Decision", "The certificate is issued once you are approved.")])]),
    ("know", None, [("ticks", ["HACCP builds on good hygiene practice. See [[license-gmp]].", "The records must come from real production, so start early.", "Tell us before you move or change your process. The certificate may be affected."])]),
   ]),
  zh=dict(name="HACCP 认证（食品安全）",
   lead="适用于买家、超市或出口市场要求食品安全证明的食品制造商。我们准备手册、记录和申请。",
   wa="您好 Toh’s Sign，我想咨询 HACCP 认证。我的食品产品是：",
   docs_lead="清单取决于由哪个机构认证。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["HACCP 证明您已找出生产流程中的食品安全危害，并在最重要的环节加以控制。"]),
      ("rows", [("全称", "危害分析与关键控制点（Hazard Analysis and Critical Control Point）"), ("审批机构", "卫生部，或获认可的私人认证机构"), ("有效期", "有一定期限，期间会有检查")])]),
    ("who", None, [("ticks", ["买家或超市要求认证的食品工厂", "出口市场有此要求的食品出口商", "希望建立获认可食品安全制度的中央厨房"])]),
    ("handle", None, [("ticks", ["确认您的买家或出口市场接受哪一种认证", "准备 HACCP 手册和危害分析", "建立审核前所需的记录", "准备并跟进申请", "协助您回应审核发现", "跟踪续期日期"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["食品场所登记", "SSM 注册文件", "市政局的营业执照"]),
      ("食品安全", ["HACCP 手册", "加工流程图及产品说明", "危害分析及 HACCP 计划", "证明制度正在运作的记录"])])]),
    ("steps", None, [("steps", [("确认认证途径", "确认您的买家或市场接受哪一种认证。"), ("建立制度", "我们准备手册，您的团队开始保存记录。"), ("提出申请", "我们连同文件一起提交。"), ("审核", "审核员检查手册，并到场查看生产过程。"), ("回应审核发现", "我们协助您改正提出的问题。"), ("决定", "获批后发出证书。")])]),
    ("know", None, [("ticks", ["HACCP 以良好的卫生规范为基础，请参阅[[license-gmp]]。", "记录必须来自实际生产，所以请尽早开始。", "搬迁或更改工序之前请先告诉我们，证书可能受影响。"])]),
   ])),

 # ------------------------------------------------------------------ GMP
 dict(id="license-gmp", art="l-gmp",
  en=dict(name="GMP certification (food)",
   lead="For food factories that want recognised proof of clean, controlled production. We prepare the manual, the records and the application.",
   wa="Hi Toh’s Sign, I’d like help with GMP certification for food. My product is: ",
   docs_lead="The list depends on who certifies you. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["GMP covers how the whole premises are run: the building, cleaning, pest control, staff hygiene, storage and transport."]),
      ("rows", [("Full name", "Good Manufacturing Practice"), ("Issued by", "The Ministry of Health, or an accredited private certification body"), ("Valid for", "A limited period, with checks in between")])]),
    ("who", None, [("ticks", ["Food factories that want recognised proof of hygiene controls", "Makers whose buyers or supermarkets ask for GMP", "Businesses preparing for [[license-haccp]]"])]),
    ("handle", None, [("ticks", ["Checking the premises against the GMP requirements", "Preparing the GMP manual", "Setting up cleaning, pest control, training and product tracing records", "Preparing and following up the application", "Helping you answer the audit findings", "Keeping track of renewal dates"])]),
    ("docs", None, [("docs", [
      ("Company", ["Food premises registration", "SSM registration documents", "Business license from the local council"]),
      ("Hygiene and production", ["GMP manual", "Premises layout", "Cleaning, maintenance and pest control records", "Staff training and hygiene records", "Product tracing and recall plan"])])]),
    ("steps", None, [("steps", [("Check the premises", "We compare your layout and routines with the requirements."), ("Build the system", "We prepare the manual, and your team starts keeping records."), ("Apply", "We submit the application with the documents."), ("Audit", "The auditors check the manual and visit the premises."), ("Reply to the findings", "We help you correct what they raise."), ("Decision", "The certificate is issued once you are approved.")])]),
    ("know", None, [("ticks", ["Cosmetics, medicines and supplements follow a different GMP under NPRA. See [[license-cosmetic]].", "The certificate has to be renewed before it expires."])]),
   ]),
  zh=dict(name="GMP 认证（食品）",
   lead="适用于希望证明生产过程清洁、受控的食品工厂。我们准备手册、记录和申请。",
   wa="您好 Toh’s Sign，我想咨询食品 GMP 认证。我的产品是：",
   docs_lead="清单取决于由哪个机构认证。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["GMP 涵盖整个场所的运作方式：建筑、清洁、虫害防治、员工卫生、储存及运输。"]),
      ("rows", [("全称", "良好生产规范（Good Manufacturing Practice）"), ("审批机构", "卫生部，或获认可的私人认证机构"), ("有效期", "有一定期限，期间会有检查")])]),
    ("who", None, [("ticks", ["希望取得卫生管控认可证明的食品工厂", "买家或超市要求 GMP 的制造商", "准备申请[[license-haccp]]的企业"])]),
    ("handle", None, [("ticks", ["按 GMP 要求检查场所", "准备 GMP 手册", "建立清洁、虫害防治、培训及产品追溯记录", "准备并跟进申请", "协助您回应审核发现", "跟踪续期日期"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["食品场所登记", "SSM 注册文件", "市政局的营业执照"]),
      ("卫生与生产", ["GMP 手册", "场所平面图", "清洁、维修及虫害防治记录", "员工培训及卫生记录", "产品追溯与回收计划"])])]),
    ("steps", None, [("steps", [("检查场所", "我们把您的布局和日常作业与要求对照。"), ("建立制度", "我们准备手册，您的团队开始保存记录。"), ("提出申请", "我们连同文件一起提交。"), ("审核", "审核员检查手册，并到场检查。"), ("回应审核发现", "我们协助您改正提出的问题。"), ("决定", "获批后发出证书。")])]),
    ("know", None, [("ticks", ["化妆品、药品和保健品适用 NPRA 的另一套 GMP，请参阅[[license-cosmetic]]。", "证书须在到期前续期。"])]),
   ])),

 # ------------------------------------------------------------------ MeSTI
 dict(id="license-mesti", art="l-mesti",
  en=dict(name="MeSTI certification (small food makers)",
   lead="For businesses that make food in Malaysia. MeSTI is the Ministry of Health’s entry-level food safety certificate, and suits small and new food makers. We get you ready for it.",
   wa="Hi Toh’s Sign, I’d like help with MeSTI. The food we make is: ",
   docs_lead="The list depends on what you make. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Food manufacturers must have a food safety programme. MeSTI is the simplest certificate that meets this rule. [[license-gmp]] and [[license-haccp]] meet it too, and ask for more."]),
      ("rows", [("Issued by", "The Ministry of Health"), ("Made for", "Food makers, especially small and medium ones"), ("Applied for", "Online, through the ministry’s FoSIM system"), ("Valid for", "A limited period, then it has to be renewed")])]),
    ("who", None, [("ticks", ["Small and medium food manufacturers", "New food brands that make their own products", "Central kitchens that produce food in bulk", "Food makers that plan to move on to GMP or HACCP later"])]),
    ("handle", None, [("ticks", ["Checking your premises against the MeSTI requirements", "Telling you what to put right before you apply", "Preparing the procedures, flow chart and record forms", "Submitting and following up the application", "Helping you correct the audit findings", "Keeping track of the renewal date"])]),
    ("docs", None, [("docs", [("Company", ["SSM registration documents", "Business license from the local council", "Food premises registration in FoSIM", "Food handler training and vaccination records"]),
      ("Premises and process", ["Layout plan of the premises", "Processing flow chart", "List of products", "List of raw materials and suppliers"]),
      ("Records", ["Cleaning and pest control", "Checks on incoming goods", "Production and temperature", "Storage and distribution"])])]),
    ("steps", None, [("steps", [("Free consultation", "Tell us what you make and where you make it."), ("Check the premises", "We compare your premises and records with the requirements."), ("Prepare", "You make the changes, and we set up the procedures and records."), ("Submit the application", "We send it online with the supporting documents."), ("Audit", "Health officers visit the premises, and we help you correct what they raise."), ("Approval", "The Ministry of Health issues the certificate.")])]),
    ("know", None, [("ticks", ["Your premises need handwashing areas, a changing area, clean storage and pest control.", "Food handlers need recognised training and vaccination, and the employer keeps the records.", "Records matter as much as the premises. Start keeping them before you apply.", "MeSTI does not cover food label checks. Ask us if you need those too.", "Cafés and restaurants usually need [[license-fosim]] instead.", "Tell us before you move, renovate or change your process. The certificate may be affected."])]),
   ]),
  zh=dict(name="MeSTI 认证（小型食品制造商）",
   lead="适用于在马来西亚制造食品的业者。MeSTI 是卫生部的入门级食品安全认证，适合小型和新创的食品制造商。我们协助您做好准备。",
   wa="您好 Toh’s Sign，我想咨询 MeSTI。我们制造的食品是：",
   docs_lead="清单取决于您制造的食品。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["食品制造商必须有食品安全计划。MeSTI 是符合这项规定的最基本认证；[[license-gmp]]和[[license-haccp]]同样符合，但要求更高。"]),
      ("rows", [("审批机构", "卫生部"), ("适用对象", "食品制造商，尤其是中小型业者"), ("申请方式", "通过卫生部的 FoSIM 系统网上申请"), ("有效期", "有一定期限，到期须续期")])]),
    ("who", None, [("ticks", ["中小型食品制造商", "自行生产的新创食品品牌", "大量制作食品的中央厨房", "计划日后申请 GMP 或 HACCP 的食品制造商"])]),
    ("handle", None, [("ticks", ["按 MeSTI 的要求检查您的场所", "告诉您申请之前要改正什么", "准备程序文件、流程图和记录表格", "提交并跟进申请", "协助您改正审核发现", "跟踪续期日期"])]),
    ("docs", None, [("docs", [("公司资料", ["SSM 注册文件", "市政局的营业执照", "FoSIM 食品场所登记", "食品处理员的培训及疫苗接种记录"]),
      ("场所与工序", ["场所平面图", "加工流程图", "产品清单", "原料及供应商清单"]),
      ("记录", ["清洁及虫害防治", "来货检查", "生产及温度", "储存及分销"])])]),
    ("steps", None, [("steps", [("免费咨询", "告诉我们您制造什么食品，以及在哪里制造。"), ("检查场所", "我们把您的场所和记录与要求对照。"), ("准备", "您作出改善，我们建立程序和记录。"), ("提交申请", "我们连同证明文件在网上提交。"), ("审核", "卫生官员到场检查，我们协助您改正提出的问题。"), ("批准", "由卫生部发出证书。")])]),
    ("know", None, [("ticks", ["场所须有洗手区、更衣区、清洁的储藏空间和虫害防治。", "食品处理员须完成获认可的培训并接种疫苗，由雇主保存记录。", "记录和场所同样重要，申请之前就要开始保存。", "MeSTI 不包括食品标签检查，如有需要请告诉我们。", "咖啡馆和餐厅通常需要的是[[license-fosim]]。", "搬迁、装修或更改工序之前请先告诉我们，证书可能受影响。"])]),
   ])),

 # ------------------------------------------------------------------ WRT
 dict(id="license-wrt", art="l-trade",
  en=dict(name="WRT approval for foreign owners",
   lead="For foreign-owned companies that want to sell in Malaysia, from wholesale and retail to e-commerce. We check that your activity is open to foreign owners, then prepare the application to KPDN.",
   wa="Hi Toh’s Sign, I’d like help with WRT approval. Our business activity and shareholding are: ",
   docs_lead="The list depends on your activity. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["WRT stands for wholesale, retail and trade. A foreign-owned business should get KPDN’s approval before it starts, and again before it expands or moves.", "It does not replace the council license. You still need the [[service-business]] for your premises."]),
      ("rows", [("Decided by", "KPDN, the Ministry of Domestic Trade and Cost of Living"), ("Company", "Registered in Malaysia"), ("Valid for", "A limited period, then renewed")])]),
    ("who", None, [("ticks", ["Foreign-owned wholesalers, retailers, distributors and franchises", "Foreign-owned online shops and e-commerce businesses", "Foreign owners buying into or taking over a trading business", "Approved businesses that open, move or expand an outlet"])]),
    ("handle", None, [("ticks", ["Checking your activity and shareholding against KPDN’s guideline", "Company registration, if you are starting new", "Preparing the application, business plan and documents", "Submitting and following up the application", "The council and signboard licenses for the same premises", "Renewals, new outlets and moves"])]),
    ("docs", None, [("docs", [
      ("Company", ["SSM company, director and shareholder details", "Latest audited accounts, if the company is already trading", "Tax registration details"]),
      ("Business", ["Company profile or business plan", "Business license, or the tenancy agreement if there is no license yet", "Photos of the premises and products", "Product licenses, where they apply"])])]),
    ("steps", None, [("steps", [("Check the activity", "Some trades are not open to foreign owners, so this comes first."), ("Set up the company", "It must be registered in Malaysia, with enough capital for its activity."), ("Prepare the documents", "We put the business plan and the supporting documents together."), ("Submit to KPDN", "We submit the application and follow up."), ("Decision", "KPDN decides, and may add conditions."), ("Council and product licenses", "These are separate, and we can handle them together.")])]),
    ("know", None, [("ticks", ["KPDN sets a minimum capital that depends on the type of business.", "Some types of business have extra rules on who may hold the shares.", "The guideline changes from time to time, so check with us before you set your capital."])]),
   ]),
  zh=dict(name="WRT 批准（外资贸易）",
   lead="适用于要在马来西亚销售的外资公司，涵盖批发、零售和电子商务。我们先确认您的业务是否开放给外资，再准备向 KPDN 提出申请。",
   wa="您好 Toh’s Sign，我想咨询 WRT 批准。我们的业务和股权结构是：",
   docs_lead="清单视业务而定。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["WRT 指批发、零售与贸易。外资企业应在开始营业之前取得 KPDN 的批准，扩充或搬迁之前也应再次申请。", "它不能代替市政局执照，您的场所仍需要[[service-business]]。"]),
      ("rows", [("决定机构", "国内贸易及生活成本部（KPDN）"), ("公司", "须在马来西亚注册"), ("有效期", "有一定期限，之后须续期")])]),
    ("who", None, [("ticks", ["外资批发商、零售商、分销商及特许经营业者", "外资网店及电子商务企业", "入股或接管贸易业务的外国业主", "已获批准、要开设、搬迁或扩充分店的企业"])]),
    ("handle", None, [("ticks", ["按 KPDN 的指南检查您的业务和股权", "公司注册（如属新设公司）", "准备申请、商业计划和文件", "提交并跟进申请", "同一场所的市政局执照和招牌执照", "续期、开设分店及搬迁"])]),
    ("docs", None, [("docs", [
      ("公司资料", ["SSM 公司、董事及股东资料", "最新经审计的账目（如公司已营业）", "税务登记资料"]),
      ("业务资料", ["公司简介或商业计划", "营业执照；如尚未取得，则提供租约", "场所及产品的照片", "相关产品执照（如适用）"])])]),
    ("steps", None, [("steps", [("确认业务范围", "部分行业不开放给外资，所以这一步先做。"), ("成立公司", "须在马来西亚注册，并有符合业务要求的资本。"), ("准备文件", "我们整理商业计划和证明文件。"), ("向 KPDN 提交", "我们提交申请并跟进。"), ("决定", "由 KPDN 决定，并可附加条件。"), ("市政局及产品执照", "须另外申请，我们可以一并处理。")])]),
    ("know", None, [("ticks", ["KPDN 按业务类型设定最低资本。", "部分业务类型对股权另有规定。", "指南会不时更新，确定资本额之前请先向我们查询。"])]),
   ])),

 # ------------------------------------------------------------------ Import and export
 dict(id="license-import-export", art="l-truck",
  en=dict(name="Import and export permits",
   lead="For businesses bringing goods into Malaysia or sending them out. We check whether your product needs a permit and which agency issues it, then apply before it ships.",
   wa="Hi Toh’s Sign, I’d like help with an import or export permit. My product and country are: ",
   docs_lead="Each agency has its own list. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["Many goods need no permit, but controlled goods need one before they enter or leave the country. The product and its HS code, the customs classification code, decide which agency issues it."]),
      ("rows", [("Also called", "AP, approved permit"), ("Issued by", "The agency in charge of your product"), ("Applied for", "Online"), ("When", "Before the goods ship")])]),
    ("who", None, [("ticks", ["Importers and exporters of controlled goods", "Businesses not sure of the HS code of their product", "Anyone whose shipment is being held for a missing permit"])]),
    ("handle", None, [("ticks", ["Finding the right HS code", "Checking whether a permit is needed, and from which agency", "Setting up your online account", "Preparing and submitting the application", "Other licenses that must come before the permit"])]),
    ("docs", None, [("docs", [
      ("For most applications", ["SSM registration documents", "Product catalogue or specifications", "Invoice", "HS code, if you know it"]),
      ("For some products", ["Certificate of origin", "Test report or standards certificate", "License from the agency in charge of the product"])])]),
    ("steps", None, [("steps", [("Confirm the HS code", "Customs can give a ruling if it is unclear."), ("Check the controls", "We check whether the product is banned, needs a permit or needs a standards certificate."), ("Get any earlier license", "Some products need another license first."), ("Apply for the permit", "We submit the application with the documents."), ("Decision", "The agency reviews the application and decides."), ("Ship and clear customs", "Have the permit ready when the goods arrive.")])]),
    ("know", None, [("ticks", ["Some goods are banned altogether, so check before you order.", "The controlled list changes, so check again for every new product.", "Plants, animals, meat and fish go through MAQIS. See [[license-maqis]].", "Exporting under a trade agreement? See [[guide-certificate-of-origin]]."])]),
   ]),
  zh=dict(name="进出口准证",
   lead="适用于把货物运入或运出马来西亚的企业。我们查明您的产品是否需要准证、由哪个部门发出，并在装运前办妥申请。",
   wa="您好 Toh’s Sign，我想咨询进口或出口准证。我的产品和国家是：",
   docs_lead="各部门的清单不同。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["许多货物不需要准证，但受管制的货物在进出口之前必须先取得准证。由哪个部门发出，取决于产品及其 HS 编码（海关分类编码）。"]),
      ("rows", [("其他名称", "AP（approved permit）"), ("审批机构", "负责该产品的部门"), ("申请方式", "网上申请"), ("何时申请", "货物装运之前")])]),
    ("who", None, [("ticks", ["进口或出口受管制货物的企业", "不确定产品 HS 编码的企业", "货物因欠缺准证而被扣留者"])]),
    ("handle", None, [("ticks", ["查明正确的 HS 编码", "确认是否需要准证，以及由哪个部门发出", "为您开设网上户口", "准备并提交申请", "办理准证之前必须取得的其他执照"])]),
    ("docs", None, [("docs", [
      ("大多数申请", ["SSM 注册文件", "产品目录或规格", "发票", "HS 编码（如知道）"]),
      ("部分产品", ["原产地证明", "测试报告或标准认证", "产品主管部门发出的执照"])])]),
    ("steps", None, [("steps", [("确认 HS 编码", "如不明确，海关可作出裁定。"), ("查明管制要求", "确认产品属于禁止、需要准证，还是需要标准认证。"), ("先取得其他执照", "部分产品须先有另一项执照。"), ("申请准证", "我们连同文件一起提交。"), ("决定", "由负责部门审核并作出决定。"), ("装运及清关", "货物抵达时，准证须已备妥。")])]),
    ("know", None, [("ticks", ["部分货物完全禁止进出口，订货之前请先查明。", "受管制清单会更新，每次引进新产品前请再查一次。", "植物、动物、肉类和鱼类由 MAQIS 负责，请参阅[[license-maqis]]。", "按贸易协定出口？请参阅[[guide-certificate-of-origin]]。"])]),
   ])),

 # ------------------------------------------------------------------ MAQIS
 dict(id="license-maqis", art="l-maqis",
  en=dict(name="MAQIS permit (plants, animals and fish)",
   lead="For importing or exporting plants, animals, meat, fish and farm produce. We check the conditions for your product and country, and get the permit before it ships.",
   wa="Hi Toh’s Sign, I’d like help with a MAQIS permit. My product and country are: ",
   docs_lead="The list depends on the product and the country. We confirm yours in the free consultation.",
   sections=[
    ("glance", None, [
      ("p", ["MAQIS controls what comes in and goes out to keep pests and diseases away. It issues the permit, and inspects the goods at the entry point."]),
      ("rows", [("Full name", "Malaysian Quarantine and Inspection Services Department"), ("Covers", "Plants, animals, meat, fish and farm produce"), ("Area", "Peninsular Malaysia and Labuan. Sabah and Sarawak use their own agencies")])]),
    ("who", None, [("ticks", ["Importers of fruit, vegetables, seeds, plants or timber", "Importers of meat, poultry, eggs, dairy or live animals", "Importers of fresh, frozen or live fish", "Exporters of the same goods", "Owners bringing in a dog or cat"])]),
    ("handle", None, [("ticks", ["Checking whether your product needs a permit, and its conditions", "Setting up your online account", "Getting supporting approvals from other departments, where needed", "Applying for the permit", "A clear list of conditions to send to your supplier"])]),
    ("docs", None, [("docs", [
      ("For most shipments", ["SSM registration documents", "Product details and country of origin", "Invoice and packing list", "Shipping documents"]),
      ("By product", ["Plants: plant health certificate from the exporting country", "Animals and meat: veterinary health certificate", "Meat: halal certificate, where required", "Fish: fish health certificate"])])]),
    ("steps", None, [("steps", [("Check the conditions", "They depend on the product and the country it comes from."), ("Register", "You need an online account before you apply."), ("Get supporting approvals", "Some products are assessed by another department first."), ("Apply for the permit", "We submit the application and follow up."), ("Send the conditions to your supplier", "Their certificates must match the permit."), ("Inspection at entry", "MAQIS checks the documents and the goods.")])]),
    ("know", None, [("ticks", ["A permit is valid for a limited period, so time it with your shipment.", "Some plants and animals must stay in quarantine after they arrive.", "Processed food usually goes through the Ministry of Health instead. See [[license-fosim]].", "Importing frozen meat? You usually need DVS’s approval first. See [[license-dvs-meat]]."])]),
   ]),
  zh=dict(name="MAQIS 动植物检疫准证",
   lead="适用于进口或出口植物、动物、肉类、鱼类和农产品。我们查明您的产品和国家适用的条件，并在装运前取得准证。",
   wa="您好 Toh’s Sign，我想咨询 MAQIS 准证。我的产品和国家是：",
   docs_lead="清单取决于产品和国家。我们会在免费咨询时确认。",
   sections=[
    ("glance", None, [
      ("p", ["MAQIS 管制进出口，以防止病虫害传入。该局发出准证，并在入境口岸检查货物。"]),
      ("rows", [("全称", "马来西亚检疫与检验局（Malaysian Quarantine and Inspection Services）"), ("涵盖范围", "植物、动物、肉类、鱼类及农产品"), ("适用地区", "马来西亚半岛及纳闽；沙巴和砂拉越由各自的部门负责")])]),
    ("who", None, [("ticks", ["进口水果、蔬菜、种子、植物或木材者", "进口肉类、家禽、蛋类、乳制品或活体动物者", "进口新鲜、冷冻或活鱼者", "出口上述货物者", "携带猫狗入境的主人"])]),
    ("handle", None, [("ticks", ["确认产品是否需要准证及其条件", "为您开设网上户口", "按需要向其他部门取得相关批准", "申请准证", "整理清楚的条件清单，供您发给供应商"])]),
    ("docs", None, [("docs", [
      ("大多数货物", ["SSM 注册文件", "产品资料及来源国", "发票及装箱单", "运输文件"]),
      ("按产品", ["植物：出口国的植物检疫证书", "动物及肉类：兽医卫生证书", "肉类：清真证书（如规定需要）", "鱼类：鱼类卫生证书"])])]),
    ("steps", None, [("steps", [("查明条件", "视产品及来源国而定。"), ("注册", "申请之前须先开设网上户口。"), ("取得相关批准", "部分产品须先由其他部门评估。"), ("申请准证", "我们提交申请并跟进。"), ("把条件发给供应商", "供应商的证书必须与准证相符。"), ("入境检查", "MAQIS 检查文件和货物。")])]),
    ("know", None, [("ticks", ["准证有一定的有效期，请配合装运时间申请。", "部分动植物抵达后须接受隔离检疫。", "加工食品一般由卫生部负责，请参阅[[license-fosim]]。", "进口冷冻肉类？通常须先取得 DVS 批准，请参阅[[license-dvs-meat]]。"])]),
   ])),
]

FAQ_APPROVALS = {
 "license-halal": ([
   ("Is halal certification compulsory?", "No, it is voluntary. But you need the certificate to use the Malaysian halal logo."),
   ("Can you apply for us?", "No. JAKIM deals only with the applicant, so your company submits the application. We help you prepare the documents, the records and your team."),
   ("Can I apply as soon as I open?", "Usually not. The business has to be operating first, with records to show."),
   ("Do I need Muslim staff?", "Yes, in most cases. How many depends on the type and size of your business."),
   ("Can I write “Muslim friendly” instead?", "Be careful. Avoid any wording or logo that suggests you are certified when you are not.")],
  [("清真认证是强制的吗？", "不是，属自愿性质。但要使用马来西亚清真标志，就必须取得证书。"),
   ("你们可以代我们申请吗？", "不可以。JAKIM 只与申请人往来，所以由贵公司提交申请。我们协助您准备文件、记录和团队。"),
   ("刚开业就可以申请吗？", "通常不可以。业务须已在营运，并有记录可供查看。"),
   ("需要聘请穆斯林员工吗？", "大多数情况需要，人数视业务类型和规模而定。"),
   ("可以改写“Muslim friendly”吗？", "请谨慎。没有认证时，应避免使用任何让人以为已获认证的字眼或标志。")]),
 "license-haccp": ([
   ("Is HACCP compulsory?", "Not as a certificate. Food manufacturers must have a food safety programme, and HACCP is one way to meet that. See [[license-mesti]]."),
   ("Should I go to the Ministry of Health or a private body?", "It depends on what your buyer or export market accepts. We check that first."),
   ("How soon can I be audited?", "Once your system is running and you have records to show."),
   ("Is it for the whole company?", "No. HACCP looks at the products or processes you put forward.")],
  [("HACCP 是强制的吗？", "证书本身不是。但食品制造商必须有食品安全计划，而 HACCP 是符合要求的方式之一。请参阅[[license-mesti]]。"),
   ("应该向卫生部还是私人机构申请？", "视您的买家或出口市场接受哪一种而定，我们会先确认。"),
   ("多久可以接受审核？", "制度开始运作，并有记录可供查看之后。"),
   ("认证涵盖整家公司吗？", "不是。HACCP 针对您提出申请的产品或工序。")]),
 "license-gmp": ([
   ("Is food GMP compulsory?", "The certificate is not. Food manufacturers must have a food safety programme, and GMP is one way to meet that. See [[license-mesti]]."),
   ("What is the difference between GMP and HACCP?", "GMP covers how the whole premises are run. HACCP covers the hazards in each product or process, and builds on GMP."),
   ("Is it valid for my skincare or supplement line?", "No. Those follow a separate GMP under NPRA.")],
  [("食品 GMP 是强制的吗？", "证书本身不是。但食品制造商必须有食品安全计划，而 GMP 是符合要求的方式之一。请参阅[[license-mesti]]。"),
   ("GMP 和 HACCP 有什么不同？", "GMP 涵盖整个场所的运作；HACCP 针对每种产品或工序的危害，并以 GMP 为基础。"),
   ("适用于我的护肤品或保健品吗？", "不适用。这些产品须遵守 NPRA 的另一套 GMP。")]),
 "license-mesti": ([
   ("Is MeSTI compulsory?", "A food safety programme is compulsory for food manufacturers. MeSTI is the Ministry of Health’s entry-level way to meet it."),
   ("I run a restaurant. Do I need MeSTI?", "Generally not, unless you also manufacture food. See [[license-fosim]] for what restaurants need."),
   ("Should I get MeSTI, GMP or HACCP?", "MeSTI suits small food makers that are starting out. GMP and HACCP suit larger factories, exporters and buyers that ask for them. We help you choose."),
   ("What if I’m not ready for the audit?", "We check your premises before you apply, so you know what to put right first.")],
  [("MeSTI 是强制的吗？", "食品制造商必须有食品安全计划，而 MeSTI 是卫生部为此而设的入门级认证。"),
   ("我经营餐厅，需要 MeSTI 吗？", "一般不需要，除非您同时制造食品。餐厅需要的手续请参阅[[license-fosim]]。"),
   ("应该选 MeSTI、GMP 还是 HACCP？", "MeSTI 适合刚起步的小型食品制造商；GMP 和 HACCP 适合较大的工厂、出口商，或买家有要求的情况。我们协助您选择。"),
   ("还没准备好接受审核怎么办？", "申请之前，我们会先检查您的场所，让您知道要先改正什么。")]),
 "license-wrt": ([
   ("Can a foreigner own 100%?", "In many types of business, yes. Some have rules on shareholding, so we check yours first."),
   ("Do I need it for an online shop?", "If the company is foreign-owned, you should get it. KPDN’s guideline covers online businesses too."),
   ("Can a foreign company open a restaurant?", "It depends on the concept. Talk to us before you commit to a location."),
   ("I already have approval. Do I need it again for a second outlet?", "Yes. Get approval before you open, move or expand an outlet."),
   ("Can I register the company first?", "Yes. The company should be registered in Malaysia before you apply.")],
  [("外国人可以持有 100% 股权吗？", "许多业务类型可以，但有些对股权另有规定，我们会先为您确认。"),
   ("经营网店也需要吗？", "如果公司属外资，就应该申请。KPDN 的指南也涵盖网上业务。"),
   ("外国公司可以开餐厅吗？", "视经营概念而定。决定地点之前，请先和我们谈谈。"),
   ("我已有批准，开第二家分店还要再申请吗？", "需要。开设、搬迁或扩充分店之前，应先取得批准。"),
   ("可以先注册公司吗？", "可以。申请之前，公司应已在马来西亚注册。")]),
 "license-import-export": ([
   ("Does everything I import need a permit?", "No, only controlled goods. Send us the product and we’ll check."),
   ("Can I apply after the goods arrive?", "Get the permit before the goods ship. Without it, they can be held at customs."),
   ("Which agency do I apply to?", "It depends on the product and its HS code. One shipment can involve more than one agency."),
   ("What if I’m not sure of the HS code?", "Customs can give a ruling before you import. We can prepare that for you.")],
  [("所有进口货物都需要准证吗？", "不是，只有受管制的货物才需要。把产品发给我们，我们帮您查。"),
   ("货物抵达后才申请可以吗？", "请在装运前取得准证，否则货物可能被海关扣留。"),
   ("应该向哪个部门申请？", "取决于产品及其 HS 编码。一批货物可能涉及多个部门。"),
   ("不确定 HS 编码怎么办？", "可在进口前向海关申请裁定，我们可以替您准备。")]),
 "license-maqis": ([
   ("Does every food product need a MAQIS permit?", "No. Processed food usually goes through the Ministry of Health instead. Send us the product and we’ll check."),
   ("My permit is about to expire. What should I do?", "Tell us before you ship. You may need a new permit."),
   ("Do exports need a permit too?", "They can, depending on the product and what the other country asks for."),
   ("Is this the same as an AP?", "Not always. Some products need a MAQIS permit and another permit as well. We check both.")],
  [("所有食品都需要 MAQIS 准证吗？", "不是。加工食品一般由卫生部负责。把产品发给我们，我们帮您查。"),
   ("准证快到期了怎么办？", "装运之前请先告诉我们，您可能需要重新申请。"),
   ("出口也需要准证吗？", "可能需要，视产品和对方国家的要求而定。"),
   ("这和 AP 一样吗？", "不一定。部分产品除了 MAQIS 准证，还需要另一项准证，我们会一并确认。")]),
}
