"""Wording that belongs to the site itself, in English ("") and Chinese ("-zh"): menu, footer, homepage, contact page, not-found page.
The license pages have their own files (see license_pages.py), the license check has check_content.py and the About page about_text.json."""

WA = "https://wa.me/60164397178"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Centre+Point+Medan%2C+Taman+Connaught%2C+56000+Cheras%2C+Kuala+Lumpur"
ADDRESS = "B-2-5, B-3-5, B-4-5 &amp; B-5-5,<br>Centre Point Medan, Jln 3/144a,<br>Taman Connaught, 56000 Cheras,<br>Kuala Lumpur"
LEGAL = '© 2026 Toh’s Sign Informatic Sdn Bhd <span class="nb">(713854-H)</span> · Toh’s Sign Consultancy Sdn Bhd <span class="nb">(1563660-H)</span>'

CHROME = {
    "": dict(html="en", skip="Skip to content", home="Toh’s Sign home", menu="Menu", close="Close", services="Services", about="About", contact="Contact us", wa="WhatsApp us", chat="Chat with us on WhatsApp",
             wa_text="Hi Toh’s Sign, I’d like a free licensing consultation.", find_all="Search all licenses", check="Not sure which one you need? Take the license check",
             f_line="Business licensing consultancy in Kuala Lumpur since 1997.", f_company="Company", f_links=[("about", "", "About Toh’s Sign"), ("about", "#team", "Our team"), ("about", "#careers", "Careers"), ("contact", "", "Contact"), ("privacy", "", "Privacy policy"), ("terms", "", "Terms of service")],
             f_contact="Contact", call="Call", email="Email", hours_h="Opening hours", hours=[("Monday to Friday", "8:30 am to 6:00 pm"), ("Saturday and Sunday", "Closed")],
             cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation", toc="On this page", lang_name="Choose a language",
             pause="Pause the moving background", play="Play the moving background"),
    "-zh": dict(html="zh-Hans", skip="跳至内容", home="Toh’s Sign 首页", menu="菜单", close="关闭", services="服务", about="关于我们", contact="联系我们", wa="WhatsApp 咨询", chat="用 WhatsApp 联系我们",
                wa_text="您好 Toh’s Sign，我想预约免费的执照咨询。", find_all="搜索所有执照", check="不确定需要哪一种？做个执照测试",
                f_line="吉隆坡商业执照咨询公司，始于 1997 年。", f_company="公司", f_links=[("about", "", "关于 Toh’s Sign"), ("about", "#team", "我们的团队"), ("about", "#careers", "加入我们"), ("contact", "", "联系我们"), ("privacy", "", "隐私政策"), ("terms", "", "服务条款")],
                f_contact="联系我们", call="致电", email="电子邮件", hours_h="营业时间", hours=[("星期一至星期五", "上午 8:30 至下午 6:00"), ("星期六及星期日", "休息")],
                cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询", toc="本页内容", lang_name="选择语言",
                pause="暂停动态背景", play="播放动态背景"),
}

TRUSTED = [("hsbc", "HSBC", 66, 42), ("dior", "Dior", 103, 29), ("chanel", "Chanel", 66, 42), ("adidas", "adidas", 63, 42), ("muji", "MUJI", 62, 42), ("zus-coffee", "ZUS Coffee", 34, 54)]
CLIENTS = ["Dior", "Chow Tai Fook", "HSBC", "Ferragamo", "ZUS Coffee", "New Balance", "MUJI", "Shiseido", "Chanel", "Skechers", "Senheng", "Swiss Luxury", "adidas", "Smiggle", "Alliance Bank", "One Living", "Tiffany &amp; Co.", "NSK Trade City", "H&amp;M", "Beacon Mart",
           "City Chain", "myEureka", "Top Glove", "Souper Tang", "Fendi", "Shu Daxia Hot Pot", "Li-Ning", "Kingdom Palace", "Carsome", "Happy Potato", "Haidilao Hot Pot", "65°C Ondo", "Hugo Boss", "Raytech CS", "Toys“R”Us", "OneDoc", "Focus Point", "Hair Doc", "Jasmine", "SlimDoc"]

