"""Wording for the single-license pages (license-*.html), in English and Chinese.
Summarised from the firm's own knowledge base. No fees or prices appear here: those are quoted case by case.
Each section is (id, heading, kind, items); kind is "p" (paragraphs), "ticks" (a list) or "steps" (numbered, (title, text))."""

LICENSES = [

 dict(slug="factory", art="g-factory",
  en=dict(name="Factory license", h1="Factory License Application",
   lead="For manufacturing, assembly and processing. A factory license can involve several departments, so we map out what your operation needs before anything is submitted.",
   wa="Hi Toh’s Sign, I’d like help with a factory license. My factory is at: ",
   sections=[
    ("what", "What it is", "p", ["A factory needs a license from the local council before it operates. Depending on what you make and how, other departments may have to give their approval too."]),
    ("steps", "How the process works", "steps", [
      ("Register the company", "The license is issued to a registered business."),
      ("Check the premises", "Confirm the building’s approved use before you sign the tenancy."),
      ("Renovation approval, if you renovate", "The drawings must be approved before work starts."),
      ("Apply for the licenses", "The factory and signboard licenses, and any others your site needs."),
      ("Fire safety (Bomba)", "Some factories need a support letter or certificate from the fire department."),
      ("Environment (DOE)", "For factories that handle chemicals, create waste or discharge to air or water."),
      ("Safety and health (DOSH)", "For boilers, pressure vessels, lifting equipment and other regulated machinery."),
      ("Manufacturing license (MIDA)", "Larger manufacturers need this as well as the council license.")]),
    ("send", "What to send us first", "ticks", ["Your layout plan", "Your production workflow", "Whether a fire system is already installed", "Any approvals you already have"])]),
  zh=dict(name="工厂执照", h1="工厂执照申请",
   lead="适用于制造、装配和加工。工厂执照可能涉及多个部门，我们会在提交之前，先厘清您的营运需要办理哪些项目。",
   wa="您好 Toh’s Sign，我想申请工厂执照。我的工厂地址是：",
   sections=[
    ("what", "这是什么", "p", ["工厂在营运之前，必须向地方政府申请执照。视您生产的产品和方式而定，可能还需要其他部门的批准。"]),
    ("steps", "申请流程", "steps", [
      ("注册公司", "执照发给已注册的企业。"),
      ("检查厂房", "签租约之前，先确认建筑物的核准用途。"),
      ("装修批准（如有装修）", "图纸必须先获批准，才可动工。"),
      ("申请各项执照", "工厂和招牌执照，以及场所需要的其他执照。"),
      ("消防（Bomba）", "部分工厂需要消防局的支持信或证书。"),
      ("环境（DOE）", "适用于处理化学品、产生废物或向空气、水体排放的工厂。"),
      ("安全与卫生（DOSH）", "适用于锅炉、压力容器、起重设备及其他受管制的机械。"),
      ("制造执照（MIDA）", "规模较大的制造商除了市政局执照，还需要这项执照。")]),
    ("send", "请先提供给我们", "ticks", ["厂房布局图", "生产流程", "是否已安装消防系统", "已取得的任何批准"])])),

 dict(slug="warehouse", art="l-warehouse",
  en=dict(name="Warehouse license", h1="Warehouse License Application",
   lead="For premises that store raw materials or finished goods. We handle the paperwork, deal with the authorities and keep you updated at every step.",
   wa="Hi Toh’s Sign, I’d like help with a warehouse license. My warehouse is at: ",
   sections=[
    ("what", "What it is", "p", ["Using premises to store goods needs a license from the local council, just as a shop does. Flammable or hazardous goods may need extra approvals."]),
    ("we", "What we handle", "ticks", ["The license for the warehouse", "The signboard license, if you put up a sign", "All documents and submissions", "Direct coordination with the authorities, so inspections go smoothly", "Updates at every step, from start to finish"]),
    ("extra", "Handled separately when your case needs them", "ticks", ["Drawing plans and plan fees", "Fire, environment, and safety and health requirements", "Pest control"])]),
  zh=dict(name="仓库执照", h1="仓库执照申请",
   lead="适用于存放原料或成品的场所。我们处理所有文件，与当局协调，并在每个阶段向您汇报进度。",
   wa="您好 Toh’s Sign，我想申请仓库执照。我的仓库地址是：",
   sections=[
    ("what", "这是什么", "p", ["用作存放货物的场所，和店铺一样需要地方政府的执照。易燃或危险物品可能需要额外的批准。"]),
    ("we", "我们办理的项目", "ticks", ["仓库的执照", "招牌执照（如安装招牌）", "所有文件与提交", "与当局直接协调，确保检查顺利进行", "从头到尾，每个阶段都向您汇报进度"]),
    ("extra", "视情况另外办理", "ticks", ["图纸和图则费", "消防、环境及安全与卫生要求", "虫害防治"])])),

 dict(slug="hotel", art="l-hotel",
  en=dict(name="Hotel license (MOTAC)", h1="Hotel License Application",
   lead="For hotels and other paid lodging. We work out which approvals your premises need and guide you through each one.",
   wa="Hi Toh’s Sign, I’d like help with a hotel license. The hotel is at: ",
   sections=[
    ("what", "What it is", "p", ["A hotel needs its own license from the local council, and has to register with the tourism ministry (MOTAC). Planning, building and fire safety approvals usually come first."]),
    ("before", "What is usually needed", "ticks", ["Planning and building approval for hotel use", "Fire safety support from Bomba", "The hotel license from the local council", "Registration with MOTAC", "A star rating or a Qibla direction certificate, where the council asks for one"]),
    ("know", "Good to know", "ticks", ["A temporary license may be possible while other approvals are still pending.", "Check the building before you buy or rent. Not every building may be used as a hotel.", "Hostels, homestays and short stays can have different rules, so ask us first."])]),
  zh=dict(name="酒店执照（MOTAC）", h1="酒店执照申请",
   lead="适用于酒店及其他收费住宿。我们厘清您的场所需要哪些批准，并逐项协助您办理。",
   wa="您好 Toh’s Sign，我想申请酒店执照。酒店地址是：",
   sections=[
    ("what", "这是什么", "p", ["酒店须向地方政府申请专门的执照，并向旅游部（MOTAC）登记。一般须先取得规划、建筑和消防批准。"]),
    ("before", "通常需要具备", "ticks", ["酒店用途的规划和建筑批准", "消防局（Bomba）的支持", "地方政府发出的酒店执照", "向 MOTAC 登记", "星级评定或 Qibla 朝向证书（如市政局要求）"]),
    ("know", "须知", "ticks", ["在其他批准尚未完成时，或可先取得临时执照。", "购买或租用之前先检查建筑物，并非每栋建筑都可用作酒店。", "旅舍、民宿和短期住宿的规定可能不同，请先向我们查询。"])])),

 dict(slug="fire-safety", art="w-early",
  en=dict(name="Fire safety (Bomba)", h1="Fire Safety Requirements for Shop Lots",
   lead="A business license can depend on fire safety. This is what to look at before an officer visits.",
   wa="Hi Toh’s Sign, I’d like help preparing for the Bomba inspection. My premises are at: ",
   sections=[
    ("must", "What your premises should have", "ticks", ["Suitable fire extinguishers, approved by Bomba and still valid", "Clear exit routes, with nothing blocking the doors or stairs", "Exit signs and emergency lights, where required"]),
    ("if", "Checked if you have them", "ticks", ["Fire doors", "Smoke detectors or a fire alarm", "Approved plans for renovations or partitions"]),
    ("no", "Ask us before you", "ticks", ["Build a cold room or add partitions", "Let staff live on the premises", "Open on an upper floor, which may need a second escape staircase"]),
    ("know", "Good to know", "ticks", ["Some premises need a support letter from Bomba for their business license.", "Larger or higher-risk buildings also need a fire certificate, which has to be renewed."])]),
  zh=dict(name="消防要求（Bomba）", h1="店面的消防要求",
   lead="营业执照可能取决于消防安全。以下是官员到访之前，您可以先检查的项目。",
   wa="您好 Toh’s Sign，我想为 Bomba 检查做准备。我的店址是：",
   sections=[
    ("must", "场所应具备", "ticks", ["合适的灭火器，经 Bomba 认可并在有效期内", "畅通的逃生路线，门口和楼梯不可堵塞", "出口指示牌和应急灯（如规定需要）"]),
    ("if", "如设有，将一并检查", "ticks", ["防火门", "烟雾探测器或火警警报", "装修或隔间的获批图则"]),
    ("no", "以下情况请先问我们", "ticks", ["建造冷藏室或加设隔间", "让员工在场所内住宿", "在楼上营业，可能需要第二道逃生楼梯"]),
    ("know", "须知", "ticks", ["部分场所申请营业执照时，需要 Bomba 的支持信。", "规模较大或风险较高的建筑物还需要消防证书，并须定期更新。"])])),

 dict(slug="billboard", art="advertisement",
  en=dict(name="Billboard and pylon sign", h1="Billboard and Pylon Sign Approval",
   lead="A billboard on land or a pylon sign is a structure, so its location and structure are looked at as well as its wording. We manage the consultants and every department.",
   wa="Hi Toh’s Sign, I’d like help with a billboard or pylon sign. The location is: ",
   sections=[
    ("what", "What it is", "p", ["Unlike a shop signboard, a billboard or pylon sign stands by itself. The council looks at where it stands and how it is built before it issues the license."]),
    ("steps", "How a billboard is approved", "steps", [
      ("Check the location", "We find out whether a sign is allowed there."),
      ("Structural plans", "A registered engineer prepares and certifies the drawings."),
      ("Planning permission, where required", "Some locations and structures need it before the license."),
      ("Wording", "The design goes to Dewan Bahasa dan Pustaka (DBP), which checks the language."),
      ("License", "The council gives the final approval once the fee is paid.")]),
    ("know", "Good to know", "ticks", ["Get approval before you build. Removing a structure is costly.", "Plan fees and government charges are paid separately."])]),
  zh=dict(name="广告牌与立柱招牌", h1="广告牌与立柱招牌审批",
   lead="设在土地上的广告牌或立柱招牌属于构筑物，除了文字，位置和结构也须审核。我们为您统筹顾问和各个部门。",
   wa="您好 Toh’s Sign，我想申请广告牌或立柱招牌。地点是：",
   sections=[
    ("what", "这是什么", "p", ["与店面招牌不同，广告牌或立柱招牌是独立竖立的。市政局会先审核它的位置和结构，再发出执照。"]),
    ("steps", "广告牌的审批流程", "steps", [
      ("检查地点", "确认该地点是否允许设置广告牌。"),
      ("结构图", "由注册工程师准备并认证图纸。"),
      ("规划准证（如规定需要）", "部分地点和结构须先取得规划准证。"),
      ("文字审核", "设计提交给国家语文出版局（DBP）审核语文。"),
      ("执照", "缴费后，由市政局作最后批准。")]),
    ("know", "须知", "ticks", ["先获批准再施工，拆除结构的成本很高。", "图则费和政府收费另计。"])])),

 dict(slug="renovation", art="l-roller",
  en=dict(name="Renovation plan approval", h1="Renovation Plan Approval",
   lead="Many renovations of a shop, office or house need the council’s approval before work starts. We check what yours needs and coordinate the drawings and the submission.",
   wa="Hi Toh’s Sign, I’d like help with a renovation plan. The premises are at: ",
   sections=[
    ("what", "What it is", "p", ["Changes to a building’s layout or structure usually need approved drawings or a works permit. Which one applies depends on the works."]),
    ("steps", "How the process works", "steps", [
      ("Tell us what will change", "We check whether the works need approval, and which kind."),
      ("Gather the existing drawings", "Usually from the building management or the owner."),
      ("Prepare the plans", "A qualified person measures the premises and draws the new layout."),
      ("Submit", "The plans go to the council. The fire department may also be involved."),
      ("Pay the fees and get approval", "Work can start once the approval is issued.")]),
    ("docs", "Documents to prepare", "ticks", ["Tenancy agreement or proof of ownership", "Consent from the owner or building management", "Existing drawings of the premises", "Your new layout or design", "Latest assessment tax bill", "The building’s CF or CCC"]),
    ("know", "Good to know", "ticks", ["Starting before approval can bring a fine, and can hold up your business license."])]),
  zh=dict(name="装修图则审批", h1="装修图则审批",
   lead="许多店面、办公室或住宅装修，都须在动工前取得市政局批准。我们先确认您的工程需要什么，再统筹图纸和提交工作。",
   wa="您好 Toh’s Sign，我想申请装修图则。场所地址是：",
   sections=[
    ("what", "这是什么", "p", ["更改建筑物的布局或结构，通常需要获批的图纸或工程准证。需要哪一种，视工程而定。"]),
    ("steps", "申请流程", "steps", [
      ("说明要更改的部分", "我们确认工程是否需要批准，以及需要哪一种。"),
      ("收集现有图纸", "一般由大厦管理处或业主提供。"),
      ("准备图纸", "由合格人士到场测量，并绘制新布局。"),
      ("提交申请", "图纸提交给市政局，也可能涉及消防部门。"),
      ("缴费并取得批准", "获批后即可动工。")]),
    ("docs", "需要准备的文件", "ticks", ["租约或产权证明", "业主或大厦管理层的同意书", "场所的现有图纸", "新的布局或设计", "最新的门牌税单", "建筑物的 CF 或 CCC"]),
    ("know", "须知", "ticks", ["未获批准就动工，可能被罚款，也可能拖延您的营业执照。"])])),

 dict(slug="road-closure", art="l-street",
  en=dict(name="Road closure and road use permit", h1="Road Closure and Road Use Permits",
   lead="For works that block or occupy a road: repairs, scaffolding, murals on a building beside the road. We prepare the documents and follow up with the council.",
   wa="Hi Toh’s Sign, I need a road closure or road use permit. The location and dates are: ",
   sections=[
    ("what", "What it is", "p", ["Closing or occupying part of a road or pavement needs approval first, usually with a traffic management plan. The work itself may need its own permit."]),
    ("steps", "How the process works", "steps", [
      ("Confirm the area and dates", "Tell us which part of the road you need, and for how long."),
      ("Prepare the plans", "These show the work, the barriers and how traffic will move."),
      ("Submit the application", "We send it to the council, and to other agencies where needed."),
      ("Receive the permit", "Work can start once it is issued, within the dates it states.")]),
    ("docs", "Documents to prepare", "ticks", ["SSM registration documents", "Copy of the applicant’s IC", "A letter stating the purpose and the dates", "Scope of work and work schedule", "Photos of the location", "Traffic management plan", "Safety barrier layout", "The contractor’s public liability insurance"]),
    ("know", "Good to know", "ticks", ["Apply early. The permit must be ready before the road is closed.", "Any deposit, plan review fee or surveyor’s fee is separate from our service."])]),
  zh=dict(name="封路与道路使用准证", h1="封路与道路使用准证",
   lead="适用于需要封闭或占用道路的工程，例如维修、搭建脚手架、在路旁建筑物上绘制壁画。我们准备文件，并向市政局跟进。",
   wa="您好 Toh’s Sign，我需要申请封路或道路使用准证。地点和日期是：",
   sections=[
    ("what", "这是什么", "p", ["封闭或占用部分道路或人行道，必须先获批准，一般须附上交通管理计划。工程本身也可能需要另外的准证。"]),
    ("steps", "申请流程", "steps", [
      ("确认范围和日期", "告诉我们需要占用哪一段道路，以及多长时间。"),
      ("准备图纸", "说明工程、围栏和交通安排。"),
      ("提交申请", "提交给市政局，并按需要提交给其他部门。"),
      ("取得准证", "准证发出后，才可在注明的日期内施工。")]),
    ("docs", "需要准备的文件", "ticks", ["SSM 注册文件", "申请人的身份证副本", "说明用途和日期的信函", "工程范围及施工时间表", "位置照片", "交通管理计划", "安全围栏布置图", "承包商的公共责任保险"]),
    ("know", "须知", "ticks", ["请尽早申请。封路之前必须先取得准证。", "押金、审图费或测量师费用（如有），不包含在我们的服务费内。"])])),

 dict(slug="cidb", art="l-contractor",
  en=dict(name="CIDB contractor registration", h1="CIDB Contractor Registration",
   lead="Contractors must register with CIDB before taking on construction work. Tell us about your company and we’ll work out which grade you qualify for.",
   wa="Hi Toh’s Sign, I’d like help with CIDB registration. My company does: ",
   sections=[
    ("what", "What it is", "p", ["CIDB registers contractors in grades from G1 to G7. The grade sets the size of project you may take on. Higher grades need more capital and qualified technical staff."]),
    ("who", "Who needs to register", "ticks", ["Any contractor, before starting construction work", "Foreign-owned contractors, who register under a separate category with stricter requirements"]),
    ("ask", "What we’ll ask you", "ticks", ["What the company does", "The type of company, and its paid-up capital", "Who the shareholders are, and whether any are foreign", "The usual size of your projects", "How many staff have construction qualifications or experience", "Whether you take government projects"]),
    ("know", "Good to know", "ticks", ["Government projects need a further certificate from CIDB.", "Site workers need their own CIDB registration."])]),
  zh=dict(name="CIDB 承包商注册", h1="CIDB 承包商注册",
   lead="承包商在承接建筑工程之前，必须向 CIDB 注册。告诉我们贵公司的情况，我们会分析您符合哪一个等级。",
   wa="您好 Toh’s Sign，我想申请 CIDB 注册。我的公司从事：",
   sections=[
    ("what", "这是什么", "p", ["CIDB 把承包商分为 G1 至 G7 等级。等级决定可承接的工程规模；等级越高，所需的资本和合格技术人员越多。"]),
    ("who", "谁需要注册", "ticks", ["所有承包商，在开始建筑工程之前", "外资承包商：按另外的类别注册，要求更严格"]),
    ("ask", "我们会向您了解", "ticks", ["公司的业务", "公司类型及实缴资本", "股东是谁，是否有外资", "一般工程的规模", "有多少员工具备建筑相关资历或经验", "是否承接政府工程"]),
    ("know", "须知", "ticks", ["承接政府工程，还需要 CIDB 的另一项证书。", "工地人员也须各自向 CIDB 注册。"])])),

 dict(slug="cosmetic", art="l-health",
  en=dict(name="Cosmetic product notification", h1="Cosmetic Product Notification (NPRA)",
   lead="Cosmetics must be notified to NPRA before they are sold in Malaysia. We guide the beauty industry through the notification.",
   wa="Hi Toh’s Sign, I’d like help with a cosmetic notification. The product is: ",
   sections=[
    ("who", "Who needs it", "ticks", ["Brand owners, manufacturers and importers of skincare, make-up, hair and other cosmetic products", "Overseas brands, which need a company in Malaysia to submit for them"]),
    ("steps", "How the process works", "steps", [
      ("Choose who will hold the notification", "It must be a company in Malaysia, such as the manufacturer, importer or an appointed distributor."),
      ("Register the company", "The company opens an account in NPRA’s online system."),
      ("Prepare the product information", "We gather the ingredients, labels and other details."),
      ("Submit the notification", "NPRA screens it and issues a notification number."),
      ("Keep the product file", "The company keeps the product information ready for inspection.")]),
    ("know", "Good to know", "ticks", ["The company holding the notification is responsible for the product’s safety, labelling and quality.", "A notification number does not mean NPRA has tested the product.", "A notification is valid for a limited period and has to be renewed."])]),
  zh=dict(name="化妆品备案", h1="化妆品备案（NPRA）",
   lead="化妆品在马来西亚销售之前，必须先向 NPRA 备案。我们协助美容行业完成备案。",
   wa="您好 Toh’s Sign，我想办理化妆品备案。产品是：",
   sections=[
    ("who", "哪些情况需要", "ticks", ["护肤品、彩妆、护发及其他化妆品的品牌业主、制造商和进口商", "海外品牌：须由马来西亚的公司代为提交"]),
    ("steps", "申请流程", "steps", [
      ("确定由谁持有备案", "必须是马来西亚的公司，例如制造商、进口商或指定的分销商。"),
      ("注册公司账户", "公司在 NPRA 的网上系统开设账户。"),
      ("准备产品资料", "收集成分、标签及其他资料。"),
      ("提交备案", "NPRA 筛查后发出备案编号。"),
      ("保存产品档案", "公司须保存产品资料，随时供检查。")]),
    ("know", "须知", "ticks", ["持有备案的公司须对产品的安全、标签和质量负责。", "取得备案编号，并不代表 NPRA 已测试产品。", "备案有一定的有效期，到期须续期。"])])),
]
