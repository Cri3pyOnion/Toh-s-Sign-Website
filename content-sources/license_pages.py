"""Gathers the wording of every license page into one shape: {page id: dict(lead, wa, sections)}, in one language.
A section is (id, heading or None, [(kind, items)]). Wording lives in detail_content.py, licenses_content.py, guides_content.py, prepare_content.py and faq_content.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from detail_content import EXTRA, PAGES
from directory import labels
from faq_content import FAQ
from guides_content import GUIDES
from licenses_content import LICENSES
from prepare_content import PREPARE

T = {
    "": dict(lang="en", home="./", services="Services", crumb="Breadcrumb", sections="Sections", ask="WhatsApp us about this", check="Not sure? Take the license check", toc="On this page",
             related="Related licenses", talk="Talk to us about this", call="Call", hours="Opening hours", all="See all licenses and approvals", cta="Every case is different. Tell us yours and we’ll confirm what applies, free of charge.", cta_btn="Get a free consultation",
             bar=dict(who="Who", **{"How we help you prepare": "How we help", "What the application includes": "What it includes", "Approvals we obtain for you": "Approvals"}, before="Before", docs="Documents", steps="Process", faq="Questions", related="Related"),
             h=dict(glance="At a glance", who="Who needs it", handle="What we handle", docs="Documents to prepare", steps="How the process works", know="Good to know", faq="Common questions"),
             agency="Agency", criteria="What MIDA looks at", send_h="What to send us first", send_lead="Send what you have. We confirm your exact list in the free consultation.",
             guide_lead="Requirements depend on your type of application. We confirm your exact list in the free consultation.",
             docs_lead="Requirements differ by council and by trade. We confirm your exact list in the free consultation.", docs_note="Tick what you already have. Your ticks stay in this browser tab until you close it, and nothing is sent until you press the button.",
             docs_intro="Hi Toh’s Sign, I’m asking about: {}.", have="I already have:", missing="I still need help with:", count="{n} of {t} ready", group="{n} of {t}", send="Send this list on WhatsApp"),
    "-zh": dict(lang="zh", home="zh.html", services="服务", crumb="面包屑导航", sections="目录", ask="用 WhatsApp 咨询此项", check="不确定？做个执照测试", toc="本页内容",
                related="相关执照", talk="和我们聊聊", call="致电", hours="营业时间", all="查看所有执照与审批", cta="每个个案都不同。告诉我们您的情况，我们会免费确认适用的项目。", cta_btn="获取免费咨询",
                bar={},
                h=dict(glance="重点一览", who="哪些情况需要", handle="我们办理的项目", docs="需要准备的文件", steps="申请流程", know="须知", faq="常见问题"),
                agency="主管部门", criteria="MIDA 审核的标准", send_h="请先发给我们的资料", send_lead="请先提供手上已有的资料。我们会在免费咨询时确认您的确切清单。",
                guide_lead="所需文件视申请类型而定。我们会在免费咨询时确认您的确切清单。",
                docs_lead="各市政局及行业的要求不同。我们会在免费咨询时确认您的确切清单。", docs_note="勾选您已经有的文件。勾选记录只保留在此浏览器标签页，关闭后即删除；按下按钮之前，不会发送任何资料。",
                docs_intro="您好 Toh’s Sign，我想咨询：{}。", have="我已经准备好：", missing="我还需要协助：", count="已准备 {n} / {t} 项", group="{n} / {t}", send="用 WhatsApp 发送这份清单"),
}
def from_license(lic, lang):
    """A page kept in licenses_content.py, in the shared section order: glance first, "know" last."""
    d, x = lic[lang], EXTRA[lic["slug"]][lang]
    glance, secs = [], []
    for sid, head, kind, items in d["sections"]:
        if sid == "what":
            glance.append((kind, items))
        elif not head:
            secs[-1][2].append((kind, items))
        elif sid == "docs":
            secs.append(["docs", None, [("docs", [(None, items)])]])
        else:
            secs.append([sid, None if sid == "know" else head, [(kind, items)]])
    secs = [["glance", None, glance + [("rows", x["rows"])]]] + secs
    for new in x.get("new", []):
        before = {"who": ("",), "docs": ("send", "steps", "know")}.get(new[0], ("know",))  # documents come before the steps on every page
        at = 1 if new[0] == "who" else next((i for i, s in enumerate(secs) if s[0] in before), len(secs))
        secs.insert(at, list(new))
    if x.get("know"):
        next(s for s in secs if s[0] == "know")[2].append(("ticks", x["know"]))
    ids = [s[0] for s in secs]
    if "docs" in ids and "steps" in ids and ids.index("docs") > ids.index("steps"):  # documents first, as on every other page
        secs.insert(ids.index("steps"), secs.pop(ids.index("docs")))
    return dict(name=x["name"], lead=d["lead"], wa=d["wa"], sections=secs) | ({"docs_lead": x["docs_lead"]} if x.get("docs_lead") else {})


def from_guide(g, lang, t):
    d = g[lang]
    know = [("know", None, [("ticks", d["notes"])])] if d.get("notes") else []
    crit = [("criteria", t["criteria"], [("rows", d["criteria"])])] if d.get("criteria") else []
    return dict(lead=d["lead"], wa=d["wa"], cta=d["cta"], docs_lead=t["guide_lead"], sections=[
        ("glance", None, [("p", d["what"]), ("rows", [(t["agency"], g["agency"])])]), ("who", None, [("ticks", d["who"])]), *crit, ("handle", None, [("ticks", d["help"])]),
        ("docs", None, [("docs", d["docs"])]), ("steps", None, [("steps", d["steps"])]), *know, ("faq", None, [("faq", d["faq"])])])


MARK = dict.fromkeys(("who", "before", "closed", "know", "no", "extra", "if", "kinds", "where", "ask", "sign"), "dot") | {"temp": "ring"}


def prepared(pid, d, lang, t):
    """Adds what to prepare and how it works to the pages that lack them (prepare_content.py): documents, then steps, then the notes."""
    x = PREPARE.get(pid)
    if not x:
        return
    secs = [s for s in d["sections"] if s[0] not in x.get("drop", ())]
    new = x[lang]
    if new.get("docs"):
        at = next((i for i, s in enumerate(secs) if s[0] in ("steps", "know", "sign")), len(secs))
        secs.insert(at, ["docs", t["send_h"] if x.get("head") else None, [("docs", new["docs"])]])
        if x.get("head"):
            d["docs_lead"] = t["send_lead"]
    if new.get("steps"):
        at = 1 + next(i for i, s in enumerate(secs) if s[0] == "docs")
        secs.insert(at, ["steps", None, [("steps", new["steps"])]])
    d["sections"] = secs


def pages(z):
    """Every license page in one language ("" for English, "-zh" for Chinese)."""
    t = T[z]
    lang, names = t["lang"], labels(z)
    out = {p["id"]: p[lang] for p in PAGES}
    out.update({"license-" + l["slug"]: from_license(l, lang) for l in LICENSES if l["slug"] in EXTRA})
    out.update({"guide-" + g["slug"]: from_guide(g, lang, t) for g in GUIDES})
    assert set(out) == set(names), set(out) ^ set(names)
    for pid, d in out.items():
        prepared(pid, d, lang, t)
        assert {"docs", "steps"} <= {x[0] for x in d["sections"]}, pid
    for pid, qa in FAQ.items():  # every license page ends with its questions; the guides bring their own
        out[pid]["sections"] = list(out[pid]["sections"]) + [("faq", None, [("faq", qa[1 if z else 0])])]
    assert all(d["sections"][-1][0] == "faq" for d in out.values())
    return out
