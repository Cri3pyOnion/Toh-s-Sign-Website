"""Last step after the page builders: hyphenated words (hassle-free, on-premises) stay on one line,
and on Chinese pages there is a space between Chinese and numbers or Latin words.
Run from redesign/: python -X utf8 -I ../content-sources/keep_words.py . (safe to run again)"""
import re, sys
from pathlib import Path
SKIP = re.compile(r"(<(?:script|style|title|textarea|option)\b.*?</(?:script|style|title|textarea|option)>|<!--.*?-->|<span class=\"nb\">.*?</span>|<[^>]+>)", re.S)
WORD = re.compile(r"(?<![\w@./-])[A-Za-z]{2,9}(?:-[A-Za-z]{2,9}){1,2}(?![\w@/-]|\.\w)")
GAP = re.compile(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9%+])(?=[\u4e00-\u9fff])")
done = 0
for p in sorted(Path(sys.argv[1]).glob("*.html")):
    s = p.read_text(encoding="utf-8")
    i = s.index("<body")
    parts = SKIP.split(s[i:])
    if 'lang="zh-Hans"' in s[:300]:
        parts = [x if k % 2 else GAP.sub(" ", x) for k, x in enumerate(parts)]
    out = "".join(x if k % 2 else WORD.sub(r'<span class="nb">\g<0></span>', x) for k, x in enumerate(parts))
    # A mark next to such a word stays with it: without this a comma could start the next line.
    out = re.sub(r'([(“‘（「]*)<span class="nb">([^<]*)</span>([,.;:!?)”’，。、；：！？）」]*)', r'<span class="nb">\1\2\3</span>', out)
    if out != s[i:]:
        p.write_text(s[:i] + out, encoding="utf-8", newline="\n"); done += 1
print("ok", done, "pages")