# name, link, (month, summary) in English and in Chinese. The summaries are in our own words; the link opens the client’s own review.
REVIEWS = [
    ("NovaNine", "Gg4QRHyLGADfMvSJD", ("November 2026", "Thanks Tiffany for patient, clear and prompt answers to every question along the way."), ("2026 年 11 月", "感谢 Tiffany 全程耐心、清楚又及时地解答每个问题。")),
    ("DJ Yeoh", "CxKcTKA089Z9Eci5Z", ("October 2026", "Found the business license application quick and easy, and has been happy with us over the years."), ("2026 年 10 月", "认为执照申请快速又省心，多年来一直满意。")),
    ("ang exin", "Rt62ZmWDEAxQEoLK0", ("September 2026", "Thanks Kingsley for efficient help and guidance in getting the license renewed."), ("2026 年 9 月", "感谢 Kingsley 高效协助和指导，顺利完成执照更新。")),
    ("Kim Ng", "CyVqOQUZ2sZa3ARPI", ("August 2026", "Had a great experience, and found Kingsley and the team friendly and helpful."), ("2026 年 8 月", "合作体验很好，认为 Kingsley 和团队亲切又热心。")),
    ("Kelvin Tan", "5Lsw6Q59zr8mNpnS8", ("August 2026", "Got a fast, friendly reply from Kingsley when updating the company’s information."), ("2026 年 8 月", "更新公司资料时，Kingsley 回复迅速又亲切。")),
    ("On.CPY_4311", "6HbJRa2HwJA7ueZTJ", ("July 2026", "Got the business licenses approved smoothly, and rates the team as responsive and efficient."), ("2026 年 7 月", "营业执照顺利获批，认为团队反应快、效率高。")),
    ("Yee Stepyan", "Pn4efMi7hzi96EfKe", ("July 2026", "Renewed the business license in time after a reminder from Vera, with no late fee to pay."), ("2026 年 7 月", "收到 Vera 提醒后及时更新执照，没有逾期费用。")),
    ("Danny Tan", "aJthRG5G1EYYDfrLK", ("June 2026", "A long-time client who finds May, Tiffany and the rest of the team patient and helpful."), ("2026 年 6 月", "长期客户，认为 May、Tiffany 和团队一直耐心又乐于协助。")),
    ("Sharon Kek", "3WVXjULaeZ3on5PWR", ("June 2026", "A client since 2019, with the trading license renewed through us every year."), ("2026 年 6 月", "自 2019 年起的客户，每年由我们代办执照更新。")),
    ("Janice Yee", "bWeJEuFAnF1L9wUkv", ("May 2026", "Finds the team professional and quick to reply, for licenses and for signs."), ("2026 年 5 月", "认为团队专业、回复快，执照和招牌都处理得很好。")),
    ("xyrus sim", "oLEjstFEEBhwT6few", ("May 2026", "With us for more than five years, and reminded a month before anything expires. Thanks Zhi Qing."), ("2026 年 5 月", "合作超过五年，到期前一个月就会收到提醒，并感谢 Zhi Qing 持续跟进。")),
]
ALL_REVIEWS = "https://share.google/ew2D0JP6aMFK3JRyj"

