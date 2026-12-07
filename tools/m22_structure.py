"""Module 22 hand pass, part 1: subheads, lists, lead-ins, framing, cross-references, fact and citation fixes.
Reads the raw imports in /tmp/m22_raw, writes content/modules/22; then run m22_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/22")
RAW = Path("/tmp/m22_raw")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def leads(t, labels):
    for lab in labels:
        t = R(t, "\n" + lab + " ", "\n**" + lab + "** ")
    return t


def cites(t):
    # Parkin (2024) in the NYT: the article is Zachary Small's “Video Games Let Them Choose a Role. Their Transgender
    # Identities Flourished” (December 2023). Han & Ho is in print 2026; McKenna et al. in print 2024; Morgan's thesis is 2020.
    return (t.replace("(Parkin, 2024)", "(Small, 2023)").replace("Han & Ho, 2024", "Han & Ho, 2026")
             .replace("McKenna et al., 2022", "McKenna et al., 2024").replace("Morgan, 2021", "Morgan, 2020"))


def p1(t):
    t = R(t, "feels like a departure from the rest of the book,", "feels like a departure from the rest of the course,")
    t = R(t, "This isn’t a chapter about gamification", "This isn’t a module about gamification")
    t = R(t, "\n\nThe stories behind those numbers are ones clinicians need to understand.", "\n\n### The Stories Behind the Numbers\n\nThe stories behind those numbers are ones clinicians need to understand.")
    return cites(t)


def p2(t):
    return cites(t)


def p3(t):
    t = R(t, "\n\nArthur Morgan, the protagonist of", "\n\n### Arthur Morgan\n\nArthur Morgan, the protagonist of")
    t = R(t, "\n\nArthur Morgan is not the only digital laboratory for masculinity.", "\n\n### Kratos\n\nArthur Morgan is not the only digital laboratory for masculinity.")
    t = R(t, "\n\n*Tell Me Why*, developed by", "\n\n### Tyler Ronan and Abby Anderson\n\n*Tell Me Why*, developed by")
    # Conway (2020) analyzes the series’ toxic masculinity; Morgan (2020) argues the 2018 game interrogates hegemonic
    # masculinity. Neither ranks it among the most nuanced explorations in any interactive medium.
    t = R(t, "Academic research has described this arc as one of the most nuanced explorations of masculine growth in any interactive medium (Conway, 2021; Morgan, 2021).".replace("Conway, 2021", "Conway, 2020"),
          "Academic analyses have examined how the series moves from celebrating that rage to questioning it (Conway, 2020; Morgan, 2020).")
    return cites(t)


def p4(t):
    t = R(t, "\n\n*Infinity Nikki* is a particularly clear example,", "\n\n### Ordinary Feminine Experience\n\n*Infinity Nikki* is a particularly clear example,")
    return cites(t)


def p5(t):
    t = R(t, "Module 12 discussed narrative therapy’s principle of externalization", "Module 14 discussed narrative therapy’s principle of externalization")
    return cites(t)


def p6(t):
    m = re.search(r'!!! quote ""\n((?:    \*“[^\n]*”\*\n\n?)+)', t)
    qs = re.findall(r"\*(“[^\n]*”)\*", m.group(1))
    assert len(qs) == 4, qs
    t = t.replace(m.group(0), "\n".join("- " + q for q in qs) + "\n")
    t = leads(t, ["Consistent cross-gender character creation.", "Strong emotional reactions to in-game identity moments.",
                  "Using game language to describe identity.", "Reluctance to stop playing or distress when games end.",
                  "The avatar as assessment tool.", "Narrative processing.", "The future self exercise."])
    t = R(t, "\neuphoria mapping. Ask", "\n**Euphoria mapping.** Ask")
    return table_header(cites(t))


def p7(t):
    t = R(t, "pair naturally with the therapeutic modalities discussed in Module 12.", "pair naturally with the therapeutic modalities discussed in Module 14.")
    t = R(t, "\neuphoria Mapping\n", "\n### Euphoria Mapping\n")
    t = t.replace("\nObjective: ", "\n**Objective:** ")
    assert t.count("**Objective:**") == 4
    return cites(t)


def p8(t):
    for q in ["Does the client feel more connected or less connected to themselves after playing?",
              "Is the client’s gaming life enriching or replacing other aspects of their life?",
              "Can the client reflect on their gaming with curiosity?",
              "Is the client’s in-game identity integrated with or compartmentalized from their real-world identity?"]:
        t = R(t, "\n" + q + " ", "\n**" + q + "** ")
    t = R(t, "the same skill this entire book has been building:", "the same skill this entire course has been building:")
    t = R(t, "themes explored in depth in Module 8.", "themes explored in depth in Module 9.")
    return cites(t)


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8}
for n, f in F.items():
    t = f((RAW / f"lesson-{n}.md").read_text())
    low = t.lower()
    assert "|  |" not in t and '!!! quote ""' not in t and " book" not in low and "chapter" not in low and "reader" not in low and "Parkin" not in t, n
    (D / f"lesson-{n}.md").write_text(t)
print("ok")
