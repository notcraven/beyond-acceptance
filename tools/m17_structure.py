"""Module 17 hand pass, part 1: headings, lead-ins, lists, callouts, framing, citation fixes.
Restore the raw import first (/tmp/m17_raw or re-run tools/import_chapter.py), then run this, then m17_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/17")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def leads(t, items):
    for lead in items:
        assert t.count(f"\n\n{lead} ") == 1, lead[:60]
        t = t.replace(f"\n\n{lead} ", f"\n\n**{lead}** ")
    return t


def bullets(t, para, items):
    """A paragraph that is a list written as sentences -> bullets (wording unchanged)."""
    assert " ".join(items) == para, para[:60]
    return R(t, para, "\n".join("- " + i for i in items))


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def no_moe(t):
    # Moe, Perera-Diltz, & Rodriguez (2014) couldn't be found (no such chapter in Parsons & Zhang, 2014).
    # Cort asked for sources that fit each claim (December 6, 2026).
    for a, b in [("without clinical evidence (Moe et al., 2014)", "without clinical evidence (Oliver et al., 2014)"),
                 ("carries authority that personal opinion does not (Moe et al., 2014)", "carries authority that personal opinion does not (Fitch et al., 2017)"),
                 ("changes the weight of the conversation (Moe et al., 2014)", "changes the weight of the conversation (Nelson & Yackee, 2012)")]:
        t = t.replace(a, b)
    return t


def p1(t):
    t = R(t, "### Why Advocacy Gets Its Own Chapter", "### Why Advocacy Gets Its Own Module")
    t = R(t, "Advocacy is a thread that runs through every chapter.", "Advocacy is a thread that runs through every module.")
    t = R(t, "So why give it a dedicated chapter?", "So why give it a dedicated module?")
    # Goodrich & Luke (2015), a group counseling book, didn't support the claim; Kozan & Blustein (2018) found
    # role-scope beliefs among several barriers (institutional barriers were the most critical), so "the single most common" -> "a common"
    t = R(t, "the single most common barrier to clinician advocacy is the belief that it is someone else’s job (Goodrich & Luke, 2015)",
          "a common barrier to clinician advocacy is the belief that it is someone else’s job (Kozan & Blustein, 2018)")
    t = R(t, "They are referenced in full in Module 2 and in Appendix E.", "They are referenced in full in Module 2.")  # no Appendix E on the site
    t = R(t, "The ACA Advocacy Competencies (Ratts et al., 2016)", "The ACA Advocacy Competencies (Toporek & Daniels, 2018)")
    t = R(t, "who take scope of competence seriously.\n\nYet these same clinicians", "who take scope of competence seriously. Yet these same clinicians")
    return t


def p2(t):
    t = R(t, "may not be affirming; you are doing", "may not be affirming, you are doing")
    return leads(t, ["Providing affirming care is advocacy.", "Writing letters of support is advocacy.",
                     "Helping clients navigate systems is advocacy.", "Making strategic diagnostic decisions is advocacy.",
                     "Empowering client self-advocacy is advocacy.", "Improving your own practice’s policies.",
                     "Educating colleagues.", "Building referral networks.", "Engaging with community organizations.",
                     "Influencing institutional policy."])


def p3(t):
    t = R(t, "### Macro-Level: Systems, Policy, and the Public Arena", "## Macro-Level: Systems, Policy, and the Public Arena")
    t = no_moe(t)
    t = leads(t, ["Providing public comment on proposed legislation and regulations.", "Testifying as a clinical expert.",
                  "Engaging with professional organizations.", "Correcting misinformation in professional and public settings.",
                  "Contributing to research and scholarship."])
    return table_header(t)


def p4(t):
    t = no_moe(t)
    t = R(t, "(Price et al., 2023; Perez-Brumer et al., 2015)", "(Lee et al., 2024; Perez-Brumer et al., 2015)")
    t = R(t, "The 2022 U.S. Transgender Survey found that 94% of respondents reported that recent debates about anti-transgender legislation had negatively affected their mental health (National Center for Transgender Equality, 2024).",
          "The 2022 U.S. Transgender Survey found that 47% of respondents had considered moving to another state because their state considered or passed anti-transgender legislation, and 5% had already moved (James et al., 2024).")
    t = bullets(t, "Does your state have laws restricting or banning gender-affirming care? If so, for which populations, and what are the enforcement mechanisms? Does your state have nondiscrimination protections that include gender identity? What are the requirements for legal name and gender marker changes? Have mandatory reporting requirements been expanded or reinterpreted to apply to gender-affirming care for minors? What protections, if any, exist for clinicians providing affirming care?",
                ["Does your state have laws restricting or banning gender-affirming care? If so, for which populations, and what are the enforcement mechanisms?",
                 "Does your state have nondiscrimination protections that include gender identity?",
                 "What are the requirements for legal name and gender marker changes?",
                 "Have mandatory reporting requirements been expanded or reinterpreted to apply to gender-affirming care for minors?",
                 "What protections, if any, exist for clinicians providing affirming care?"])
    m = re.search(r'(!!! important "Example: Structure for a Public Comment or Legislative Letter"\n)    (\*Paragraph 1:\*.*?)\n', t)
    parts = re.split(r"\*(Paragraph \d):\* ", m.group(2))[1:]
    body = "\n\n".join(f"    **{parts[i]}:** {parts[i + 1].strip()}" for i in range(0, len(parts), 2))
    t = t.replace(m.group(0), m.group(1) + body + "\n")
    return leads(t, ["Submit public comments on proposed regulations.", "Write to your legislators.", "Respond to calls for testimony.",
                     "Document the medical necessity of gender-affirming care.", "Document the harm caused by barriers to care.",
                     "Be strategic about what you document."])


def p5(t):
    return leads(t, ["In the therapy room, advocacy serves the client.", "On your practice’s platforms, advocacy should be professional.",
                     "In public-facing settings, be clear about your role.", "When advocacy involves risk, assess it honestly."])


def p6(t):
    t = R(t, "This section could be the shortest in the chapter,", "This section could be the shortest in the module,")
    return bullets(t, "Subscribe to legislative alerts from your state professional organization and actually read them. Submit one public comment per year on a proposed regulation that affects your clients. Join one committee or working group within your professional organization. Offer one pro bono consultation per quarter to a community organization. Have one conversation per month with a colleague about affirming clinical practice. Write one letter per year to a legislator about a bill that affects your clients.",
                   ["Subscribe to legislative alerts from your state professional organization and actually read them.",
                    "Submit one public comment per year on a proposed regulation that affects your clients.",
                    "Join one committee or working group within your professional organization.",
                    "Offer one pro bono consultation per quarter to a community organization.",
                    "Have one conversation per month with a colleague about affirming clinical practice.",
                    "Write one letter per year to a legislator about a bill that affects your clients."])


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    assert "|  |" not in t and "Moe et al" not in t and "chapter" not in t.lower().replace("chapters", ""), n
    p.write_text(t)
print("ok")
