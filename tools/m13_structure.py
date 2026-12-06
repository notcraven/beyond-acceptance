"""Module 13 hand pass, part 1: headings, callouts, dialogue, bullets, tables, cross-references, course framing, escapes.
Run once after tools/import_chapter.py. Then run m13_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/13")

def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)

def table_header(t):
    return re.sub(r"\|  \|  \|  \|\n\| :-: \| :-: \| :-: \|\n(\|[^\n]+\|)\n", r"\1\n| --- | --- | --- |\n", t)

def bullets(t, leads, sep=". "):
    for lead in leads:
        a = f"  - {lead}{sep}"
        t = R(t, a, f"- **{lead}{sep.strip()}** ")
    return t

def p1(t):
    t = R(t, "## Why Trauma Deserves Its Own Chapter", "## Why Trauma Deserves Its Own Module")
    t = R(t, "If you have read the preceding chapters of this course,", "If you have worked through the earlier modules of this course,")
    t = R(t, "It surfaces in the grief chapter as", "It surfaces in the grief module as")
    t = R(t, "It is flagged in the somatic work section as a reason to proceed with caution, and in the modality adaptations chapter as the context",
             "It is flagged in Module 14’s somatic work section as a reason to proceed with caution, and in its modality adaptations as the context")
    return t

def p2(t):
    t = R(t, "### Medical Trauma", "## Medical Trauma")
    return R(t, '!!! note "Clinical Note"\n    . Many', '!!! note "Clinical Note"\n    Many')

def p3(t):
    t = R(t, "### Fetishization as Trauma", "## Fetishization as Trauma")
    t = R(t, "individuals’s", "individuals’")
    t = R(t, "### Explicit fetishization", "#### Explicit fetishization")
    t = R(t, "### The “chaser” phenomenon", "#### The “chaser” phenomenon")
    return t

def p4(t):
    t = R(t, "### Clinical Presentations", "## Clinical Presentations")
    for lead in ["Distrust of desire", "Complicated relationship to desirability", "Body-focused shame with relational triggers",
                 "Difficulty with disclosure", "Ambivalent presentation of relational harm"]:
        t = R(t, f"  - {lead}: ", f"- **{lead}:** ")
    t = R(t, "  - Signs of clinician fetishization to self-examine: ", "**Signs of clinician fetishization to self-examine:** ")
    t = R(t, '!!! caution "Caution"\n    : The appreciation trapClinicians', '!!! caution "The appreciation trap"\n    Clinicians')
    t = R(t, "### Naming the experience", "#### Naming the experience")
    t = R(t, "### Separating desire from degradation", "#### Separating desire from degradation")
    t = R(t, "\nAddressing the legacy of being “lucky to be wanted”\n", "\n### Addressing the legacy of being “lucky to be wanted”\n")
    m = re.search(r'!!! quote ""\n    (Clinician: .*?)\n', t)
    parts = re.split(r"(?<=[.?!”]) (?=(?:Clinician|Client): )", m.group(1))
    body = "\n\n".join("    " + re.sub(r"^(Clinician|Client): ", r"**\1:** ", p) for p in parts)
    t = t.replace(m.group(0), '!!! script "In session"\n' + body + "\n")
    t = R(t, "in its companion chapter:", "in Module 7:")
    t = R(t, "the voyeurism problem from Module 13", "the voyeurism problem from Module 15")
    t = R(t, '!!! important "Closing Reflection"', '!!! takeaway "Closing reflection"')
    return t

def p5(t):
    t = R(t, "the somatic work section of this course,", "the somatic work section in Module 14,")
    return R(t, "the CBT adaptation discussed in Module 12", "the CBT adaptation discussed in Module 14")

def p6(t):
    t = R(t, "### Prolonged Exposure", "## Prolonged Exposure")
    return R(t, "Module 12 introduced the principle", "Module 14 introduces the principle")

def p7(t):
    t = R(t, '!!! caution "Caution"\n    . Some', '!!! caution "Caution"\n    Some')
    return t.replace("\\\\*", "*")

def p8(t):
    t = R(t, "### Crisis Intervention, Suicidality, and Safety Planning", "## Crisis Intervention, Suicidality, and Safety Planning")
    t = R(t, "(see Modules 18–20)", "(see Modules 20–22)")
    return table_header(t)

def p9(t):
    t = R(t, "### Navigating Psychiatric Hospitalization", "## Navigating Psychiatric Hospitalization")
    t = bullets(t, ["Calling ahead", "Documenting identity in the referral", "Preparing the client", "Following up"])
    t = R(t, "Module 14 addresses the political", "Module 16 addresses the political")
    m = re.search(r'!!! script "Scripted Example"\n    \*\n\n    (\*Instead of:\*.*?)\n', t)
    s = m.group(1).replace("”*Try:*", "”\n\n    *Try:*").replace("”*The difference:*", "”\n\n    *The difference:*")
    t = t.replace(m.group(0), '!!! script "Scripted example"\n    ' + s + "\n")
    m = re.search(r'!!! quote ""\n    \*(Crisis work with transgender clients.*?)\*\n', t)
    t = t.replace(m.group(0), '!!! takeaway ""\n    ' + m.group(1) + "\n")
    return t.replace("\n  - ", "\n- ")

def p10(t):
    t = R(t, '!!! note "Clinical Note"\n    . The political', '!!! note "Clinical Note"\n    The political')
    t = R(t, "(addressed in Module 14)", "(addressed in Module 16)")
    return table_header(t)

F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8, 9: p9, 10: p10}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    assert '!!! quote ""' not in t or n in (), n
    p.write_text(t)
# added subheads (screens over ~450 words)
for n, a, h in [(5, "Target selection presents its own complexity.", "### Target Selection and the Cognitive Interweave"),
                (10, "Stabilization takes priority.", "### Stabilization First")]:
    p = D / f"lesson-{n}.md"; t = p.read_text(); p.write_text(R(t, "\n\n" + a, "\n\n" + h + "\n\n" + a))
print("ok")
