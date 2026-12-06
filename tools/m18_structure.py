"""Module 18 hand pass, part 1: headings, callouts, lists, framing, citation fixes.
Restore the raw import first (/tmp/m18_raw or re-run tools/import_chapter.py), then run this, then m18_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/18")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def bullets(t, para, items, intro=""):
    """A paragraph that is a list written as sentences -> bullets."""
    return R(t, para, intro + "\n".join("- " + i for i in items))


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def script_box(t, label, title):
    """!!! quote "" whose text starts with a glued label -> !!! script "title"."""
    m = re.search(r'!!! quote ""\n    ' + re.escape(label) + r'(“[^\n]*?”)([^\n]*)\n', t)
    assert m, label
    body = f'!!! script "{title}"\n    {m.group(1)}\n'
    if m.group(2).strip():
        body += f"\n{m.group(2).strip()}\n"
    return t.replace(m.group(0), body)


def p1(t):
    t = "## Taking Care of Yourself While Doing This Work\n\n" + t
    # Smith et al. (2022) couldn't be found (the authors' only joint work is an HIV-prevention intervention)
    t = R(t, "(Purdie-Vaughns & Eibach, 2008; Smith et al., 2022)", "(Padilla, 1994; Rodríguez et al., 2015)")  # Cort asked for sources that fit
    t = R(t, "They outsource that discomfort to you (Shelton & Delgado-Romero, 2011).", "They outsource that discomfort to you (Kanter, 1977).")
    t = R(t, "(Hernández et al., 2007; Branson, 2019)", "(Tosone et al., 2012)")
    return t


def p2(t):
    t = R(t, "the purpose of this entire book:", "the purpose of this entire course:")
    t = R(t, "Both audiences exist among the readers of this course,", "Both audiences exist among the learners in this course,")
    return table_header(t)


def p3(t):
    t = R(t, "### When a Supervisee’s Beliefs Conflict with Affirming Care", "## When a Supervisee’s Beliefs Conflict with Affirming Care")
    t = R(t, "American Association for Marriage and Family Therapy [AAMFT], 2023;", "American Association for Marriage and Family Therapy [AAMFT], 2015;")
    t = script_box(t, "Supervisory Language", "Supervisory language")
    t = script_box(t, "Advocating for consultation structures: ", "Advocating for consultation structures")
    return t


def p4(t):
    t = R(t, "### Structuring Training for a Practice or Training Site", "## Structuring Training for a Practice or Training Site")
    t = R(t, "The Practice Audit Checklist (Appendix C) provides", "The Practice Audit Checklist ([Appendix C](../../practice-audit.html)) provides")
    t = R(t, "This principle appeared in the Introduction and it returns here", "This principle appeared in Before We Begin and it returns here")
    t = R(t, '!!! quote ""\n    The best version of this module’s advice', '!!! takeaway ""\n    The best version of this module’s advice')
    return table_header(t)


def p5(t):
    t = bullets(t, "Boundaries you have the right to set include declining to answer personal questions about your own identity or experience in professional settings, requiring that consultation requests be scheduled rather than dropped into hallway conversations, setting limits on how much unpaid educational labor you provide, and saying no to speaking engagements, committee appointments, or training requests that exceed your capacity.",
                ["Declining to answer personal questions about your own identity or experience in professional settings.",
                 "Requiring that consultation requests be scheduled rather than dropped into hallway conversations.",
                 "Setting limits on how much unpaid educational labor you provide.",
                 "Saying no to speaking engagements, committee appointments, or training requests that exceed your capacity."],
                intro="Boundaries you have the right to set include:\n\n")
    t = script_box(t, "Setting a boundary around educational labor: ", "Setting a boundary around educational labor")
    t = script_box(t, "Setting a boundary around personal questions: ", "Setting a boundary around personal questions")
    return t


def p6(t):
    # Price et al. (2023) couldn't be found (its DOI belongs to an ADHD article); Gonzalez et al. (2024) couldn't be found
    t = R(t, "(Price et al., 2023; Gonzalez et al., 2024)", "(Lee et al., 2024; Insalaco & Stamm, 2026)")
    t = R(t, "or the Association for LGBTQ+ Issues in Counseling (ALGBTICAL))",
          "or the Society for Sexual, Affectional, Intersex, and Gender Expansive Identities (SAIGE))")
    return table_header(t)


def p7(t):
    return R(t, "are not going to close with one book, one training,", "are not going to close with one course, one training,")


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    low = t.lower()
    assert "|  |" not in t and "!!! quote" not in t and " book" not in low and "chapter" not in low and "reader" not in low, n
    p.write_text(t)
print("ok")
