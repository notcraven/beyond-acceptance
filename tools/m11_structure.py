"""Module 11 hand pass, part 1: headings, callouts, dialogue boxes, bullets, escapes.
Run once after tools/import_chapter.py. Then run m11_edit.py."""
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/11")

E = {
1: [("Transgender identity does not emerge at a single age",
     "## No Window That Closes\n\nTransgender identity does not emerge at a single age")],
2: [("### Medical Considerations in Adolescence", "## Medical Considerations in Adolescence"),
    ("not just the parents’s fears", "not just the parents’ fears")],
3: [("""!!! quote ""
    Clinician: You mentioned you’ve been spending a lot of time in online trans communities. What has that been like for you?*Not:* “Are you sure the internet isn’t influencing you?”*Not:* “Don’t you think you should spend more time with people in person?”The first opens a conversation. The second two close it—and communicate that you think the client’s identity is externally manufactured rather than internally known.""",
     """!!! script "In session"
    **Clinician:** You mentioned you’ve been spending a lot of time in online trans communities. What has that been like for you?

    *Not:* “Are you sure the internet isn’t influencing you?”

    *Not:* “Don’t you think you should spend more time with people in person?”

The first opens a conversation. The second two close it—and communicate that you think the client’s identity is externally manufactured rather than internally known.""")],
4: [('!!! important "Watch For This"', '!!! caution "Watch For This"')],
5: [("### Careers and Professional Identity", "## Careers and Professional Identity")],
6: [("The client who opens this module (the sixty-two-year-old",
     "The client in this module’s opening case (the sixty-two-year-old")],
7: [("### Long-Term Care and End-of-Life Concerns", "## Long-Term Care and End-of-Life Concerns")],
8: [("""!!! quote ""
    Client: “I’m fifty-seven. Even if I start hormones, I’m never going to look like a woman. What’s the point?”Clinician: “That’s a question worth exploring. What does 'looking like a woman' mean to you? And what would it mean to you to feel more like yourself in your body, regardless of what other people see?”*Not:* “Plenty of people transition at your age and look great\\\\\\!”The first response explores the client’s internal framework. The second offers false reassurance that centers appearance over experience.""",
     """!!! script "In session"
    **Client:** “I’m fifty-seven. Even if I start hormones, I’m never going to look like a woman. What’s the point?”

    **Clinician:** “That’s a question worth exploring. What does ‘looking like a woman’ mean to you? And what would it mean to you to feel more like yourself in your body, regardless of what other people see?”

    *Not:* “Plenty of people transition at your age and look great!”

The first response explores the client’s internal framework. The second offers false reassurance that centers appearance over experience."""),
    ("“It’s never too late\\!”", "“It’s never too late!”"),
    ("\n\nExternalize the belief. ", "\n\n- **Externalize the belief.** "),
    ("\n\nExplore the cost of the belief. ", "\n- **Explore the cost of the belief.** "),
    ("\n\nIntroduce counter-narratives carefully. ", "\n- **Introduce counter-narratives carefully.** "),
    ("\n\nSit with the ambivalence. ", "\n- **Sit with the ambivalence.** ")],
}

for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    for a, b in eds:
        assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
    p.write_text(t)
print("ok")
