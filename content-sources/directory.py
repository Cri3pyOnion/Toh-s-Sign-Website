"""The site's directory: every service, license page and guide, in groups. Used by the menu, the homepage and the license pages."""
import re
from guides_content import GUIDES
from licenses_content import LICENSES

SERVICES = ["business", "entertainment", "advertisement", "engineering", "compliance"]
GROUPS = [
    ("premises", "Business premises", "营业场所", ["service-business", "license-factory", "license-warehouse", "license-hotel", "license-fire-safety"]),
    ("fnb", "Food, drink and entertainment", "餐饮与娱乐", ["service-entertainment", "license-liquor", "license-entertainment", "license-artist-permit"]),
    ("works", "Signboards, drawings and works", "招牌、图则与工程", ["service-advertisement", "license-billboard", "service-engineering", "license-renovation", "license-road-closure", "license-cidb"]),
    ("company", "Company and brand", "公司与品牌", ["license-company-registration", "license-trademark", "license-cosmetic"]),
    ("industry", "Industry compliance", "行业合规", ["service-compliance"] + ["guide-" + g["slug"] for g in GUIDES]),
]


def labels(out, z):
    """Name of every page, in one language."""
    lang = "zh" if z else "en"
    home = (out / ("zh.html" if z else "index.html")).read_text(encoding="utf-8")
    names = {f"service-{k}": re.search(rf'<li><a href="service-{k}{z}\.html">(.*?)</a></li>', home)[1] for k in SERVICES}
    names.update({"license-" + l["slug"]: l[lang]["name"] for l in LICENSES})
    names.update({"guide-" + g["slug"]: g[lang]["nav"] for g in GUIDES})
    return names


def directory(out, z):
    """[(key, group title, [(file, label)])] for one language."""
    names = labels(out, z)
    return [(k, zh if z else en, [(f"{p}{z}.html", names[p]) for p in pages]) for k, en, zh, pages in GROUPS]
