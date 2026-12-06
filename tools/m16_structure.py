"""Module 16 hand pass, part 1: headings, callouts, lead-ins, tables, cross-references, fact updates.
Restore the raw import first (/tmp/m16_raw or re-run tools/import_chapter.py), then run this, then m16_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/16")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def box(t, heading, kind, label, nparas):
    """A '### Heading' followed by n paragraphs -> an admonition holding those paragraphs."""
    i = t.index(heading + "\n\n"); start = i + len(heading) + 2
    parts = t[start:].split("\n\n")
    body = "\n\n".join("    " + p for p in parts[:nparas])
    rest = "\n\n".join(parts[nparas:])
    return t[:i] + f'!!! {kind} "{label}"\n' + body + ("\n\n" + rest if rest else "\n")


def leads(t, items):
    """Bold a lead-in that opens a paragraph or a bullet; each item includes its own end punctuation."""
    for lead in items:
        hits = t.count(f"\n\n{lead} ") + t.count(f"  - {lead} ")
        assert hits == 1, (lead[:60], hits)
        t = t.replace(f"\n\n{lead} ", f"\n\n**{lead}** ").replace(f"  - {lead} ", f"  - **{lead}** ")
    return t


def italic_leads(t, items):
    """A fully italic paragraph that opens with a lead-in -> bold lead-in, roman text."""
    for lead in items:
        pat = re.compile(r"\n\n\*" + re.escape(lead) + r" (.*?)\*\n", re.S)
        assert len(pat.findall(t)) == 1, lead[:60]
        t = pat.sub(lambda m: f"\n\n**{lead}** " + m.group(1) + "\n", t)
    return t


def table_header(t):
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def p1(t):
    t = "## The Diagnostic and Political Landscape\n\n" + t
    t = box(t, "### Clinical Note: Informed Consent for Diagnosis", "note", "Clinical Note: Informed Consent for Diagnosis", 1)
    t = R(t, "\n\n“I want to talk with you about diagnosis.", '\n\n!!! script "In session"\n    “I want to talk with you about diagnosis.')
    t = R(t, "their sex assigned at birth. It replaced", "their sex assigned at birth (American Psychiatric Association, 2022). It replaced")  # Cort: cite the uncited references
    return t


def p2(t):
    t = R(t, "### The Political Dimension: When a Diagnosis Becomes a Target", "## The Political Dimension: When a Diagnosis Becomes a Target")
    t = box(t, "### Caution: The Legal Landscape Is Not Static", "caution", "The Legal Landscape Is Not Static", 1)
    t = R(t, "Discuss with your client how they want diagnostic information handled.  What", "Discuss with your client how they want diagnostic information handled. What")
    t = leads(t, ["Stay current on the legal environment in your state and any state your client may be connected to.",
                  "Consult with a legal professional or your professional liability carrier when you are uncertain about documentation obligations or risks.",
                  "Discuss with your client how they want diagnostic information handled.",
                  "Understand that your client’s fear about having a diagnosis in their record isn’t anxiety to be challenged.",
                  "Document thoughtfully."])
    # Jordan vignette: italic paragraphs -> case box; the paragraph splitter had broken one italic span
    t = R(t, "Jordan asks whether they can use an anxiety diagnosis instead.\n\nLeonard explains",
          "Jordan asks whether they can use an anxiety diagnosis instead.*\n\n*Leonard explains")
    i = t.index("*Jordan, a thirty-four-year-old"); j = t.index("theirs to make.*") + len("theirs to make.*")
    block = "\n\n".join("    " + p for p in t[i:j].split("\n\n"))
    t = t[:i] + '!!! case ""\n' + block + t[j:]
    return t


def p3(t):
    t = box(t, "### Clinical Note: Strategic Documentation", "note", "Clinical Note: Strategic Documentation", 2)
    t = italic_leads(t, ["Subpoenas in custody disputes.", "Criminal investigations in restrictive states.",
                         "Insurance audits and data requests.", "Records transfers between providers.",
                         "Employment and professional licensing."])
    return table_header(t)


def p4(t):
    t = R(t, "### A Framework for Protective Documentation", "## A Framework for Protective Documentation")
    t = italic_leads(t, ["Name the presenting concern in universal clinical language.",
                         "Use “identity” where you would otherwise write “gender identity.”",
                         "Use “medication” or “medical care” where you would otherwise name the specific treatment.",
                         "Use “life change,” “personal development,” or “life transition” where you would otherwise reference transition specifically.",
                         "Document the client’s emotional experience, not its source.",
                         "Start now.", "Develop your own translation instincts.", "Discuss this approach with your client.",
                         "If you use a gender dysphoria diagnosis for billing, keep it to the billing system.",
                         "Consult with colleagues."])
    for s in ["Document interventions by their clinical name, not their population-specific application.",
              "Describe relational dynamics without specifying the trigger."]:
        t = R(t, f"\n\n*{s}* ", f"\n\n**{s}** ")
    para = ("Notice what the right column preserves: the presenting concern, the intervention, the client’s emotional experience, "
            "and the clinical reasoning. Notice what it removes: every word that would allow a reader with no clinical relationship "
            "to the client to identify them as transgender. A clinician inheriting this chart would understand the therapeutic work. "
            "An attorney looking for evidence of gender-affirming care would find nothing to work with.")
    t = R(t, para + "\n\n" + para, para)  # the doc repeats this paragraph
    t = R(t, '!!! takeaway "Clinical Takeaway"\n    : This Is Not Sanitizing Your NotesA concern',
          '!!! takeaway "This Is Not Sanitizing Your Notes"\n    A concern')
    return table_header(t)


def p5(t):
    t = R(t, "### Insurance and Billing", "## Insurance and Billing")
    return box(t, "### Caution: Professional Liability Insurance", "caution", "Professional Liability Insurance", 2)


def p6(t):
    t = R(t, "### Legal Navigation: The Emotional Weight of Bureaucratic Transition",
          "## Legal Navigation: The Emotional Weight of Bureaucratic Transition")
    t = leads(t, ["Anticipatory anxiety.", "The courtroom experience.", "The publication requirement.", "The aftermath of approval."])
    m = re.search(r'!!! script "Scripted Example"\n    \*\n\n    \*Client:\* (.*?)\*Less effective:\* (.*?)\*More effective:\* (.*?)(\*The first response.*?\*)\n', t, re.S)
    client, less, more, gloss = (g.strip() for g in m.groups())
    less = less.replace("\\\\\\!", "!")
    new = ('!!! script "Scripted Example"\n'
           f"    **Client:** {client}\n\n    **Less effective:** {less}\n\n    **More effective:** {more}\n\n    {gloss}\n")
    t = t.replace(m.group(0), new)
    return table_header(t)


def p7(t):
    t = R(t, "### The Patchwork Problem: When Documents Disagree", "## The Patchwork Problem: When Documents Disagree")
    t = R(t, "  - euphoria. Research", "  - Euphoria. Research")
    t = R(t, "where their documents don’t match each other.", "where their documents don’t match each other (James et al., 2016).")  # Cort: cite the uncited references
    t = leads(t, ["Euphoria.", "Grief.", "Rage.", "Flatness."])
    t = R(t, "within the grief framework from Module 7 and", "within the grief framework from Module 8 and")  # old Chapter 7 = Module 8
    t = R(t, '!!! quote ""\n    *Legal transition is where', '!!! takeaway ""\n    *Legal transition is where')
    return t


def p8(t):
    t = leads(t, ["Persistent exploration of “root causes” for a client’s gender identity.",
                  "Encouraging a client to “try living as their assigned gender” before transitioning.",
                  "Requiring excessive “proof” of gender identity before providing support.",
                  "Introducing doubt where the client has clarity.", "Religious or moral framing."])
    t = R(t, "Module 8 explored the complexity of working with clients at the intersection of faith",
          "Module 9 explored the complexity of working with clients at the intersection of faith")  # old Chapter 8 = Module 9
    t = box(t, "### Clinical Note: The Affirming Care Distinction", "note", "Clinical Note: The Affirming Care Distinction", 2)
    t = R(t, '!!! quote ""\n    *Ava,', '!!! case ""\n    *Ava,')
    # Chiles v. Salazar was decided March 31, 2026 (Cort's standing instruction: correct what's out of date)
    t = R(t, "Some existing protections are being challenged in court, and the U.S. Supreme Court is poised to hear a case that could reshape the landscape entirely.",
          "Some existing protections are being challenged in court. In March 2026, the U.S. Supreme Court ruled 8–1 in *Chiles v. Salazar* that Colorado’s ban, as applied to a counselor’s talk therapy, regulates speech based on viewpoint, a decision that casts doubt on similar laws in other states.")
    t = R(t, "(Amith et al., 2023)", "(Walter-McCabe et al., 2025)")
    t = R(t, "American Association for Marriage and Family Therapy [AAMFT], 2019", "American Association for Marriage and Family Therapy [AAMFT], n.d.")
    t = R(t, "isn’t met by reading a book.", "isn’t met by taking a course.")
    return t


def p9(t):
    t = R(t, "regret rates for gender-affirming medical interventions are low, typically in the range of 1–3% (Bustos et al., 2021), and many of those",
          "regret rates for gender-affirming surgery are low: a meta-analysis of 27 studies and 7,928 patients found a pooled regret prevalence of about 1% (Bustos et al., 2021). In the 2022 U.S. Transgender Survey, 98% of respondents receiving hormone therapy said it made them more satisfied with their lives (James et al., 2024). Many of those")
    t = leads(t, ["External pressures.", "Evolving understanding of identity.", "Dissatisfaction with outcomes.",
                  "Nonbinary identity refinement.",
                  "Don’t treat detransition as a failure of previous care or as evidence that the client was “wrong.”",
                  "Don’t use the client’s experience to confirm your own doubts about gender-affirming care.",
                  "Explore what is driving the reconsideration.", "Support the client through grief.",
                  "Help the client access appropriate medical care for detransition if needed, with the same informed consent framework you would apply to any medical decision."])
    i = t.index("What not to say: "); j = t.index("\n\nSeveral principles should guide this work:")
    paras = t[i:j].split("\n\n")
    paras = ["    " + re.sub(r"^(What not to say|Why it’s harmful|What to say instead|Why it works): ", r"**\1:** ", p) for p in paras]
    t = t[:i] + '!!! script "What to say"\n' + "\n\n".join(paras) + t[j:]
    return box(t, "### Caution: Detransition in the Public Narrative", "caution", "Detransition in the Public Narrative", 2)


def p10(t):
    t = R(t, "\n\n“Before we start, I want to check in", '\n\n!!! script "In session"\n    “Before we start, I want to check in')
    t = box(t, "### Ethical Code Reference", "code", "Ethical Code Reference", 3)
    t = leads(t, ["What, specifically, is restricted?", "Does the restriction apply to you?", "What can you still do?",
                  "What are the consequences of different choices?"])
    return box(t, "### Caution: Do Not Navigate This Alone", "caution", "Do Not Navigate This Alone", 2)


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8, 9: p9, 10: p10}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    assert '!!! quote ""' not in t and "|  |" not in t and "\\*" not in t, n
    assert "### Caution" not in t and "### Clinical Note" not in t, n
    p.write_text(t)
print("ok")
