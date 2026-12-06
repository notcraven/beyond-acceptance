"""Module 18 hand pass, part 2: key points and one bold sentence per screen. Run after m18_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/18")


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
1: [head("## Taking Care of Yourself While Doing This Work",
         "The exhaustion in this work is structural.",
         "Individual coping can’t fix organizational sources of depletion.",
         "This module names the costs and the systems that address them."),
    B("They are structural."),
    head("## The Cost of Being the Only One",
         "One clinician often becomes the practice’s expert, educator, and emotional resource.",
         "Tokenization stops colleagues’ learning at the point of asking you.",
         "For trans clinicians, consultation can blur into personal interrogation."),
    B("Tokenization in this context means"),
    head("### Emotional Labor",
         "Managing your own reactions while educating others is labor.",
         "It’s invisible, uncompensated, and draws on the same resources as clinical work.",
         "Chronic overload shows up as compassion fatigue, numbing, and resentment."),
    B("This labor is invisible in most organizational structures."),
    head("### Boundary Erosion",
         "Each request is reasonable; the accumulation is the problem.",
         "Hallway questions turn into unpaid supervision and training.",
         "Doing this work professionally isn’t consent to disclose personally."),
    B("The problem is the accumulation of requests"),
    head("### Vicarious Stress and Trauma",
         "Your clients are processing active, politically driven threats.",
         "For clinicians who share their clients’ identity, the stress is direct.",
         "Standard advice about emotional distance may not apply."),
    B("You cannot help them make meaning of something that is still happening.")],
2: [head("## Self-Care That Is Actually Structural",
         "Personal practices matter, and they’re not enough.",
         "Burnout is mainly a problem of the work environment.",
         "Structural self-care changes the conditions that cause it."),
    B("What you need is structural change."),
    head("### Distributing the Labor",
         "Gender-affirming competence shouldn’t be held by one person.",
         "Push for practice-wide training and treat this care as a core competency.",
         "Depending on one clinician makes the practice fragile."),
    B("The single most protective structural change you can advocate for"),
    head("## Building Competence Beyond Yourself: Supervision and Training",
         "The best self-care for the only one is to stop being the only one.",
         "Building team competence is an organizational responsibility.",
         "This section is for supervisors and for clinicians advocating for change."),
    B("But the most effective form of self-care"),
    head("### The Supervision Gap",
         "Many supervisors had no training in gender identity.",
         "Supervisees then avoid bringing these cases, or get inadequate guidance.",
         "Supervisors need foundational knowledge, honesty about limits, and consultation."),
    B("A supervisor doesn’t need to be an expert"),
    head("### Evaluating Supervisee Readiness",
         "Readiness is dimensional: ready for what, with what support.",
         "The four stages run from awareness to specialized expertise.",
         "Working competence is the standard for most clinicians."),
    B("The question is not binary")],
3: [head("## When a Supervisee’s Beliefs Conflict with Affirming Care",
         "Every major code makes affirming care the standard of practice.",
         "The supervisory task is to clarify professional requirements, leaving beliefs alone.",
         "If a supervisee can’t provide affirming care, don’t assign them trans clients."),
    B("The clinical answer is clear, even when the interpersonal navigation is not."),
    head("### Building a Consultation Culture",
         "Make consultation about trans clients part of normal clinical business.",
         "A designated resource should be consenting, compensated, and not the only one.",
         "It has to be safe to say “I’m not sure how to handle this.”"),
    B("The supervisor sets this tone.")],
4: [head("## Structuring Training for a Practice or Training Site",
         "Competence develops over time, so training needs a structure.",
         "The arc moves from foundation to clinical knowledge, supervised practice, and ongoing development.",
         "The timeline is flexible; the sequence holds."),
    B("A one-time diversity training will not produce competent clinicians."),
    head("### Supervising Transgender Clinicians",
         "Lived experience doesn’t equal clinical competence.",
         "Don’t make a trans supervisee the practice’s in-house educator.",
         "Ask them what they need from supervision."),
    B("Do not assume that lived experience equals clinical competence."),
    head("### Bring Questions to Consultation, Not to a Colleague’s Personal Experience",
         "Consultation respects expertise and compensates time; hallway questions don’t.",
         "Supervisors set the norm by modeling consultation.",
         "In contractor practices, the levers differ and the obligation doesn’t."),
    B("Supervisors set the norm here.")],
5: [head("## Consultation Structures",
         "Formal consultation protects everyone involved.",
         "Attend to caseload composition as well as caseload size.",
         "Saying “I can’t take another referral right now” is part of the work."),
    B("When it is formalized, it becomes a professional exchange"),
    head("## Boundary-Setting as Professional Practice",
         "Setting boundaries is a clinical skill.",
         "You can decline personal questions, require scheduled consultation, and say no.",
         "Saying yes until you have nothing left has predictable costs."),
    B("Setting boundaries is not a failure of commitment.")],
6: [head("## Bearing Witness to Political Harm",
         "Holding space for clients under active political attack has its own fatigue.",
         "It peaks during legislative sessions and election cycles.",
         "It can show up as helplessness, irritability, or cynicism."),
    B("There is a particular kind of fatigue"),
    head("### The News Cycle as a Clinical Stressor",
         "The news is clinical material for your clients.",
         "You absorb it twice: as a person and as a clinician.",
         "Curate when and how you engage with it."),
    B("It means recognizing that staying informed and staying immersed are not the same thing."),
    head("### When the Political Becomes Personal",
         "For trans clinicians, political threats are personal threats.",
         "You don’t need to be unaffected; you need to be aware.",
         "Your own therapy and support network are professional necessities."),
    B("You don’t need to be unaffected by the political landscape"),
    head("## Supervision and Consultation: Using Them for What They’re For",
         "Supervision is for case management and for processing the work.",
         "Supplement supervision if your supervisor lacks this knowledge.",
         "Naming how the work affects you is professional self-awareness."),
    B("It is a sign of professional self-awareness that directly serves your clients."),
    head("### Choosing Consultation Wisely",
         "Some consultation restores energy and some drains it.",
         "Specialized peer groups offer clinical support and shared understanding.",
         "Supervision covers five needs, from case management to identity dynamics."),
    B("Be intentional about who you consult with")],
7: [head("## The Long Game",
         "The question is whether you can sustain this work across a career.",
         "Invest in skills and relationships that sustain you.",
         "Choosing where to spend your energy is sustainability."),
    B("Choosing where to invest your limited energy is not a moral failure."),
    head("### Absorbing Setbacks Without Losing Direction",
         "Setbacks show that the work is difficult.",
         "Sustained clinicians have systems for processing frustration and grief.",
         "Staying connected to clients’ growth supports vicarious resilience."),
    B("These setbacks are not evidence that the work is futile."),
    head("## Permission to Set Limits",
         "You’re allowed to set limits on this work.",
         "Sustainable service requires a sustained clinician.",
         "Caring deeply doesn’t mean giving endlessly."),
    B("You are allowed to set limits on this work."),
    head("## Individual Practices That Support Structural Change",
         "Individual practices help while you work for structural change.",
         "Mark the transition between personal and professional roles.",
         "Small, deliberate rituals keep the roles from bleeding together."),
    B("The specifics matter less than the intentionality."),
    head("### Community Outside the Therapy Room",
         "Clinical work shows you trans life mostly through distress.",
         "Community connections keep joy and ordinary life in view.",
         "This perspective keeps you from centering pathology."),
    B("It reminds you that transgender life is not defined"),
    head("### Processing Grief and Anger",
         "Grief and anger are appropriate responses to this work.",
         "Unprocessed, they become numbness and cynicism.",
         "Keep them moving; resolution isn’t the goal."),
    B("Grief and anger need somewhere to go.")],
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
