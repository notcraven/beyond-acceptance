"""Module 17 hand pass, part 2: key points and one bold sentence per screen. Run after m17_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/17")


def kp(*items): return '!!! keypoints "Key points"\n' + "".join(f"    - {i}\n" for i in items) + "\n"
def head(h, *items): return (h + "\n\n", h + "\n\n" + kp(*items))


def sentence_end(t, i):
    j = i
    while True:
        j = min(k for k in (t.find(".", j + 1), t.find("?", j + 1), t.find("!", j + 1)) if k != -1)
        nxt = t[j + 1:j + 2]
        if nxt in ("", " ", "\n", "”", "*") and not re.search(r"(?:\bal|\bU\.S|\be\.g|\bi\.e|\bvs|\b[A-Z])$", t[i:j]):
            return j + 1 + (1 if nxt == "”" else 0)


def B(prefix): return ("BOLD", prefix)


E = {
1: [head("## The Gap Between Caring and Acting",
         "Many clinicians who provide excellent affirming care never advocate beyond the therapy room.",
         "Clinical training rarely teaches that advocacy is part of the job.",
         "Advocacy is a professional responsibility with many forms."),
    B("The question is not *whether* you will advocate."),
    head("### Why Advocacy Gets Its Own Module",
         "Advocacy runs through the whole course.",
         "The most common barrier is believing it’s someone else’s job.",
         "This module is the conversation that says it’s part of yours."),
    B("This module is that conversation."),
    head("## The Ethical Mandate, Revisited",
         "Every major code requires advocacy, in different language.",
         "The ACA Advocacy Competencies map advocacy across levels and roles.",
         "No code limits your obligation to the therapy room."),
    B("The language differs.")],
2: [head("## The Advocacy Spectrum: Micro, Meso, and Macro",
         "Advocacy ranges from the therapy room to the legislature.",
         "Affirming care, letters, system navigation, and diagnostic decisions are micro-level advocacy.",
         "If you provide affirming care, you’re already an advocate."),
    B("It can mean those things."),
    head("### Meso-Level: The Organization and the Community",
         "Meso-level advocacy changes practices, institutions, and communities.",
         "Educating colleagues is one of the highest-leverage options.",
         "The work shouldn’t fall on the only trans clinician in the room."),
    B("This is one of the highest-leverage forms of advocacy available to a practicing clinician")],
3: [head("## Macro-Level: Systems, Policy, and the Public Arena",
         "Your credential gives your voice weight in policy conversations.",
         "Public comment, testimony, professional organizations, correcting misinformation, and research all count.",
         "Without clinicians, policy debates go on without clinical evidence."),
    B("When clinicians are absent from these conversations, the conversations happen anyway"),
    head("### Finding Your Level",
         "Most clinicians work at one or two levels.",
         "Micro-level advocacy happens in every session.",
         "Choose the form that fits your capacity, and do it consistently."),
    B("The point is not to do everything.")],
4: [head("## Advocacy in the Current Landscape",
         "The legislative climate is clinical context.",
         "Restrictive laws are linked to more distress and suicidality.",
         "Many respondents to the 2022 USTS had considered leaving their state."),
    B("These are not abstract policy debates for your clients."),
    head("### Know Your State",
         "Know your state’s laws on care, nondiscrimination, documents, reporting, and clinician protections.",
         "Track legislation regularly through MAP, NCTE, or the ACLU.",
         "This is a clinical competency as well as an advocacy task."),
    B("This is the baseline."),
    head("### Using Your Professional Voice",
         "Letters and comments from licensed clinicians carry particular weight.",
         "Identify your credentials, cite the evidence, and describe what you see without identifying clients.",
         "A simple four-paragraph structure works."),
    B("A letter from a licensed mental health professional is not a form letter."),
    head("### Documentation as Advocacy",
         "Document medical necessity grounded in standards of care.",
         "Document the harm that barriers cause.",
         "Be precise about what you record where care is restricted."),
    B("Write as though your records will be read by someone looking for clinical justification, because they may be."),
    head("### Building Coalitions",
         "Collective advocacy carries more weight than individual advocacy.",
         "Build relationships with clinicians, legal organizations, and trans-led community groups.",
         "Support and amplify the affected community."),
    B("Individual advocacy has impact.")],
5: [head("## Scope and Boundaries: Professional Advocacy and Personal Activism",
         "Professional advocacy rests on clinical expertise; personal activism rests on personal values.",
         "Both are legitimate.",
         "Your ethics code requires the first; the second is your choice."),
    B("The ethical mandate applies to professional advocacy"),
    head("### Boundary Considerations",
         "In session, advocacy serves the client’s goals.",
         "Keep practice platforms professional, and name your role in public settings.",
         "Assess risk honestly; those with more protection carry more responsibility."),
    B("The first is advocacy.")],
6: [head("## The Neutrality Question",
         "Professionalism requires evidence-based practice; it doesn’t require political neutrality.",
         "Calling evidence “political” is a strategy.",
         "Limiting your advocacy is legitimate; calling that choice neutrality isn’t."),
    B("Each step of this argument is wrong."),
    head("## Sustainable Advocacy: Playing the Long Game",
         "Sustained impact comes from pacing and boundaries.",
         "Start with what’s already in reach: forms, codes, legislative alerts."),
    B("They are also the foundation everything else is built on."),
    head("### Build One New Habit at a Time",
         "Choose one meso- or macro-level habit.",
         "Do it consistently."),
    B("Not five actions."),
    head("### Protect Your Energy",
         "Clinicians drawn to advocacy are at high risk of burnout.",
         "Set boundaries, rotate the load, and take breaks.",
         "Advocacy you can sustain for decades matters most."),
    B("advocacy you can sustain for decades is more valuable than advocacy that consumes you in a year."),
    head("### Measure Impact Realistically",
         "Most advocacy shows no immediate results.",
         "Change builds up across many actions.",
         "Measure consistency instead of outcomes."),
    B("Systemic change is cumulative.")],
}

for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    assert "!!! keypoints" not in t, f"lesson {n} already has key points"
    for e in eds:
        if e[0] == "BOLD":
            pre = e[1]
            assert t.count(pre) == 1, (n, t.count(pre), pre[:70])
            i = t.index(pre); j = sentence_end(t, i)
            t = t[:i] + "**" + t[i:j] + "**" + t[j:]
        else:
            a, b = e
            assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
    p.write_text(t)
print("ok")