HOME = {
    "": dict(title="Toh’s Sign: business licensing consultancy in Kuala Lumpur since 1997", desc="Business, signboard and entertainment licenses, plus MIDA, DOSH and DOE approvals, handled end to end for Malaysian businesses. Free consultation.",
        big="Licensing", gold="One-Stop Consultancy", lead="We manage business licensing across Kuala Lumpur and Selangor, from eligibility assessment and documentation to submission, approval and renewal.", btn="Get Enquiry", trusted="Trusted by our clients",
        city="Kuala Lumpur at night: KL Tower, the Petronas Twin Towers, Merdeka 118 and Menara TRX among curved and stepped towers, drawn in fine light-blue lines",
        figures_h="Our track record", figures=[("28+", "Years of licensing consultancy"), ("317,388+", "Approved applications"), ("200+", "Brand partnerships"), ("89%", "Approval rate")],
        find_h="Find your license", find_p="Every license and approval we handle. Choose one to see what it is, what to prepare and how the process works.", find="Search licenses", find_ph="Try “liquor” or “signboard”", groups="License groups", n="{n} licenses and approvals",
        res="Search results", many="{n} matches", one="1 match", more="{n} more. Keep typing to narrow it down.", none="No license matches that. Tell us what you want to do and we’ll point you to the right one.", none_btn="Ask us on WhatsApp", none_wa="Hi Toh’s Sign, I’m looking for a license for: ", help="Not sure which one you need?", help_a="Take the license check",
        why_h="Our promise to every client", why_p="A transparent, low-risk process from assessment to renewal.", paper="License application",
        steps=[("Free consultation", "We review your case at no charge and tell you plainly whether you are eligible before you commit.", "Reviewing your case"), ("Assess your chances", "Approval chances are assessed before anything is submitted, so your application is compliant from day one.", "Requirements checked"),
               ("Flag problems early", "We point out roadblocks before submission, so you avoid rejections and resubmissions.", "Fix this before submission"), ("Prepare the documents", "Every submission is prepared for your specific license category and industry.", "Documents ready"),
               ("Submit and follow up", "The same consultant handles your case end to end and keeps you updated on WhatsApp.", "Submitted"), ("Approval and renewal", "After approval we keep track of renewal dates and compliance for you.", "Renewal date tracked")], seal="Approved",
        rev_h="Google reviews", rev_of="out of 5, from 426 reviews on Google", rev_all="See all reviews on Google", rev_read="Read the full review", rev_by=" by {n} on Google", stars="5 out of 5 stars", rev_note="Short summaries in our words. Each card opens the client’s own review on Google. As of 31 December 2026.",
        said_h="What the reviews mention most", said=[("Business license applications", 35), ("Professional team", 31), ("Clear explanations", 26), ("Smooth process", 23), ("License renewal", 22), ("Responsive staff", 17)], said_n="{n} mentions",
        team_h="About Toh’s Sign", team_p="Founded in 1997 by CK Toh, Toh’s Sign draws on decades of experience to resolve licensing problems quickly, so businesses keep operating smoothly.", team_a="More about the company", team_b="Join our team", roles=["CEO and HR", "General Manager", "Account Manager", "Admin Consultant", "Admin Operations Manager", "Liaison Manager"],
        con_h="Your first consultation is free of charge.", line="I run {b} in {p} and I need {n}", say="Hi Toh’s Sign, I run {b} in {p} and I need {n}. Can we arrange a free consultation?", yours="Your WhatsApp message", send="Send on WhatsApp", l_b="Your business", l_p="Your location", l_n="What you need",
        o_b=["a restaurant", "a café", "a shop", "a factory", "a warehouse", "a hotel", "an office"], o_p=["Kuala Lumpur", "Selangor"], o_n=["a business premises license", "a signboard license", "a liquor license", "an entertainment license", "a factory license", "Halal certification", "renovation plan approval", "help choosing the right license"],
        reach="Call or email", office="Visit our office"),
    "-zh": dict(title="Toh’s Sign：吉隆坡商业执照咨询公司，始于 1997 年", desc="为马来西亚企业全程办理营业、招牌与娱乐执照，以及 MIDA、DOSH 和 DOE 的审批。首次咨询免费。",
        big="执照之道", gold="尽在掌握 · 一站式咨询", lead="我们为吉隆坡与雪兰莪的企业全程办理执照，从资格评估、文件准备，到提交申请、获批与续期。", btn="立即咨询", trusted="客户信赖",
        city="吉隆坡夜景：吉隆坡塔、双峰塔、默迪卡 118 与敦拉萨国际贸易中心大楼，以浅蓝色细线勾勒",
        figures_h="我们的成绩", figures=[("28+", "年执照咨询经验"), ("317,388+", "成功获批案例"), ("200+", "合作品牌"), ("89%", "批准率")],
        find_h="查找您需要的执照", find_p="我们办理的所有执照与审批。选择其中一项，了解它是什么、需要准备什么，以及申请流程。", find="搜索执照", find_ph="例如：酒类或招牌", groups="执照类别", n="{n} 项执照与审批",
        res="搜索结果", many="{n} 项符合", one="1 项符合", more="还有 {n} 项，请继续输入以缩小范围。", none="没有符合的项目。告诉我们您想做什么，我们会为您找到合适的执照。", none_btn="用 WhatsApp 咨询", none_wa="您好 Toh’s Sign，我想找这类执照：", help="不确定需要哪一种？", help_a="做个执照测试",
        why_h="我们对每位客户的承诺", why_p="从评估到续期，流程透明、风险可控。", paper="执照申请",
        steps=[("免费咨询", "免费评估您的情况，在您决定之前，坦白告诉您是否符合资格。", "正在评估您的个案"), ("评估获批机会", "提交前先评估审批通过率，确保申请从第一天起就符合规定。", "已核对要求"),
               ("提早指出问题", "提交前指出潜在障碍，避免被拒和重新提交。", "提交前先修正"), ("准备文件", "每份申请均根据您的执照类别和行业专门准备。", "文件齐全"),
               ("提交并跟进", "同一位顾问从头到尾跟进您的案件，并通过 WhatsApp 随时汇报进度。", "已提交"), ("获批与续期", "执照获批后，我们为您跟进续期日期与合规事项。", "已记录续期日期")], seal="已批准",
        rev_h="Google 评价", rev_of="满分 5 分，来自 Google 上的 426 则评价", rev_all="到 Google 查看全部评价", rev_read="阅读完整评价", rev_by="：{n} 在 Google 上的评价", stars="5 星（满分 5 星）", rev_note="以下是我们整理的摘要，点开即可在 Google 阅读客户的原文。截至 2026 年 12 月 31 日。",
        said_h="评价中最常提到", said=[("营业执照申请", 35), ("专业团队", 31), ("讲解清楚", 26), ("流程顺利", 23), ("执照更新", 22), ("回复迅速", 17)], said_n="{n} 次",
        team_h="关于 Toh’s Sign", team_p="Toh’s Sign 由 CK Toh 于 1997 年创办，凭借数十年的经验，高效解决各类执照申请难题，确保企业运营顺畅。", team_a="了解更多公司资料", team_b="加入我们的团队", roles=["总裁兼人力资源", "总经理", "客户经理", "行政顾问", "行政运营经理", "联络经理"],
        con_h="首次咨询免费。", line="我在{p}经营{b}，需要{n}", say="您好 Toh’s Sign，我在{p}经营{b}，需要{n}。可以安排免费咨询吗？", yours="您的 WhatsApp 信息", send="用 WhatsApp 发送", l_b="您的生意", l_p="地点", l_n="您需要的服务",
        o_b=["餐厅", "咖啡馆", "商店", "工厂", "仓库", "酒店", "办公室"], o_p=["吉隆坡", "雪兰莪"], o_n=["营业场所执照", "招牌执照", "酒类执照", "娱乐执照", "工厂执照", "清真认证", "装修图纸审批", "协助选择合适的执照"],
        reach="电话或电子邮件", office="欢迎莅临我们的办公室"),
}
TEAM = [("ck-toh", "CK Toh"), ("may-lee", "May Lee"), ("chloe", "Chloe"), ("pecky", "Pecky"), ("mahe-v", "Mahe.V"), ("azir", "Azir")]

