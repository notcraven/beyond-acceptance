"""Turn the raw imports of Appendix B (intake form template) and Appendix D (modality
quick-reference) into site pages: content/pages/appendix-b.md and appendix-d.md.

Raw imports live in source/appx/ (gitignored), made with:
  python3 tools/import_chapter.py source/doc-export-new.md 10436 10855 source/appx/b.md
  python3 tools/import_chapter.py source/doc-export-new.md 11115 11177 source/appx/d.md
Every change to Cort's text is logged in tools/EDITORIAL-NOTES.md.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "source/appx"
OUT = ROOT / "content/pages"

BLANK = '<span class="blank"><span class="vh">(blank to fill in)</span></span>'


def R(t, old, new, count=1):
    if t.count(old) < 1:
        raise SystemExit(f"not found: {old[:70]!r}")
    return t.replace(old, new, count)


def table_header(t):
    """The importer leaves an empty header row; promote the first data row."""
    def rep(m):
        cols = m.group(1).count("|") - 1
        return m.group(2) + "\n|" + " --- |" * cols + "\n"
    return re.sub(r"(\|(?:  \|)+)\n\|(?: :-: \|)+\n(\|[^\n]+\|)\n", rep, t)


def lead(t, sentence):
    """Bold a paragraph's opening sentence."""
    return R(t, "\n" + sentence + " ", "\n**" + sentence + "** ")


# ---------------------------------------------------------------- Appendix B
def appendix_b():
    t = (RAW / "b.md").read_text(encoding="utf-8")
    t = R(t, "## Appendix B\n\n### Intake Form Template\n\n", "")
    t = table_header(t)

    # Heading levels: sections are h2; their subparts h3; EHR platforms h4.
    for h in ("How to Use This Template", "EHR Implementation Guide", "The Front Desk Conversation",
              "Quick-Reference: Complete Field Summary", "A Note on Form Language"):
        t = R(t, f"### {h}\n", f"## {h}\n")
    t = re.sub(r"(?m)^### (Section \d: .+)$", r"## \1", t)
    for p in ("SimplePractice", "TherapyNotes", "Jane App", "Epic and Other Large Systems"):
        t = R(t, f"### {p}\n", f"#### {p}\n")

    # Field labels become boxed field mock-ups; checkbox options become lists.
    lines = t.split("\n")
    out = []
    for i, line in enumerate(lines):
        s = line.rstrip()
        if s.startswith("☐"):
            item = s.lstrip("☐").strip()
            item = item.replace("_______________", BLANK)
            out.append(f"- {item}")
            continue
        if s.endswith(":") and not s.startswith(("#", "!", "|", " ", "*")) and len(s) < 140 \
                and not s.startswith("Three principles"):
            label = s[:-1]
            out.append(f"{label}\n{{: .intake-field }}")
            continue
        out.append(line)
    t = "\n".join(out)
    # Blank lines between list items make loose lists; tighten them.
    t = re.sub(r"(?m)^(- .+)\n\n(?=- )", r"\1\n", t)
    t = re.sub(r"(?m)^(- .+)\n\n(?=- )", r"\1\n", t)
    t = R(t, "Are you open about your gender identity in the following areas?\n\n",
          "Are you open about your gender identity in the following areas?\n{: .intake-field }\n\n")

    # Callouts with the title run into the body.
    t = R(t, '!!! quote ""\n    Sample Script for Front Desk Briefing“',
          '!!! script "Sample Script for Front Desk Briefing"\n    “')

    # Lead sentences.
    for s in ("Separate the clinical record from the billing record.", "Custom fields are your friend.",
              "Document your workarounds.", "Ask for what you need, and explain why you need it.",
              "Use the language of invitation, not extraction."):
        t = lead(t, s)

    # Cross-reference: online spaces are Module 21 in the course.
    t = R(t, "significant source of both support and stress (see Module 19).",
          "significant source of both support and stress (see Module 21).")

    # EHR platform notes, corrected against vendor documentation (December 2026).
    t = R(t, "The platform’s demographic section includes a “Preferred Name” field that can be set to display on appointments and communications instead of the legal name. Pronouns require a custom field. The platform does support a separate “Billing Name” field, allowing you to maintain the legal name for insurance purposes without it overriding the client-facing name.",
          "The client profile’s “What name do they go by?” field holds the name the client uses, and SimplePractice puts that name in place of the legal first name in reminders and emails; superbills and insurance claims keep the legal name. The profile also includes a free-text Gender Identity field, which you can add to the Client Portal demographics form so clients describe their gender identity and pronouns in their own words.")
    t = R(t, "*Limitation:* SimplePractice’s built-in gender field offers a limited set of options. Create a custom intake question for gender identity with an open text field, and use the built-in field only for insurance-required reporting. Communicate this workaround to your client so they understand why they may see a binary option in one place and their actual identity in another.",
          "*Limitation:* The Gender Identity field holds gender identity and pronouns in a single entry of up to 140 characters, and the separate Sex field is the one insurance billing uses. If you want pronouns in a field of their own, add a custom question to your intake questionnaire. Tell your client where each answer will appear so a sex marker on a billing document doesn’t arrive as a surprise.")
    t = R(t, "The system’s “Nickname” field can be used for the client’s chosen name, though it does not always propagate to every system-generated communication; verify which templates use the nickname versus the legal name. The platform’s demographic fields include an expanded gender option set, though it may not cover all identities. Custom fields can supplement.",
          "The Patient Info tab has a Preferred Name field; when it’s filled in, TherapyNotes shows that name first throughout the system, with the legal first name in parentheses, and uses it in appointment reminders and the client portal. Claims keep the legal name. The tab also has a Pronouns field, displayed beside the client’s name on the chart, and separate fields for Birth Sex, Gender Identity, and Sexual Orientation. Custom intake questions can supplement them.")
    t = R(t, "*Limitation:* Appointment reminders and some auto-generated documents may default to the legal name. Check each automated communication your system sends and adjust templates where possible.",
          "*Limitation:* Some auto-generated documents may still use the legal name. Check each automated communication your system sends and adjust templates where possible.")
    t = R(t, "Pronouns can be captured through custom fields and displayed in the client’s chart header. Gender identity fields support custom options.",
          "Pronouns have their own field, which clients can fill in when they create their online profile; Jane shows them beside the client’s name on the profile, at the top of the chart, and in the appointment panel. Financial documents such as receipts, invoices, and insurance forms keep the legal name.")
    t = R(t, "However, most enterprise systems now support Sexual Orientation and Gender Identity (SOGI) fields as part of Meaningful Use requirements.",
          "Most enterprise systems added Sexual Orientation and Gender Identity (SOGI) fields when federal EHR certification required them. The HTI-5 final rule, published in 2026, removed sexual orientation, gender identity, name to use, and pronouns from the data elements certified systems must support, so these fields are now optional for vendors and institutions.")
    t = R(t, "Advocate within your institution for SOGI fields to be activated if they are not already,",
          "Advocate within your institution for SOGI fields to stay active, or to be activated if they are not already,")
    t = R(t, "The following notes reflect the capabilities of major EHR systems as of the time of writing.",
          "The following notes reflect the capabilities of major EHR systems as of December 2026.")
    return t.strip() + "\n"


