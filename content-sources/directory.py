"""The site's directory: one entry per license, in groups. Used by the menu, the footer, the homepage and every license page.
Names live with each page's wording (detail_content.py), so the menu, directory, page title and links always say the same."""
from detail_content import EXTRA, GUIDE_NAMES, PAGES

GROUPS = [
    ("premises", "Business premises", "营业场所", ["service-business", "license-factory", "license-warehouse", "license-hotel", "license-fire-safety"]),
    ("fnb", "Food, drink and entertainment", "餐饮与娱乐", ["license-liquor", "license-entertainment", "license-music", "license-event", "license-artist-permit"]),
    ("signs", "Signboards and advertising", "招牌与广告", ["service-advertisement", "license-billboard", "license-led-screen", "license-banner", "license-structural-drawings"]),
    ("works", "Building and road works", "建筑与道路工程", ["license-renovation", "service-engineering", "license-land-conversion", "license-road-closure", "license-cidb"]),
    ("company", "Company and brand", "公司与品牌", ["license-company-registration", "license-trademark", "license-cosmetic"]),
    ("trade", "Food safety and trade", "食品安全与贸易", ["license-halal", "license-haccp", "license-gmp", "license-mesti", "license-wrt", "license-import-export", "license-maqis"]),
    ("industry", "Industry compliance", "行业合规", ["guide-" + g for g in GUIDE_NAMES] + ["service-compliance"]),
]

# Other words people type for a license, in both languages: the homepage search finds the page by these too.
SEARCH = {
    "service-business": "shop office store retail council DBKL MBPJ MBSA composite komposit lesen premis 店铺 办公室 商店 营业执照",
    "license-factory": "manufacturing workshop processing industrial 制造 加工 工业", "license-hotel": "Qibla star rating 星级", "license-warehouse": "storage store 存放", "license-fire-safety": "extinguisher 灭火器",
    "license-liquor": "alcohol bar pub beer wine restaurant minuman keras 酒吧 餐厅 啤酒", "license-entertainment": "karaoke ktv live band dj snooker game cyber cafe hiburan 卡拉OK 桌球 游戏 网吧",
    "license-music": "background music cafe gym 背景音乐", "license-event": "concert party roadshow mall canopy 演唱会 派对 路演 商场", "license-artist-permit": "PUSPAL concert singer visa 歌手 演唱会",
    "service-advertisement": "advertisement iklan shop sign DBP 广告执照", "license-billboard": "advertisement outdoor 户外广告", "license-led-screen": "digital display 数码", "license-banner": "promotion 促销",
    "license-structural-drawings": "engineer plan 工程师 图纸", "license-renovation": "partition interior drawing permit kerja kecil 隔间 图纸", "service-engineering": "extension mezzanine drawing architect engineer CCC 扩建 夹层 图纸",
    "license-land-conversion": "tukar syarat tanah zoning 土地", "license-road-closure": "scaffolding permit guna jalan 脚手架", "license-cidb": "G1 G7 construction 建筑", "license-company-registration": "sdn bhd sole proprietor partnership 独资 合伙",
    "license-trademark": "brand logo 品牌 标志", "license-cosmetic": "beauty skincare 美容",
    "license-halal": "JAKIM JAIS MYeHALAL SPHM muslim logo 清真", "license-haccp": "food safety MS 1480 export 食品安全", "license-gmp": "good manufacturing practice MS 1514 food factory 食品工厂",
    "license-mesti": "KKM MOH FoSIM food handler typhoid restaurant stall kitchen home 食品处理 伤寒 餐厅 厨房", "license-wrt": "KPDN foreign wholesale retail distributive ecommerce online shop 外资 批发 零售 外国人 网店",
    "license-import-export": "AP customs HS code ePermit MITI kastam 海关 进口 出口", "license-maqis": "quarantine pet dog cat fruit meat vegetable agriculture 检疫 宠物 水果 肉类 农产品",
    "service-compliance": "customs LMW HS code DVS pet MPOB MTIB rubber MDA medical device SIRIM TNB KDN pest 宠物 海关 医疗器材",
    "guide-mida-manufacturing-licence": "factory manufacturing 工厂", "guide-mida-machinery-exemption": "MIDA customs sales tax 海关", "guide-certificate-of-origin": "export 出口", "guide-dosh-workplace": "safety JKKP PEMTK 安全",
    "guide-dosh-cf-pressure-plant": "JKKP air receiver compressor 空气压缩机", "guide-dosh-cf-lifting": "JKKP skylift escalator car hoist 升降机 扶梯", "guide-doe-environmental": "environment waste emission effluent 环境 废物 废水",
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