CONTACT = {
    "": dict(title="Contact", desc="Talk to Toh’s Sign about your license. WhatsApp 016-439 7178, call 03-9108 2871, or visit our office in Cheras, Kuala Lumpur. First consultation free.", h1="Tell us what you need", lead="Answer three quick questions and your WhatsApp message writes itself. Nothing is sent until you press send there.", nojs="WhatsApp, call or email us, whichever is easiest. Your first consultation is free.", change="Change",
        q=[("topic", "Hi! Your first consultation is free. What do you need help with?", None), ("place", "Where is it?", ["Kuala Lumpur", "Selangor", "Another state"]), ("stage", "How far along are you?", ["Still looking for a unit", "Tenancy signed, not open yet", "Already open, no license yet", "Rejected, or got a notice", "Renewing or changing a license"])], unsure="Not sure yet",
        more="Anything else we should know? You can leave this empty.", more_ph="For example: a café in Cheras, opening in March", yours="Your message", parts=["Hi Toh’s Sign, I’d like a free consultation.", "About: ", "Location: ", "Stage: ", "Details: "], open_wa="Open in WhatsApp",
        open="Open now", closed="Closed now", my="Malaysian time", after="You can still send a message now. We’ll read it when the office opens.", qr="On a computer? Scan this with your phone.",
        ready_h="Have these ready if you can", ready=["Your SSM registration", "The address of the premises", "A floor plan or a few photos", "Any letter or notice you have received"], ready_p="You can message us without them too. For the full list, open a checklist:", lists=[("service-business", "Business premises"), ("license-liquor", "Liquor"), ("license-entertainment", "Entertainment"), ("service-advertisement", "Signboard"), ("license-renovation", "Renovation")],
        office="Visit our office", maps="Open in Google Maps", check_p="Not sure which license you need?", check="Take the license check"),
    "-zh": dict(title="联系我们", desc="联系 Toh’s Sign 咨询执照事宜。WhatsApp 016-439 7178，致电 03-9108 2871，或到访我们位于吉隆坡蕉赖的办公室。首次咨询免费。", h1="告诉我们您的需求", lead="回答三个简单问题，WhatsApp 信息就会自动写好。您在 WhatsApp 按下发送之前，不会发出任何内容。", nojs="欢迎用 WhatsApp、电话或电子邮件联系我们。首次咨询免费。", change="更改",
        q=[("topic", "您好！首次咨询免费。您需要什么帮助？", None), ("place", "地点在哪里？", ["吉隆坡", "雪兰莪", "其他州属"]), ("stage", "您目前在哪个阶段？", ["还在找单位", "已签租约，还没开业", "已经营业，但没有执照", "申请被拒或收到通知", "更新或更改执照"])], unsure="还不确定",
        more="还有什么想告诉我们的吗？可以留空。", more_ph="例如：蕉赖的咖啡馆，三月开业", yours="您的信息", parts=["您好 Toh’s Sign，我想预约免费咨询。", "咨询：", "地点：", "阶段：", "详情："], open_wa="在 WhatsApp 打开",
        open="营业中", closed="现已休息", my="马来西亚时间", after="您现在仍可发送信息，我们会在上班后查看。", qr="正在使用电脑？用手机扫描此码。",
        ready_h="方便的话，请先准备", ready=["SSM 注册资料", "营业场所地址", "平面图或几张照片", "您收到的任何信函或通知"], ready_p="没有这些也可以联系我们。完整清单请看：", lists=[("service-business", "营业场所"), ("license-liquor", "酒类"), ("license-entertainment", "娱乐"), ("service-advertisement", "招牌"), ("license-renovation", "装修")],
        office="到访办公室", maps="在 Google 地图打开", check_p="不确定需要哪种执照？", check="做执照测试"),
}

