"""Module 19 hand pass, part 1: headings, callouts, lists, framing, citation fixes, and the Part Five page.
Restore the raw imports first (/tmp/m19_raw), then run this, then m19_edit.py."""
import re
from pathlib import Path
ROOT = Path("/home/claude/beyond-acceptance/content")
D = ROOT / "modules/19"
RAW = Path("/tmp/m19_raw")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def cases(t):
    """Italic vignette boxes are case boxes."""
    return t.replace('!!! quote ""\n    *', '!!! case ""\n    *')


def dialogue(t):
    def fix(m):
        parts = re.split(r"(?=\b(?:Clinician|Client):)", m.group(1).strip())
        lines = [re.sub(r"^(Clinician|Client):\s*", r"**\1:** ", p.strip()) for p in parts if p.strip()]
        return '!!! script "In session"\n' + "\n\n".join("    " + l for l in lines) + "\n"
    return re.sub(r'!!! quote ""\n    ((?:Client|Clinician):[^\n]*)\n', fix, t)


def bullets_after(t, intro, n):
    """The n quoted-question paragraphs after `intro` become a bulleted list."""
    i = t.index(intro) + len(intro)
    rest = t[i:]
    paras = rest.split("\n\n")
    assert paras[0] == "", repr(paras[0][:40])
    qs = paras[1:n + 1]
    assert all(q.startswith("“") for q in qs), qs
    return t[:i] + "\n\n" + "\n".join("- " + q for q in qs) + "\n\n" + "\n\n".join(paras[n + 1:])


def p1(t):
    t = R(t, "Modules 4 and 5 of this course do the same,", "Modules 4 and 5 do the same,")
    t = R(t, "But if those chapters represent the medical milestones, this module addresses", "But if those modules represent the medical milestones, this module addresses")
    t = R(t, "It is the first chapter in Part Five", "It is the first module in Part Five")
    # The 2022 USTS Early Insights report doesn't cover swimming; sources found at Cort's request
    t = R(t, "they deserve clinical attention (James et al., 2024).", "they deserve clinical attention (Caudwell, 2020; Lightner et al., 2024).")
    return dialogue(cases(t))


def p2(t):
    for w in ("Binding involves", "Tucking involves", "Packing refers", "Padding involves"):
        a, b = w.split(" ", 1)
        t = R(t, w, f"**{a}** {b}")
    # Peitzmeier et al. (2017): the fifth author is Kimberlynn Acevedo (entry corrected in references.md)
    return cases(t)


def p3(t):
    t = R(t, "\n\nIt is also important to note that not every transmasculine client experiences hair loss as grief.", "\n\n### When Hair Loss Is Recognition\n\nIt is also important to note that not every transmasculine client experiences hair loss as grief.")
    t = t.replace("Bradford et al., 2019", "Bradford et al., 2021")
    return cases(t)


def p4(t):
    t = R(t, "### Transfeminine Clients and Hair", "## Transfeminine Clients and Hair")
    # Bradford et al. found hair removal is the most commonly pursued gender-affirming medical intervention among
    # transfeminine people; the study doesn't rank facial hair against voice or bone structure.
    t = R(t, "Facial hair is often the single most dysphoria-inducing feature for transfeminine clients: more distressing than voice, more distressing than bone structure, more distressing than any other feature that estrogen cannot change (Bradford et al., 2019).",
          "Facial hair is often one of the most dysphoria-inducing features for transfeminine clients, and one that estrogen cannot change. Hair removal is the most commonly pursued gender-affirming medical intervention among transfeminine people (Bradford et al., 2021).")
    t = t.replace("Bradford et al., 2019", "Bradford et al., 2021")
    # Coverage varies by plan and state; wording softened at Cort's request
    t = R(t, "Neither is typically covered by insurance.", "Insurance coverage for either is inconsistent: it varies by plan and state, and many clients pay out of pocket.")
    t = R(t, "\n\nScalp hair loss is the second front,", "\n\n### Scalp Hair Loss\n\nScalp hair loss is the second front,")
    t = cases(t)
    # Danielle and Marcus: one table cell in the doc, separated by a rule; the commentary after Danielle's story is plain text
    t = R(t, "\n\n!!! case \"\"\n    *Danielle has been on estrogen", "\n\n### Danielle\n\n!!! case \"\"\n    *Danielle has been on estrogen")
    m = re.search(r"(    \*“You’re asking me if I’m sure I’m trans,” she says\. “Because I shaved my head\.”\*)(The therapist has, without intending to,.*?exactly that\.)-----(\*Marcus has been on testosterone[^\n]*)\n", t)
    assert m
    t = t.replace(m.group(0), m.group(1) + "\n\n" + m.group(2) + "\n\n### Marcus\n\n!!! case \"\"\n    " + m.group(3) + "\n")
    return t


def p5(t):
    t = R(t, "### Why Two Vignettes", "## Why Two Vignettes")
    t = R(t, "A reader who has absorbed this module may reasonably ask:", "A learner who has absorbed this module may reasonably ask:")
    t = R(t, "the clinical knowledge the book is asking her to develop?", "the clinical knowledge the course is asking her to develop?")
    t = R(t, "The knowledge in these chapters is meant", "The knowledge in these modules is meant")
    t = R(t, "(APA, 2015)", "(American Psychological Association [APA], 2015)")  # APA 2022 (psychiatric) is also cited in this module
    t = R(t, '!!! important "What This Means in the Room"', '!!! important "What this means in the room"')
    t = R(t, "take it seriously (Bradford et al., 2019).Ask about it if", "take it seriously (Bradford et al., 2021).\n\n    Ask about it if")
    return t


def p6(t):
    return cases(t)


def p7(t):
    # The 2015 USTS (James et al., 2016) reported the restroom-avoidance health effects; the 2022 Early Insights report doesn't
    t = R(t, "including urinary tract infections and chronic dehydration (Herman, 2013; James et al., 2024).",
          "including urinary tract infections and chronic dehydration (Herman, 2013; James et al., 2016).")
    t = t.replace("Bradford et al., 2019", "Bradford et al., 2021")
    t = bullets_after(t, "Simple questions can open this territory:", 4)
    return table_header(t)


def p8(t):
    t = R(t, "the embodiment work described in this module may need", "the embodiment work described in this module may need")
    t = bullets_after(t, "Adding even a few questions can open this territory early in treatment:", 4)
    t = t.replace("Bradford et al., 2019", "Bradford et al., 2021")
    return table_header(t)


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8}
for n, f in F.items():
    t = f((RAW / f"lesson-{n}.md").read_text())
    low = t.lower()
    assert "|  |" not in t and '!!! quote ""' not in t and " book" not in low and "chapter" not in low and "reader" not in low, n
    (D / f"lesson-{n}.md").write_text(t)

# Part Five introduction
t = (RAW / "part-5.md").read_text()
t = R(t, "The four chapters in Part Five", "The four modules in Part Five")
t = R(t, "This is the chapter no other book in this space contains.", "This is the module no other course in this space contains.")
t = R(t, "The chapter provides a framework for clinicians who don’t game", "The module provides a framework for clinicians who don’t game")
assert "chapter" not in t.lower() and " book" not in t.lower(), [l for l in t.split("\n") if "chapter" in l.lower() or " book" in l.lower()]
(ROOT / "pages/part-5.md").write_text(t)
print("ok")
