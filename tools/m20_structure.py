"""Module 20 hand pass, part 1: headings, callouts, dialogue, lead-ins, framing.
Reads the raw imports in /tmp/m20_raw, writes content/modules/20; then run m20_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/20")
RAW = Path("/tmp/m20_raw")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def dialogue(t):
    def fix(m):
        body = m.group(1).strip().replace("\\\\[", "[").replace("\\\\]", "]")
        parts = re.split(r"(?=\b(?:Clinician|Client):)", body)
        lines = [re.sub(r"^(Clinician|Client):\s*", r"**\1:** ", p.strip()) for p in parts if p.strip()]
        return '!!! script "In session"\n' + "\n\n".join("    " + l for l in lines) + "\n"
    return re.sub(r'!!! quote ""\n    ((?:Client|Clinician):[^\n]*)\n', fix, t)


def caution(t, title, first_word, newtitle):
    """Doc label 'Caution: Title' was split by the importer; rebuild as a titled caution box."""
    return R(t, f'!!! caution "Caution"\n    : {title}{first_word}', f'!!! caution "{newtitle}"\n    {first_word}')


def leads(t, labels):
    """Bold the labeled lead-in that starts a paragraph ('Naming. Choosing…')."""
    for lab in labels:
        t = R(t, "\n" + lab + " ", "\n**" + lab + "** ")
    return t


def p1(t):
    t = R(t, "Part Five of this course challenges that assumption across four chapters,", "Part Five of this course challenges that assumption across four modules,")
    t = caution(t, "Interpretation vs. Exploration", "It can be", "Interpretation vs. exploration")
    t = R(t, "moving toward that recognition themselves.Premature interpretation", "moving toward that recognition themselves.\n\n    Premature interpretation")
    return dialogue(t)


def p2(t):
    return t


def p3(t):
    return dialogue(t)


def p4(t):
    t = leads(t, ["Naming.", "Embodiment through exaggeration.", "Community.", "The post-performance crash.",
                  "Cross-gender cosplay as low-stakes exploration.", "The convention as liminal space.", "Body construction and craft."])
    t = caution(t, "Assumptions About Drag and Identity", "Do not assume", "Assumptions about drag and identity")
    return dialogue(t)


def p5(t):
    t = leads(t, ["Notice without interpreting.", "Ask open questions about the experience.", "Follow the affect.",
                  "Respect the distance the client has chosen."])
    return table_header(dialogue(t))


def p6(t):
    return t


def p7(t):
    t = leads(t, ["When it replaces all other forms of identity exploration.", "When it produces increasing distress rather than relief.",
                  "When it becomes compulsive."])
    t = R(t, "\nDuring intake and early sessions, ask", "\n**During intake and early sessions,** ask")
    t = R(t, "\nDuring ongoing treatment, track", "\n**During ongoing treatment,** track")
    t = R(t, "\nIn treatment planning, consider", "\n**In treatment planning,** consider")
    t = R(t, "\nIn documentation, note", "\n**In documentation,** note")
    t = caution(t, "The Pathologization Trap", "Be careful", "The pathologization trap")
    return t


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7}
for n, f in F.items():
    t = f((RAW / f"lesson-{n}.md").read_text())
    low = t.lower()
    assert "|  |" not in t and '!!! quote ""' not in t and " book" not in low and "chapter" not in low and "reader" not in low and "\\[" not in t, n
    (D / f"lesson-{n}.md").write_text(t)
print("ok")
