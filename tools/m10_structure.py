"""Module 10 hand pass, part 1: structure. Heading levels, callout titles and styles,
tables (cell spacing restored from the doc), bullet lead-ins, escapes. Run once on fresh imports."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/10")

def table(header, rows):
    out = "| " + " | ".join(header) + " |\n| " + " | ".join("---" for _ in header) + " |\n"
    return out + "".join("| " + " | ".join(r) + " |\n" for r in rows)

T1 = table(["Response pattern", "What it looks like", "Clinical considerations"], [
    ["Immediate acceptance", "The family adjusts names and pronouns quickly, expresses support, educates themselves, and actively advocates. Genuinely protective when present.", "Less common than hoped. Verify it is authentic rather than performative. Some families skip their own grief process in an effort to be supportive, which can surface later as resentment."],
    ["Conditional acceptance", "“We love you, but…” The family accepts some aspects but sets limits: wrong name around extended family, “tone it down” at holidays, support for social but not medical transition.", "Often the most painful pattern because the love is real but incomplete. The client must constantly calculate which parts of themselves are welcome. Therapeutic work: helping the client name the conditions and their cost."],
    ["Grief-driven resistance", "The family is mourning the person they thought they knew. Wrong names and pronouns come from disorientation, not malice. May say “I’m losing my son/daughter.”", "This pattern can shift with time and support. The family needs space to grieve without the client being responsible for managing that grief. Psychoeducation about what transition is and is not can be powerful here."],
    ["Active rejection", "Refusal to acknowledge the person’s identity. May cut contact, use religious or moral justifications, threaten financial consequences, or attempt to prevent or reverse transition.", "Safety assessment is critical. Financial dependence, housing, and access to care may all be controlled by the rejecting family. The clinical work may focus on safety planning, grief, and building alternative support systems."],
    ["Oscillation", "The family moves between patterns—accepting one week, resistant the next. Often triggered by external events: holidays, extended family encounters, public visibility.", "This instability is its own source of stress. The client never knows which version of their family they are going to encounter. Help the client develop strategies for navigating inconsistency and protect their own emotional baseline."],
])

def fix_table(t, header):
    """Replace an imported table (blank first row, header as data) with a clean one."""
    m = re.search(r"\|  \|  \|  \|\n\| :-: \| :-: \| :-: \|\n((?:\|.*\|\n)+)", t)
    rows = [[c.strip() for c in l.strip()[1:-1].split(" | ")] for l in m.group(1).strip().split("\n")]
    if header is None:
        return t.replace(m.group(0), T1)
    return t.replace(m.group(0), table(header, rows[1:]))

def bullets(t):
    """Normalize bullet indent and bold a short first-sentence label."""
    def fix(m):
        item = m.group(1)
        lm = re.match(r"(.{3,110}?[.?:])( |$)", item)
        if lm and len(lm.group(1).split()) <= 12:
            label = lm.group(1)
            if label.endswith(":"):
                return f"- **{label}**{item[len(label):]}"
            return f"- **{label}**{item[len(label):]}"
        return "- " + item
    return re.sub(r"(?m)^  - (.*)$", fix, t)

def titled(t, kind, label, title):
    """Glued callout title: `!!! kind "Label"\n    : TitleBody` -> titled callout."""
    old = f'!!! {kind} "{label}"\n    : {title}'
    assert t.count(old) == 1, (kind, title)
    return t.replace(old, f'!!! {kind} "{label}: {title}"\n    ')

def script(t, old_head, new_head, body_paras):
    i = t.index(old_head); j = t.index("\n\n", i + len(old_head)) if "\n\n" in t[i + len(old_head):] else len(t)
    block = '!!! script "' + new_head + '"\n' + "\n\n".join("    " + p for p in body_paras) + "\n"
    return t[:i] + block + t[j + 1:]

def R(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:70]); return t.replace(a, b)

L = {n: (D / f"lesson-{n}.md").read_text() for n in range(1, 10)}

# Lesson 1
t = L[1]
t = fix_table(t, None)
t = titled(t, "caution", "Caution", "Centering the Wrong Process")
L[1] = t

# Lesson 2: the four session steps sit under Structuring the Family Session
t = L[2]
for h in ["Open with the Frame", "Give Each Person Space Separately", "Identify the Actual Conflict", "Close with Clarity"]:
    t = R(t, f"### {h}\n", f"#### {h}\n")
t = R(t, '!!! quote ""\n    *“Thank you for coming.', '!!! script "In session"\n    *“Thank you for coming.')
t = R(t, "\\\\[client’s name\\\\]", "[client’s name]").replace("\\\\[Client’s name\\\\]", "[Client’s name]")
L[2] = t

# Lesson 3
t = L[3]
t = R(t, "### When the Family Member’s Grief Takes Up the Room", "## When the Family Member’s Grief Takes Up the Room")
t = R(t, '!!! quote ""\n    *Instead of: “This must be so hard for you, watching your child change.”* *Try: ',
      '!!! script "Instead of, try"\n    *Instead of:* “This must be so hard for you, watching your child change.”\n\n    *Try:* ')
t = R(t, "who that person actually is.”*\n", "who that person actually is.”\n")
t = titled(t, "note", "Clinical Note", "The Limits of Family Work")
L[3] = t

# Lesson 4: principles sit under Supporting Couples Through Transition
t = L[4]
for h in ["Separate the Therapeutic Tasks", "Do Not Predict the Outcome", "Watch for the Caretaking Trap"]:
    t = R(t, f"### {h}\n", f"#### {h}\n")
t = R(t, '!!! quote ""\n    *“I don’t know if this relationship', '!!! script "In session"\n    *“I don’t know if this relationship')
t = titled(t, "caution", "Caution", "The Partner’s Autonomy")
L[4] = t

# Lesson 5: age groups sit under Age-Appropriate Disclosure
t = L[5]
for h in ["Young Children (approximately ages 3–7)", "School-Age Children (approximately ages 8–12)", "Adolescents (approximately ages 13–18)"]:
    t = R(t, f"### {h}\n", f"#### {h}\n")
t = R(t, '!!! quote ""\n    *“You know how sometimes', '!!! script "What a parent might say"\n    *“You know how sometimes')
t = titled(t, "note", "Clinical Note", "When the Other Parent Is Hostile")
L[5] = t

# Lesson 7: events sit under Specific Event Considerations
t = L[7]
for h in ["Weddings", "Funerals and Memorial Services", "Holidays and Recurring Events"]:
    t = R(t, f"### {h}\n", f"#### {h}\n")
t = titled(t, "note", "Clinical Note", "Creating New Traditions")
L[7] = t

# Lesson 8
t = L[8]
t = fix_table(t, ["Response pattern", "What it looks like", "What the client may need"])
L[8] = t

# Lesson 9
t = L[9]
t = R(t, "### Professional Identity and Career Disruption", "## Professional Identity and Career Disruption")
t = R(t, "yourself\\\\\\!”", "yourself!”")
old = t[t.index('!!! script "Scripted Example"'):t.index('!!! quote ""\n    *Workplace transition')]
t = t.replace(old, "### What Rehearsal Sounds Like\n\n" + '!!! script "Rehearsing the conversation"\n'
    "    **Clinician:** “You mentioned you want to talk to your manager this week. Would it help to practice what you want to say?”\n\n"
    "    **Client:** “Yeah. I keep writing the email in my head and then deleting it.”\n\n"
    "    **Clinician:** “Okay. Tell me what you’d want your manager to know. Not the perfect version—just the core of it.”\n\n"
    "This approach externalizes the internal rehearsal loop, reduces the pressure of perfection, and gives the clinician clinical material: the client’s priorities, fears, and assumptions about how the conversation will go are all embedded in what they choose to say first.\n\n")
L[9] = t

for n, t in L.items():
    t = bullets(t)
    assert "\\" not in t, (n, t[t.index("\\") - 40:t.index("\\") + 20])
    assert not re.search(r'"\n    : ', t), n
    (D / f"lesson-{n}.md").write_text(t)
print("ok")