ABOUT = {
    "": dict(title="About us", desc="Toh’s Sign is a licensing consultancy in Kuala Lumpur, founded in 1997 by CK Toh.", h1="Licensing consultancy in Kuala Lumpur since 1997", clients_h="Our clients", clients_p="More than 200 brands in retail, food, finance and manufacturing trust us with their licenses."),
    "-zh": dict(title="关于我们", desc="Toh’s Sign 是吉隆坡的执照咨询公司，由 CK Toh 于 1997 年创办。", h1="自 1997 年起，<wbr>吉隆坡的<wbr>执照咨询公司", clients_h="我们的客户", clients_p="超过 200 个零售、餐饮、金融及制造业品牌，信赖我们办理执照。"),
}
LEGAL_PAGES = {
    "": dict(privacy=("Privacy policy", "How Toh’s Sign handles your personal data under the Personal Data Protection Act 2010."), terms=("Terms of service", "The terms for using the Toh’s Sign website, and how work with us is agreed.")),
    "-zh": dict(privacy=("隐私政策", "Toh’s Sign 如何根据《2010 年个人资料保护法令》处理您的个人资料。"), terms=("服务条款", "使用 Toh’s Sign 网站的条款，以及与我们合作的约定方式。")),
}
GONE = {
    "": dict(title="Page not found", h1="We can’t find that page", p="The address may have changed. Every license and approval is listed on the homepage, or tell us what you need and we’ll point you to it.", all="Find your license", check="Take the license check", other=("zh.html", "zh-Hans", "中文首页")),
    "-zh": dict(title="找不到页面", h1="我们找不到<wbr>这个页面", p="网址可能已经更改。首页列出了所有执照与审批，您也可以告诉我们您的需要，我们会为您指路。", all="查找您需要的执照", check="做执照测试", other=("./", "en", "English homepage")),
}
