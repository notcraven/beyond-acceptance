"""Module 15 hand pass, part 1: headings, callouts, bullets, tables, escapes, garbled doc text.
Run once after tools/import_chapter.py (restore the raw import first). Then run m15_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/15")


def R(t, a, b, n=1):
    assert t.count(a) == n, (a[:70], t.count(a)); return t.replace(a, b)


def cases(t):
    return re.sub(r'!!! quote ""\n    \*', '!!! case ""\n    *', t)


def leads(t, items, sep=". "):
    for lead in items:
        t = R(t, f"\n\n{lead}{sep}", f"\n\n**{lead}{sep.strip()}** ")
    return t


def unescape(t):
    return t.replace("\\*", "*").replace("\\\\\\!", "!")


def p1(t):
    t = unescape(t)
    m = re.search(r'!!! quote ""\n    The Four-Step Protocol(1\\\. .*?)\n', t)
    items = re.split(r"(?=\d\\\. )", m.group(1))
    body = []
    for it in filter(None, items):
        num, rest = it.split("\\. ", 1)
        head, tail = rest.split(". ", 1)
        body.append(f"    {num}. **{head}.** {tail.strip()}")
    t = t.replace(m.group(0), '!!! script "The four-step protocol"\n' + "\n".join(body) + "\n")
    t = R(t, "“---her son.", "“Her daughter—her son.")  # Cort’s doc edit, synced 2026-12-06
    t = R(t, "No chapter can prevent", "No module can prevent")
    t = R(t, "(Shelton & Delgado-Romero, 2013)", "(Giovanardi et al., 2026; Mizock & Lundquist, 2016)")  # Cort asked for a better-fitting source
    return t


def p2(t):
    # Muhammad is he/him throughout (Cort, 2026-12-06); the doc had she/her in this section
    for a, b in [("She used the word “daughter,” which means that at the moment she was constructing her empathic response, she was,",
                  "He used the word “daughter,” which means that at the moment he was constructing his empathic response, he was,"),
                 ("What was happening in her clinical thinking that she adopted the mother’s language? Was she empathizing",
                  "What was happening in his clinical thinking that he adopted the mother’s language? Was he empathizing"),
                 ("Was she unconsciously aligning", "Was he unconsciously aligning"),
                 ("If this is the this is the case,", "If this is the case,"),
                 ("### The Anatomy of Over-Apologizing", "## The Anatomy of Over-Apologizing")]:
        t = R(t, a, b)
    t = leads(t, ["The motor habit hasn’t been retrained", "An unconscious bias is at work",
                  "You haven’t fully integrated the client’s identity into your clinical conceptualization"])
    return t


def p3(t):
    t = cases(unescape(t))
    return leads(t, ["Making gender the presenting concern when it is not",
                     "Treating the client as a representative of all transgender people",
                     "Expressing surprise at normalcy", "Using the client as a learning resource"])


def p4(t):
    m = re.search(r'!!! quote ""\n    (Question One: .*?)\n', t)
    parts = re.split(r"(?=Question (?:Two|Three): )", m.group(1).replace("  ", " "))
    body = "\n\n".join("    " + re.sub(r"^(Question \w+): ([^?]*\?)", r"**\1: \2**", p.strip()) for p in parts)
    t = t.replace(m.group(0), '!!! script "The three-question test"\n' + body + "\n")
    t = cases(t)
    return leads(t, ["Anatomy-focused questions", "Before-and-after thinking", "Sexual curiosity", "Transition-as-spectacle"])


def p5(t):
    t = unescape(t)
    t = R(t, "Avoidance communicayou didn’t notice, or you don’t care. Neither builds trusttes one of two things: you didn’t notice, or you don’t care.",
          "Avoidance communicates one of two things: you didn’t notice, or you don’t care. Neither builds trust.")
    t = R(t, "(dickey & Singh, 2017; Benson, 2013)", "(Singh & dickey, 2017; Benson, 2013)")  # the cited chapter doesn't exist; see notes
    t = R(t, "is important—though it is—but because", "is important, though it is, but because")  # Cort’s doc edit, synced 2026-12-06
    t = R(t, '!!! quote ""\n    Example“I want', '!!! script "Example"\n    “I want')
    return leads(t, ["Withdrawal", "Deflection", "Testing", "Missed sessions", "Emotional flattening", "Direct feedback"])


def p6(t):
    t = R(t, "### When Repair Is Not Possible", "## When Repair Is Not Possible")
    t = R(t, "It isn’t comfortable, and it is notrtable, and it isn’t supposed to be.",
          "It isn’t comfortable, and it isn’t supposed to be.")
    t = cases(t)
    return leads(t, ["Don’t pretend to know", "Don’t ask the client to explain everything",
                     "Don’t say “I’m still learning” as a repeated refrain", "Ask with specificity",
                     "Acknowledge and follow up", "Focus on the emotion, not the content"])


def p7(t):
    t = R(t, "Thificient on its own, and it won’t remain current indefinitels book is a foundation. It isn’t sufficient on its own, andy. ",
          "This course is a foundation. It isn’t sufficient on its own, and it won’t remain current indefinitely. ")
    t = R(t, "(Houghton & Tasker, 2023)", "(Stryker et al., 2022)")  # Houghton & Tasker not found; Cort asked for a new source
    t = R(t, "the most important section of this entire chapter,", "the most important section of this entire module,")
    for q in ["Was there a moment I felt uncomfortable?",
              "Did I ask any questions that were motivated by my own curiosity rather than the client’s therapeutic goals?",
              "Did I make any assumptions about the client that I should examine?",
              "Did the client seem to pull back at any point?",
              "Am I using correct names and pronouns consistently, not just in session, but in my notes, in my internal thoughts, in conversation with colleagues?"]:
        t = R(t, f"\n\n{q} ", f"\n\n**{q}** ")
    return t


F = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7}
for n, f in F.items():
    p = D / f"lesson-{n}.md"; t = f(p.read_text())
    assert '!!! quote ""' not in t, n
    assert "\\*" not in t and "|  |" not in t, n
    p.write_text(t)
print("ok")
