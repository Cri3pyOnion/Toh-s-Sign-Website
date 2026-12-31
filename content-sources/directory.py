"""The site's directory: one entry per license, in groups. Used by the menu, the footer, the homepage and every license page.
Names live with each page's wording (detail_content.py), so the menu, directory, page title and links always say the same."""
from detail_content import EXTRA, GUIDE_NAMES, PAGES

GROUPS = [
    ("premises", "Business premises", "营业场所", ["service-business", "license-factory", "license-warehouse", "license-hotel", "license-fire-safety", "license-dvs"]),
    ("fnb", "Food, drink and entertainment", "餐饮与娱乐", ["license-liquor", "license-entertainment", "license-music", "license-event"]),
    ("signs", "Signboards and advertising", "招牌与广告", ["service-advertisement", "license-billboard", "license-led-screen", "license-banner", "license-structural-drawings"]),
    ("works", "Building and road works", "建筑与道路工程", ["license-renovation", "service-engineering", "license-land-conversion", "license-road-closure", "license-cidb"]),
    ("trade", "Food and other safety", "食品与其他安全", ["license-halal", "license-haccp", "license-gmp", "license-mesti", "license-fosim", "license-dvs-meat", "license-wrt", "license-import-export", "license-maqis", "license-cosmetic"]),
    ("industry", "Industry compliance", "行业合规", ["guide-" + g for g in GUIDE_NAMES] + ["service-compliance"]),
]

