"""Module 12 hand pass, part 1: headings, callouts, bullets, cross-references, course framing.
Run once after tools/import_chapter.py. Then run m12_edit.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/12")

def case_box(t):
    """Vignette quote boxes become case boxes; the case style italicizes, so drop the asterisks."""
    def fix(m):
        body = m.group(1).strip()
        if body.startswith("*") and body.endswith("*"):
            body = body[1:-1]
        return '!!! case ""\n    ' + body + "\n"
    return re.sub(r'!!! quote ""\n    (\*[^\n]*\*)\n', fix, t)

def bullets(t, leads):
    for k, lead in enumerate(leads):
        a = "\n\n" + lead + " "
        assert t.count(a) == 1, lead
        t = t.replace(a, ("\n\n" if k == 0 else "\n") + "- **" + lead + "** ")
    return t

def p1(t):
    t = t.replace("Part Five of the original guide rightly warned against", "Module 15 rightly warns against")
    t = "## Why This Conversation Matters\n\n" + t
    return bullets(t, ["The clinician’s discomfort.", "Fear of being voyeuristic.",
                       "The assumption that transgender sexuality is fundamentally different.",
                       "The client’s own silence."])

def p2(t):
    m = re.search(r"These include (when a client begins.*?) \(Coleman et al\., 2022\)\.", t)
    items = [s.strip() for s in m.group(1).split(";")]
    items[-1] = re.sub(r"^and ", "", items[-1])
    items = [i[0].upper() + i[1:] for i in items]
    items[-1] += " (Coleman et al., 2022)"
    t = t.replace(m.group(0), "These include:\n\n" + "\n".join(f"- {i}" for i in items))
    boxes = re.findall(r'!!! quote ""\n    \*(“[^\n]*”)\*\n', t)
    assert len(boxes) == 4
    first = t.index('!!! quote ""\n    *“Some people')
    last_line = '    *' + boxes[-1] + '*\n'
    end = t.index(last_line) + len(last_line)
    t = t[:first] + '!!! script "Ways to open the door"\n' + "\n".join("    " + b + "\n" for b in boxes) + t[end:]
    return t

def p3(t):
    t = t.replace("discussed in Module 12.", "discussed in Module 14.")
    return bullets(t, ["Name the pattern without pathologizing it.", "Separate desire from capacity.",
                       "Explore the client’s map of their own body.", "Respect the strategies that are working."])

def p6(t):
    for a, h in [("For some clients the attractions themselves shift.", "### When Attractions Shift"),
                 ("This can provoke a particular kind of crisis", "### When a Shift Collides with Identity"),
                 ("What clinicians should avoid is treating", "### Holding the Exploration")]:
        assert t.count("\n\n" + a) == 1, a
        t = t.replace("\n\n" + a, "\n\n" + h + "\n\n" + a)
    return t

def p7(t):
    return t.replace("test from Module 13:", "test from Module 15:")

def p8(t):
    t = t.replace("But a chapter on transgender sexuality that addresses only the hard parts is incomplete in the same way that a chapter on transition",
                  "But a module on transgender sexuality that addresses only the hard parts is incomplete in the same way that a module on transition")
    return bullets(t, ["Both partners’ experiences are real and valid.",
                       "The cisgender partner’s adjustment is a separate therapeutic task.",
                       "Communication is the therapeutic intervention.",
                       "Desire may shift for both partners.",
                       "The relationship may not survive—and that is not a failure."])

def p4(t):
    old = '|  |  |  |\n| :-: | :-: | :-: |\n| What You Say | What the Client Hears | What to Say Instead |\n'
    assert t.count(old) == 1
    return t.replace(old, '| What You Say | What the Client Hears | What to Say Instead |\n| --- | --- | --- |\n')

F = {1: p1, 2: p2, 3: p3, 4: p4, 6: p6, 7: p7, 8: p8}
for n in range(1, 9):
    p = D / f"lesson-{n}.md"; t = p.read_text()
    if n in F: t = F[n](t)
    t = case_box(t)
    assert '!!! quote ""' not in t, n
    p.write_text(t)
print("ok")