# ---------------------------------------------------------------- Appendix D
MODALITY_ROW = re.compile(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$")


def split_items(cell):
    """Cell items were run together when the table was exported ("...environment.Use the...")."""
    parts = re.split(r"(?<=[a-z.”)!?])(?=[A-Z“])", cell.strip())
    return [p.strip() for p in parts if p.strip()]


def bold_label(item):
    m = re.match(r"^([A-Z][^:.]{2,45}): (.+)$", item)
    if m and len(m.group(1).split()) <= 6:
        return f"**{m.group(1)}:** {m.group(2)}"
    return item


def appendix_d():
    t = (RAW / "d.md").read_text(encoding="utf-8")
    t = R(t, "## Appendix D\n\n### Modality Quick-Reference Table\n\n", "")
    t = R(t, "It is designed as a standalone reference that can be photocopied and kept accessible during clinical work.",
          "It is designed as a standalone reference that can be printed and kept accessible during clinical work.")
    t = R(t, "integrative treatment planning guidance, see Module 12.", "integrative treatment planning guidance, see Module 14.")
    t = R(t, "The table is not a substitute for the clinical depth in the chapter.",
          "The table is not a substitute for the clinical depth in Module 14.")

    # The four-column table becomes one section per modality, so each column's
    # items can be real lists (readable on a phone and with a screen reader).
    rows = re.search(r"\|  \|  \|  \|  \|\n\| :-: \| :-: \| :-: \| :-: \|\n\| Modality [^\n]+\n((?:\|[^\n]+\n)+)", t)
    sections = ["## The Modalities\n"]
    for line in rows.group(1).strip().split("\n"):
        name, adapt, watch, strength = MODALITY_ROW.match(line).groups()
        sections.append(f"### {name.strip()}\n")
        sections.append("#### Key Adaptation for Trans Clients\n")
        sections += [f"- {bold_label(x)}" for x in split_items(adapt)]
        sections.append("\n#### Watch For\n")
        sections += [f"- {x}" for x in split_items(watch)]
        sections.append("\n#### Strength\n")
        sections.append(strength.strip() + "\n")
    t = t[:rows.start()] + "\n".join(sections) + "\n" + t[rows.end():]

    t = R(t, "### Notes on Integration", "## Notes on Integration")
    t = R(t, "### Mid-Session Quick Check", "## Mid-Session Quick Check")
    t = lead(t, "First, check every intervention against the minority stress framework.")
    t = lead(t, "Second, the client’s expertise and your expertise are both necessary.")
    t = lead(t, "Third, joy is clinically significant.")
    # Quick-check questions: bold the question itself.
    t = re.sub(r"(?m)^(\d\. )([^?\n]+\?)( )", r"\1**\2**\3", t)
    t = re.sub(r"(?m)^(\d\. .+)\n\n(?=\d\. )", r"\1\n", t)
    return t.strip() + "\n"


if __name__ == "__main__":
    (OUT / "appendix-b.md").write_text(appendix_b(), encoding="utf-8")
    (OUT / "appendix-d.md").write_text(appendix_d(), encoding="utf-8")
    print("wrote appendix-b.md and appendix-d.md")
