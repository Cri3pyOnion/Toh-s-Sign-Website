"""What to prepare and how it works, for the license pages that did not have both parts.
Every item comes from that page, the contact page's list ("Have these ready if you can") or the homepage's six steps. Nothing official is added here.
drop: sections these replace. head: "send" when the list is what we ask for first, not an official list. license_pages.py puts them in place."""

SSM, ADDRESS, PHOTOS, LETTER = "Your SSM registration", "The address of the premises", "A floor plan or a few photos", "Any letter or notice you have received"
Z_SSM, Z_ADDRESS, Z_PHOTOS, Z_LETTER = "SSM 注册文件", "场所地址", "平面图或几张照片", "您收到的任何信件或通知"
FOLLOW, RENEW = ("Submit and follow up", "We submit the application, answer questions and keep you updated."), ("Approval and renewal", "Once it is approved, we remind you before it is due for renewal.")
Z_FOLLOW, Z_RENEW = ("提交并跟进", "我们提交申请、回应提问，并向您汇报进度。"), ("获批与续期", "获批后，我们会在到期前提醒您续期。")

PREPARE = {
 "license-warehouse": dict(head="send",
  en=dict(docs=[(None, [SSM, ADDRESS, PHOTOS, "Your signboard design, if you have one", LETTER])],
   steps=[("Free consultation", "Tell us where the warehouse is and what you plan to store."), ("Signboard design", "The language authority checks the wording first."), ("Prepare and submit", "The warehouse and signboard licenses usually go in together."), ("Inspection", "We coordinate directly with the authorities so the visit goes smoothly."), RENEW]),
  zh=dict(docs=[(None, [Z_SSM, Z_ADDRESS, Z_PHOTOS, "招牌设计图（如有）", Z_LETTER])],
   steps=[("免费咨询", "告诉我们仓库的地点，以及您计划存放的货物。"), ("招牌设计", "文字须先由语文局审核。"), ("准备并提交", "仓库执照与招牌执照通常一并提交。"), ("现场检查", "我们直接与当局协调，让检查顺利进行。"), Z_RENEW])),
 "license-hotel": dict(head="send",
  en=dict(docs=[(None, [SSM, "The address and floor plan of the hotel", "Tenancy agreement, or proof of ownership", "Planning, building and fire safety approvals you already have", "MOTAC registration, if you have it", LETTER])],
   steps=[("Check the building", "We find out whether the building may be used as a hotel, and which approvals it already has."), ("Get the supporting approvals", "This can include planning, building and fire safety."), ("Apply for the hotel license", "We submit the application to the council and follow up on inspections."), ("Register with MOTAC", "The hotel also has to be registered with the tourism ministry."), RENEW]),
  zh=dict(docs=[(None, [Z_SSM, "酒店地址及平面图", "租约或产权证明", "已取得的规划、建筑和消防批准", "MOTAC 登记（如有）", Z_LETTER])],
   steps=[("检查建筑物", "确认建筑物是否可用作酒店，以及已有哪些批准。"), ("取得相关批准", "可能包括规划、建筑和消防批准。"), ("申请酒店执照", "我们向市政局提交申请，并跟进检查。"), ("向 MOTAC 登记", "酒店还须向旅游部登记。"), Z_RENEW])),
 "license-fire-safety": dict(head="send",
  en=dict(docs=[(None, ["Your fire extinguisher certificates", "Approved plans for renovations or partitions, if you have them", PHOTOS, LETTER])],
   steps=[("Check the premises", "We compare your premises with the points on this page."), ("Put right what is missing", "We tell you what to fix before an officer visits."), ("Apply for the support letter", "Where your license needs one, we apply to Bomba."), ("Inspection", "An officer may visit the premises. We follow up on any comments."), ("Continue with your license", "The letter goes in with your license application.")]),
  zh=dict(docs=[(None, ["灭火器的证书", "装修或隔间的获批图则（如有）", Z_PHOTOS, Z_LETTER])],
   steps=[("检查场所", "按本页列出的项目核对您的场所。"), ("补齐欠缺", "在官员到访之前，告诉您需要改善什么。"), ("申请支持信", "如您的执照需要，我们向 Bomba 申请。"), ("现场检查", "官员可能到场检查，我们会跟进提出的意见。"), ("继续申请执照", "支持信随执照申请一并提交。")])),
 "license-music": dict(head="send",
  en=dict(docs=[(None, ["Your concept, and whether the music is live or in the background", "Your opening hours", ADDRESS])],
   steps=[("Tell us how you use music", "We check which music copyright bodies apply to you."), ("Prepare the applications", "We put the forms and supporting documents together."), ("Submit and follow up", "We submit to each body, and follow up."), RENEW]),
  zh=dict(docs=[(None, ["您的经营概念，以及是现场音乐还是背景音乐", "营业时间", Z_ADDRESS])],
   steps=[("说明音乐的用途", "我们确认您需要向哪些音乐版权机构申请。"), ("准备申请", "准备申请表和证明文件。"), ("提交并跟进", "我们向各机构提交申请并跟进。"), Z_RENEW])),
 "license-event": dict(
  en=dict(steps=[("Contact us early", "Send us the date, the venue and the event details."), ("Prepare the proposal", "We write the event proposal for the application."), ("Add what your event needs", "This can be a road closure, a temporary liquor license, or permission for canopies and tables."), FOLLOW]),
  zh=dict(steps=[("尽早联系我们", "把日期、场地和活动详情发给我们。"), ("准备活动计划书", "我们为申请撰写活动计划书。"), ("加上活动所需的项目", "例如封路、临时酒类执照，或摆放帐篷和桌子的许可。"), Z_FOLLOW])),
 "license-banner": dict(head="send", drop=["send"],
  en=dict(docs=[(None, ["The banner design", "Where and when it will be displayed"])],
   steps=[("Check the design", "We check the wording, size and position against the council’s requirements."), ("Adjust if needed", "We advise you on any changes."), FOLLOW]),
  zh=dict(docs=[(None, ["横幅设计图", "悬挂的地点和日期"])],
   steps=[("检查设计", "按市政局的要求核对文字、尺寸和位置。"), ("需要时修改", "告诉您需要更改的地方。"), Z_FOLLOW])),
 "license-structural-drawings": dict(head="send",
  en=dict(docs=[(None, ["The design and size of the sign", "The address or location of the sign", LETTER])],
   steps=[("Check what the council asks for", "We look at the council’s request, and the size and position of your sign."), ("Prepare the drawings", "A qualified or registered engineer certifies the structure plans."), ("Submit and answer comments", "We submit the drawings and make amendments."), ("Apply for the sign’s license", "The advertisement license follows.")]),
  zh=dict(docs=[(None, ["招牌的设计和尺寸", "招牌的地址或地点", Z_LETTER])],
   steps=[("了解市政局的要求", "查看市政局的要求，以及招牌的尺寸和位置。"), ("准备图纸", "由合格或注册工程师认证结构图。"), ("提交并回应意见", "我们提交图纸，并按意见修改。"), ("申请招牌执照", "之后申请广告执照。")])),
 "license-land-conversion": dict(head="send",
  en=dict(docs=[(None, ["A copy of the land title", "The land use you want, for example commercial or industrial", "Your SSM registration, if a company owns the land", LETTER])],
   steps=[("Check the title", "We compare the approved use on the land title with your plan."), ("Prepare and submit", "The land owner applies through the land office. The process depends on the state."), ("Decision", "The State Authority decides."), ("Building approval", "Building works on the land need their own approval.")]),
  zh=dict(docs=[(None, ["地契副本", "您想要的土地用途，例如商业或工业", "SSM 注册文件（如土地由公司持有）", Z_LETTER])],
   steps=[("查看地契", "核对地契上的核准用途与您的计划。"), ("准备并提交", "由地主通过土地局申请，流程因州属而异。"), ("决定", "由州政府决定。"), ("建筑审批", "土地上的建筑工程须另行申请批准。")])),
 "license-cidb": dict(
  en=dict(docs=[(None, ["SSM registration documents", "Details of the directors and shareholders", "Proof of paid-up capital", "IC and qualifications of your technical staff", "Details of past projects, if you have any"])],
   steps=[("Short analysis", "We ask about your company, capital, staff and shareholding."), ("Choose the grade", "We tell you which grade from G1 to G7 fits your company."), ("Prepare the documents", "We confirm the list for your grade."), FOLLOW]),
  zh=dict(docs=[(None, ["SSM 注册文件", "董事及股东资料", "实缴资本证明", "技术人员的身份证及资历证明", "过往工程资料（如有）"])],
   steps=[("初步分析", "了解公司的类型、资本、员工和股权。"), ("选择等级", "告诉您公司适合 G1 至 G7 中的哪个等级。"), ("准备文件", "确认您的等级所需的清单。"), Z_FOLLOW])),
 "license-cosmetic": dict(head="send",
  en=dict(docs=[(None, ["SSM registration of the company that will hold the notification", "The ingredients list and product labels", LETTER])]),
  zh=dict(docs=[(None, ["备案持有公司的 SSM 注册文件", "成分清单及产品标签", Z_LETTER])])),
 "service-compliance": dict(head="send", drop=["we"],
  en=dict(docs=[(None, [SSM, "What the product is and how it is used", "Where it is made, and where it will be sold", LETTER])],
   steps=[("Find the agencies", "We identify every agency that applies to your product or business."), ("Prepare the applications", "We prepare the forms and documentation."), FOLLOW, ("Renewals", "We keep track of the dates for you.")]),
  zh=dict(docs=[(None, [Z_SSM, "产品是什么、如何使用", "产地和销售地点", Z_LETTER])],
   steps=[("找出相关部门", "确定与您的产品或业务有关的所有部门。"), ("准备申请", "准备表格和文件。"), Z_FOLLOW, ("续期", "为您跟踪各项日期。")])),
}
