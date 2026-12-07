"""Module 21 hand pass, part 1: headings, callouts, dialogue, framing, fact and citation fixes.
Reads the raw imports in /tmp/m21_raw, writes content/modules/21; then run m21_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/21")
RAW = Path("/tmp/m21_raw")

# Chapter 21 uses ## for sections and ### for subsections; the importer flattened both to ###.
SUBSECTIONS = {"A Different Kind of Coming Out", "Doxxing and Non-Consensual Outing", "Harassment and Targeted Campaigns",
               "Misinformation and Predatory Content", "“The Internet Did This to My Child”", "Access Restriction as Safety Measure",
               "Centering the Client", "Five Questions for Clinical Engagement", "Integration as a Therapeutic Goal"}


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def levels(t):
    def fix(m):
        h = m.group(1)
        return ("### " if h in SUBSECTIONS else "## ") + h
    return re.sub(r"^### (.+)$", fix, t, flags=re.M)


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


SPEAKERS = "Clinician|Client|Parent|Therapist|Ellis"


def dialogue(t):
    def fix(m):
        body = m.group(1).strip().replace("\\\\[", "[").replace("\\\\]", "]")
        parts = re.split(rf"(?=\b(?:{SPEAKERS}):)", body)
        lines = [re.sub(rf"^({SPEAKERS}):\s*", r"**\1:** ", p.strip()) for p in parts if p.strip()]
        return '!!! script "In session"\n' + "\n\n".join("    " + l for l in lines) + "\n"
    return re.sub(rf'!!! quote ""\n    ((?:{SPEAKERS}):[^\n]*)\n', fix, t)


def common(t):
    t = re.sub(r"\bKai\b", "Ellis", t)  # renamed at Cort’s request (Module 22 and others also had a Kai)
    t = levels(t)
    t = t.replace('!!! quote ""\n    *', '!!! case ""\n    *')
    return table_header(dialogue(t))


def p1(t):
    t = "## Digital Identity and Online Spaces\n\n" + t
    t = R(t, "specific platforms will change faster than any book can track.", "specific platforms will change faster than any course can track.")
    # The 2022 Trevor survey reports lower suicide-attempt rates with access to LGBTQ-affirming spaces (not online spaces
    # specifically) and lists online communities among sources of joy; it doesn't call online spaces a primary source.
    t = R(t, "found that online spaces were a primary source of community and identity-relevant information, and that youth who had access to affirming online spaces reported lower rates of attempting suicide.",
          "found that those with access to LGBTQ-affirming spaces reported significantly lower rates of attempting suicide, and respondents named online communities and support among their sources of joy.")
    return common(t)


def p2(t):
    return common(t)


def p3(t):
    # The 92,000-respondent findings are in the Early Insights report (James et al., 2024), not a report on Black respondents
    t = R(t, "(Advocates for Trans Equality, 2024)", "(James et al., 2024)")
    t = R(t, "(Hammack & Manago, 2024)", "(Hammack & Manago, 2025)")
    return common(t)


def p4(t):
    t = R(t, "may change faster than a book can track,", "may change faster than a course can track,")
    return common(t)


def p5(t):
    t = R(t, "Turban et al. (2022), analyzing national CDC Youth Risk Behavior Survey data from over 90,000 adolescents,",
          "Turban et al. (2022), analyzing CDC Youth Risk Behavior Survey data from over 90,000 adolescents in 16 states,")
    t = R(t, "The Trevor Project’s (2022) survey data consistently show that LGBTQ+ youth who had access to affirming online spaces reported lower rates of attempting suicide compared to those who did not.",
          "The Trevor Project’s (2022) survey found that LGBTQ+ youth with access to LGBTQ-affirming spaces reported significantly lower rates of attempting suicide, and for many young people, online spaces are where that affirmation is available (Austin et al., 2020).")
    return common(t)


def p6(t):
    return common(t)


def p7(t):
    t = R(t, '!!! note "A Note on Currency"', '!!! note "A note on currency"')
    t = R(t, "Others that do not yet exist may have become central to your clients’ lives.This is expected.",
          "Others that do not yet exist may have become central to your clients’ lives.\n\n    This is expected.")
    return common(t)


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7}
for n, f in F.items():
    t = f((RAW / f"lesson-{n}.md").read_text())
    low = t.lower()
    assert "|  |" not in t and '!!! quote ""' not in t and " book" not in low and "chapter" not in low and "reader" not in low and "\\[" not in t, n
    (D / f"lesson-{n}.md").write_text(t)
print("ok")
