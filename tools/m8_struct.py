import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/08")
TOP = ["The Grief No One Prepared You For", "Disenfranchised Grief: When the World Does Not Recognize Your Loss",
       "A Taxonomy of Trans Grief", "How Grief Enters the Room", "The Dual Process Model: A Framework That Fits",
       "Meaning-Making: Constructing Something from the Loss", "The Grief That Coexists with Joy",
       "Collective Grief: When the Community Mourns", "Working with Grief: Clinical Principles",
       "Grief in the Current Political Moment", "The Danger of Pathologizing Grief", "Grief Across the Lifespan"]
def one(t, old, new):
    assert t.count(old) == 1, old[:60]; return t.replace(old, new)
for p in sorted(D.glob("lesson-*.md")):
    t = p.read_text()
    for h in TOP:
        if f"### {h}\n" in t: t = one(t, f"### {h}\n", f"## {h}\n")
    # first heading of each lesson must be ##
    if t.startswith("### "): t = "## " + t[4:]
    # vignettes: quote -> case, drop the italics
    out, inbox = [], False
    for ln in t.split("\n"):
        if ln == '!!! quote ""': out.append('!!! case ""'); inbox = True; continue
        if inbox and ln.startswith("    "):
            ln = re.sub(r"^    \*(.*)\*$", r"    \1", ln)
        elif inbox and ln.strip() and not ln.startswith("    "): inbox = False
        out.append(ln)
    t = "\n".join(out)
    p.write_text(t)
E = {
4: [("\n\nDepression that does not respond fully to standard interventions,", "\n\n**Depression that does not respond fully to standard interventions**,"),
    ("\n\nAnger that seems disproportionate to its triggers,", "\n\n**Anger that seems disproportionate to its triggers**,"),
    ("\n\nEmotional numbness or flatness that the client describes as “just how I am,”", "\n\n**Emotional numbness or flatness that the client describes as “just how I am,”**"),
    ("\n\nNostalgia that feels forbidden:", "\n\n**Nostalgia that feels forbidden:**"),
    ("\n\nAnniversary reactions:", "\n\n**Anniversary reactions:**")],
5: [("\n\nLoss orientation: ", "\n\n**Loss orientation:** "), ("\n\nRestoration orientation: ", "\n\n**Restoration orientation:** "),
    ("\n\nLoss orientation looks like: ", "\n\n**Loss orientation looks like:** "), ("\n\nRestoration orientation looks like: ", "\n\n**Restoration orientation looks like:** ")],
7: [("### Name It\n\n", "**Name it.** "), ("### Validate the Loss\n\n", "**Validate the loss.** "),
    ("### Do Not Rush to Silver Linings\n\n", "**Do not rush to silver linings.** "),
    ("### Follow the Client’s Oscillation\n\n", "### When Grief Doesn’t Follow a Script\n\n**Follow the client’s oscillation.** "),
    ("### Be Prepared for Grief That Is Not Linear\n\n", "**Be prepared for grief that is not linear.** "),
    ("### Hold the Paradox\n\n", "**Hold the paradox.** ")],
8: [("### Young Adults\n\n", "**Young adults.** "), ("### Midlife Clients\n\n", "**Midlife clients.** "), ("### Older Adults\n\n", "**Older adults.** ")],
}
for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    for a, b in eds: t = one(t, a, b)
    p.write_text(t)
print("ok")