# Other words people type for a license, in both languages: the homepage search finds the page by these too.
SEARCH = {
    "service-business": "shop office store retail council DBKL MBPJ MBSA composite komposit lesen premis 店铺 办公室 商店 营业执照 cafe café kopitiam coffee restaurant salon barber hair spa clinic dental pharmacy gym school tuition centre center kindergarten laundry workshop bakery supermarket mini mart minimarket trading trade business sme kedai perniagaan pejabat restoran klinik sekolah 商业执照 营业牌照 咖啡馆 咖啡店 餐厅 餐馆 美容院 美发 理发 诊所 牙科 药房 健身房 学校 补习中心 补习 幼儿园 洗衣店 面包店 超市 便利店 hawker 理发店 美发 奶茶店 奶茶 开店 小贩 餐馆 餐厅",
    "license-factory": "manufacturing workshop processing industrial 制造 加工 工业 kilang plant production bakery central kitchen perusahaan 工厂 厂房 生产", "license-hotel": "Qibla star rating 星级 homestay guesthouse guest house hostel resort inn budget penginapan rumah tumpangan 旅馆 民宿 宾馆 旅店 airbnb short stay", "license-warehouse": "storage store 存放 gudang logistics stor depot fulfilment 货仓 仓储 物流", "license-fire-safety": "extinguisher 灭火器 bomba fire exit emergency light extinguishers alat pemadam 消防 火灾 出口",
    "license-dvs": "DVS dairy milk cheese butter yogurt frozen meat import 乳制品 奶制品 牛奶 奶酪 芝士 牛油 冷冻肉 冻肉 pet shop pets animal animals veterinary veterinar haiwan lesen kedai haiwan pet hotel boarding daycare kennel cattery grooming groomer breeder dog cat horse stable shelter 宠物 宠物店 宠物酒店 寄宿 寄养 动物 兽医 兽医局 猫 狗 马房 收容所",
    "license-dvs-meat": "DVS import meat frozen chilled wagyu duck turkey 鸭肉 beef buffalo mutton lamb goat pork chicken poultry cold storage cold room freezer butcher daging sejuk beku lembu kerbau kambing babi ayam 冻肉 冷冻肉 进口肉类 牛肉 羊肉 猪肉 鸡肉 冷库 冷藏 兽医",
    "license-fosim": "FoSIM KKM MOH BKKM ministry of health restaurant cafe catering central kitchen cloud kitchen food premises registration food handler typhoid stall kitchen home hawker food truck 食品登记 食品处理 伤寒 厨房 小贩 奶茶店 奶茶 餐厅 咖啡馆 食品场所 中央厨房 food import importer imported snacks drinks beverage makanan minuman kastam customs clearance 进口食品 食品进口 零食 饮料 卫生部 清关",
    "license-liquor": "RMK alcohol bar pub beer wine restaurant minuman keras 酒吧 餐厅 啤酒 arak bistro cafe hotel supermarket whisky pubs liquors 酒牌 卖酒 酒类 餐馆 咖啡馆", "license-entertainment": "karaoke ktv live band dj snooker game cyber cafe hiburan 卡拉OK 桌球 游戏 网吧 club nightclub disco dancing busker billiard arcade family entertainment centre massage 夜店 夜总会 娱乐 舞厅 台球 按摩 按摩院 massage parlour",
    "license-music": "background music cafe gym 背景音乐 muzik song playing spa salon shop 播放音乐 歌曲", "license-event": "concert party roadshow mall canopy 演唱会 派对 路演 商场 acara festival exhibition fair bazaar expo pop up popup wedding 展览 市集 活动 庆典", 
    "service-advertisement": "advertisement iklan shop sign DBP 广告执照 signage sign board signboards shopfront name board lightbox papan tanda papan iklan 看板 店名 灯箱 招牌", "license-billboard": "advertisement outdoor 户外广告 billboards pylon unipole papan iklan 大型广告 signage", "license-led-screen": "digital display 数码 led lcd video wall tv 电子屏 荧幕 显示屏 signage", "license-banner": "promotion 促销 bunting banners flag kain rentang sale 布条 旗帜 横幅 signage",
    "license-structural-drawings": "engineer plan 工程师 图纸 structure drawing pelan struktur 结构图 signage", "license-renovation": "partition interior drawing permit kerja kecil 隔间 图纸 reno ubah suai ubahsuai fit out fitout office layout interior design wall 改建 室内设计 间隔", "service-engineering": "extension mezzanine drawing architect engineer CCC 扩建 夹层 图纸 building plan pelan bangunan submission bp 建筑图 图则",
    "license-land-conversion": "tukar syarat tanah zoning 土地 land title change of use agricultural commercial tukar guna tanah pejabat tanah 地契 更改用途", "license-road-closure": "scaffolding permit guna jalan 脚手架 tutup jalan crane skylift lorry parking bay hoarding 占用道路 停车位", "license-cidb": "G1 G7 construction 建筑 contractor kontraktor builder grade 工程公司 建筑商", 
    "license-cosmetic": "beauty skincare 美容 cosmetics kosmetik makeup make up skin care npra kkm serum cream 护肤 彩妆",
    "license-halal": "JAKIM JAIS MYeHALAL SPHM muslim logo 清真 sijil halal restaurant food cafe 清真餐厅", "license-haccp": "food safety MS 1480 export 食品安全 haccp certificate factory kitchen", "license-gmp": "good manufacturing practice MS 1514 food factory 食品工厂 gmp certificate amalan pengilangan baik",
    "license-mesti": "KKM MOH mesti food safety certificate food manufacturer food maker food factory small SME central kitchen food handler typhoid makanan selamat 食品安全 食品制造 食品工厂 中央厨房 食品处理 伤寒 认证", "license-wrt": "KPDN foreign wholesale retail distributive ecommerce online shop 外资 批发 零售 外国人 网店 wrt foreigner foreign owned trading perdagangan 外资公司",
    "license-import-export": "AP customs HS code ePermit MITI kastam 海关 进口 出口 importer exporter permit shipping cargo dagang net 进出口 货物 报关", "license-maqis": "quarantine pet dog cat fruit meat vegetable agriculture 检疫 宠物 水果 肉类 农产品 plants animals plant animal seafood fish seeds haiwan tumbuhan 植物 动物 海鲜",
    "service-compliance": "customs LMW HS code MPOB MTIB rubber MDA medical device SIRIM TNB pest 海关 医疗器材 kementerian ministry government approval 政府部门",
    "guide-mida-manufacturing-licence": "factory manufacturing 工厂 mida ica10 kilang manufacturer", "guide-certificate-of-origin": "COO MITI export 出口 co form fta exporter 产地证", "guide-dosh-workplace": "safety JKKP PEMTK 安全 dosh osha occupational health workplace accident 职业安全",
    "guide-dosh-cf-pressure-plant": "JKKP air receiver compressor 空气压缩机 dosh boiler steam autoclave tank 锅炉 压力", "guide-dosh-cf-lifting": "JKKP skylift escalator car hoist 升降机 扶梯 dosh lift elevator crane forklift hoist lif 电梯 吊机", "guide-doe-environmental": "environment waste emission effluent 环境 废物 废水 doe jas scheduled waste pollution dust smoke jabatan alam sekitar 污染 排放",
}


def labels(z):
    """Name of every page, in one language."""
    k = "zh" if z else "en"
    names = {p["id"]: p[k]["name"] for p in PAGES}
    names.update({"license-" + s: x[k]["name"] for s, x in EXTRA.items()})
    names.update({"guide-" + g: v[1 if z else 0] for g, v in GUIDE_NAMES.items()})
    return names


def directory(z):
    """[(key, group title, [(file, label)])] for one language."""
    names = labels(z)
    return [(k, zh if z else en, [(f"{p}{z}.html", names[p]) for p in pages]) for k, en, zh, pages in GROUPS]
