"""Appendix E (Advocacy Self-Assessment) → content/advocacy-assessment.yml.

Raw text: doc line 11178 to the end (December 7, 2026 export), saved to source/appx/e.md
(gitignored). The text is Cort's; changes are course framing and cross-references only,
logged in tools/EDITORIAL-NOTES.md.
"""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
raw = (ROOT / "source/appx/e.md").read_text(encoding="utf-8")


def clean(t):
    t = t.replace("\\_", "_").replace("\\.", ".").strip()
    t = re.sub(r"\(see Ch\. 14\)", "(see Module 16)", t)
    t = re.sub(r"\(see Ch\. (\d+)\)", r"(see Module \1)", t)
    t = t.replace("Chapter 17: Advocacy as Professional Practice", "Module 17: Advocacy as Professional Practice")
    t = t.replace("the chapter provides", "the module provides")
    t = t.replace("Chapter 17 makes the case", "Module 17 makes the case")
    t = t.replace("Chapter 18 addresses this dynamic", "Module 18 addresses this dynamic")
    return t


lines = [l.rstrip() for l in raw.split("\n") if l.strip()]
out = {"title": "Advocacy Self-Assessment",
       "subtitle": clean(lines[2].strip("*")),
       "how": [], "scale": [], "sections": [], "callouts": {}, "reflection": {}}

# How to use: paragraphs between the "How to Use" heading and the Clinical Note table
i = lines.index("# How to Use This Assessment") + 1
while not lines[i].startswith("|"):
    l = clean(lines[i])
    m = re.match(r"^(Not Yet|Developing|Consistent|Priority): (.+)$", l)
    if m:
        out["scale"].append({"label": m.group(1), "meaning": m.group(2)})
    else:
        out["how"].append(l)
    i += 1


def callout(row, label):
    body = clean(row.strip("| ").strip())
    assert body.startswith(label), body[:40]
    return body[len(label):].strip()


out["callouts"]["companion"] = callout(lines[i + 2], "Clinical Note")

# Sections
for m in re.finditer(r"^# Section \d: (.+)$", raw, re.M):
    pass
sec_idx = [k for k, l in enumerate(lines) if re.match(r"^# Section \d: ", l)]
for n, k in enumerate(sec_idx):
    title = lines[k].split(": ", 1)[1]
    intro = clean(lines[k + 1])
    header = [c.strip() for c in lines[k + 4].strip("|").split("|")]
    items = []
    j = k + 5
    while j < len(lines) and lines[j].startswith("| ") and "□" in lines[j]:
        items.append(clean(lines[j].strip("|").split("|")[0]))
        j += 1
    out["sections"].append({"title": title, "table_title": header[0], "intro": intro, "items": items})
    if n == len(sec_idx) - 1:
        out["callouts"]["tokenization"] = callout(lines[j + 2], "A Note on Tokenization")

# Reflection and action planning
k = lines.index("# Reflection and Action Planning")
ref = out["reflection"]
ref["intro"] = clean(lines[k + 1])
k = lines.index("## Review Your Patterns")
ref["patterns"] = [clean(re.sub(r"^\d\\?\.\s*", "", lines[k + q])) for q in (1, 2, 3)]
k = lines.index("## Set Your Next Steps")
ref["next_intro"] = clean(lines[k + 1])
ref["next_fields"] = [clean(lines[k + q]).rstrip(":") for q in (2, 3, 4, 5)]
k = lines.index("## Accountability")
ref["accountability"] = [clean(re.sub(r"^\d\\?\.\s*", "", lines[k + q])) for q in (1, 2)]
out["callouts"]["final"] = callout([l for l in lines if "A Final Reflection" in l][0], "A Final Reflection")

total = sum(len(s["items"]) for s in out["sections"])
assert total == 37, total
assert not re.search(r"\bCh\.|\bChapter\b|\bbook\b", yaml.safe_dump(out)), "framing left"
(ROOT / "content/advocacy-assessment.yml").write_text(
    "# Appendix E, written by tools/appendix_e_structure.py from the manuscript (Cort's wording).\n"
    + yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(f"wrote content/advocacy-assessment.yml: {len(out['sections'])} sections, {total} items")
