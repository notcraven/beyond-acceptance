"""Module 14 hand pass, part 1: headings, callouts, bullets, tables, escapes.
Run once after tools/import_chapter.py. Then run m14_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/14")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def table_header(t):
    """Empty first row from the doc export -> the real header row."""
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def cases(t):
    """Italic story boxes become case boxes."""
    return re.sub(r'!!! quote ""\n    \*', '!!! case ""\n    *', t)


def leads(t, items, sep=". "):
    """Bold a paragraph's lead-in label."""
    for lead in items:
        t = R(t, f"\n\n{lead}{sep}", f"\n\n**{lead}{sep.strip()}** ")
    return t


def glued(t, header, label, sep="”“", bullet=False):
    """A quote box whose lines the export glued together -> one line per paragraph or bullet."""
    m = re.search(r'!!! quote ""\n    (' + re.escape(header) + r'.*?)\n', t)
    parts = m.group(1).replace(sep, sep[0] + "\n" + sep[1]).split("\n")
    body = "\n".join(f"    - {p}" for p in parts) if bullet else "\n\n".join("    " + p for p in parts)
    return t.replace(m.group(0), f'!!! script "{label}"\n{body}\n')


def p1(t):
    t = cases(t)
    t = R(t, '!!! quote ""\n    “You’ve been rejected', '!!! script "In session"\n    “You’ve been rejected')
    return table_header(t)


def p2(t):
    t = R(t, "### The Adapted Thought Record", "## The Adapted Thought Record")
    t = R(t, "Ashley, 2019", "Ashley, 2021")  # in print 2021 (online 2019); see references.md
    t = R(t, "### Clinical Note\n\nGender-affirming activities to include on the behavioral activation menu:",
          '!!! note "Clinical Note"\n    Gender-affirming activities to include on the behavioral activation menu:')
    t = R(t, "\n    Gender-affirming activities to include on the behavioral activation menu: voice practice",
          "\n    Gender-affirming activities to include on the behavioral activation menu: voice practice")
    return table_header(t)


def p3(t):
    t = leads(t, ["Radical acceptance of the present moment", "Radical acceptance of identity",
                  "Radical acceptance of the body as permanent", "DEAR MAN for medical advocacy",
                  "FAST for family boundaries", "GIVE with safety assessment"])
    t = glued(t, "“I can acknowledge", "Holding both")
    m = re.search(r'!!! quote ""\n    \*DEAR MAN for a provider conversation:\*(.*?)\n', t)
    items = re.split(r"(?<=[.”])(?=(?:Express|Assert|Reinforce|Mindful|Appear confident|Negotiate): )", m.group(1))
    body = "\n".join("    - " + re.sub(r"^([A-Za-z ]+): ", r"**\1:** ", i) for i in items)
    t = t.replace(m.group(0), '!!! script "DEAR MAN for a provider conversation"\n' + body + "\n")
    # the AND in the "and" statements is emphasis; narration reads it as a word (SAY_AS_WORD)
    return cases(t)


def p4(t):
    t = cases(t)
    m = re.search(r'!!! quote ""\n    (“I’m not really trans\..*?)\n', t)
    parts = m.group(1).replace("”“", "”\n“").split("\n")
    return t.replace(m.group(0), "\n".join("- " + p for p in parts) + "\n")


def p5(t):
    t = cases(t)
    t = glued(t, "“When internalized transphobia", "Externalizing questions", bullet=True)
    t = leads(t, ["The medical narrative", "The suffering narrative", "The “born in the wrong body” narrative",
                  "The gatekeeping narrative", "The family narrative"], sep=": ")
    a = ("The first time they saw themselves correctly in a mirror. A moment of acceptance from someone who mattered. "
         "The first time they used their chosen name and it felt right. An act of courage (coming out, seeking care, "
         "setting a boundary) that they did despite the fear. The quiet certainty they carried even when everyone around "
         "them questioned it.")
    b = ("- The first time they saw themselves correctly in a mirror.\n- A moment of acceptance from someone who mattered.\n"
         "- The first time they used their chosen name and it felt right.\n- An act of courage (coming out, seeking care, "
         "setting a boundary) that they did despite the fear.\n- The quiet certainty they carried even when everyone around "
         "them questioned it.")
    return R(t, a, b)


def p6(t):
    t = cases(t)
    return R(t, '!!! caution "Caution"\n    When to pause body-based work. If a client',
             '!!! caution "When to pause body-based work"\n    If a client')


def p7(t):
    t = cases(t)
    t = leads(t, ["Grief for lost time", "Grief for the prior self", "Grief for relationships", "Grief for safety",
                  "Grief for what the body cannot become"])
    t = R(t, "\n\nLoss orientation involves", "\n\n**Loss orientation** involves")
    t = R(t, "\n\nRestoration orientation involves", "\n\n**Restoration orientation** involves")
    # the caution is about meaning-making; it sat after the collective grief section in the doc
    m = re.search(r'\n\n!!! caution "Caution"\n    This is not the same as silver-lining.*?\n', t)
    box = m.group(0)
    t = t.replace(box, "\n")
    a = "and the clinician’s role is to recognize it when it arrives."
    t = R(t, a, a + box.rstrip("\n"))
    return t.rstrip("\n") + "\n"


def p8(t):
    t = cases(t)
    for q in ["“Bring your awareness to your body.”", "“Notice the rise and fall of your chest as you breathe.”",
              "“Scan through your body from head to toe, noticing any sensations.”",
              "“Accept whatever you notice without judgment.”"]:
        t = R(t, f"\n\n{q} ", f"\n\n**{q}** ")
    for h in ["External Anchoring", "Choice-Based Body Awareness", "Breath Without Chest", "Visualization as Alternative",
              "Mindfulness of Emotions, Not of Body"]:
        t = R(t, f"### {h}", f"#### {h}")
    t = R(t, '!!! quote ""\n    “Let’s ground', '!!! script "Try this"\n    “Let’s ground')
    t = R(t, '!!! quote ""\n    “If you’d like', '!!! script "Try this"\n    “If you’d like')
    return t


def p9(t):
    return cases(t)


def p10(t):
    t = R(t, "### Treatment Planning: From Conceptualization to Integration", "## Treatment Planning: From Conceptualization to Integration")
    t = t.replace("\\*", "*")
    t = leads(t, ["Identifying the problems", "Setting goals", "Selecting interventions", "Building in flexibility",
                  "Using the client’s own resources"])
    t = R(t, '!!! important "Composite Vignette: Jaylen"', '!!! case "Composite vignette: Jaylen"')
    for lab in ["Cognitive", "Emotional regulation", "Values", "Narrative", "Grief", "Intersectionality"]:
        t = R(t, f"*{lab}: *", f"*\n\n    **{lab}:** *")
    t = R(t, "dimensions:*\n\n", "dimensions:*\n\n")
    return table_header(t)


def p11(t):
    t = R(t, "### Integration Within a Single Session", "## Integration Within a Single Session")
    t = leads(t, ["Let the client’s needs determine the modality, not the other way around", "Sequence deliberately",
                  "Name what you are doing and why"])
    t = R(t, '!!! quote ""\n    The preceding sections', '!!! takeaway ""\n    The preceding sections')
    return table_header(t)


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8, 9: p9, 10: p10, 11: p11}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    assert '!!! quote ""' not in t, n
    assert "|  |" not in t, n
    p.write_text(t)
print("ok")
