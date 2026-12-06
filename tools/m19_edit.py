"""Module 19 hand pass, part 2: key points and one bold sentence per screen. Run after m19_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/19")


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
def LEAD(text): return ("LEAD", text)   # bold exactly this text
def BI(prefix): return ("BOLDITALIC", prefix)   # a mid-paragraph sentence inside an italic case paragraph


E = {
1: [head("## Beyond the Medical Milestones",
         "Most of a trans person’s relationship with their body plays out in ordinary moments.",
         "For many clients, getting dressed and looking in the mirror are the work of transition.",
         "Clinicians who track only medical milestones miss where identity is being built."),
    B("These are not preliminary activities"),
    head("## The Daily Negotiation of Embodiment",
         "Getting dressed can be a negotiation between identity, body, message, and safety.",
         "Dressing differently by context is risk management.",
         "The clinical question is what managing that gap costs the client."),
    B("The cognitive and emotional cost of daily safety assessments is real and cumulative."),
    head("### The Morning Mirror",
         "The mirror can be a site of dysphoria, recognition, or both in one morning.",
         "Ask about it directly.",
         "Mirror questions reach experience that abstract identity questions miss."),
    B("Clinicians can use the mirror as clinical territory by asking about it directly."),
    head("### Seasonal and Contextual Shifts",
         "Summer, swimming, and travel can bring predictable dread.",
         "Small practical losses add up to isolation.",
         "Anticipate seasonal patterns and help clients plan for them."),
    B("A client who dreads every approaching summer is experiencing a predictable grief cycle")],
2: [head("## Clothing and Presentation as Identity Work",
         "Clothing’s significance lies in the relationship with the body it makes possible.",
         "Binding, tucking, packing, and padding each carry relief and physical cost.",
         "Ask about mechanics only when it’s clinically relevant."),
    B("For transgender clients, clothing is rarely just clothing."),
    head("### The Symbolic Weight of Clothing",
         "A first purchase of gender-affirming clothing is often a milestone.",
         "Cost, sizing, retail options, and household dynamics can block access.",
         "Name the weight of hiding a wardrobe."),
    B("Clinicians should be prepared to hold the significance of these moments without minimizing them.")],
3: [head("## Hair as Clinically Significant",
         "Hair is visible, socially legible, and usually controllable.",
         "It’s tied to passing, safety, and dysphoria.",
         "Treat hair concerns as embodiment concerns."),
    B("Understanding this is the difference between recognizing a significant source of distress and dismissing it as vanity."),
    head("### Transmasculine Clients and Hair",
         "Slow, patchy facial hair growth can be intensely frustrating.",
         "Testosterone can bring male-pattern hair loss early in transition.",
         "Acknowledge the loss before normalizing it."),
    B("The clinical move is to acknowledge the complexity rather than rushing to normalize"),
    head("### When Hair Loss Is Recognition",
         "For some trans men, balding is affirming, even euphoric.",
         "Grief and recognition can coexist and shift over time.",
         "Stay with the client in the in-between."),
    B("Sit with them in the in-between.")],
4: [head("## Transfeminine Clients and Hair",
         "Facial hair requires daily management that estrogen can’t change.",
         "Laser and electrolysis are slow, costly, and often uncovered.",
         "The cost of hair removal compounds other barriers to transition."),
    B("The daily ritual of shaving, covering, or concealing facial hair is not a grooming routine."),
    head("### Scalp Hair Loss",
         "Estrogen rarely restores hair lost before transition.",
         "Some trans women claim a bald or shaved head as an affirming choice.",
         "Hold grief, pride, or both without forcing one story."),
    B("Your job is to make the room big enough for all of it."),
    head("### Danielle",
         "Danielle’s therapist read a shaved head as possible ambivalence about transition.",
         "Her question tied Danielle’s identity to a narrow standard of appearance.",
         "She’d never ask a cisgender woman the same thing."),
    B("She would never ask a cisgender woman who shaved her head whether she was sure she was a woman."),
    head("### Marcus",
         "Marcus’s therapist expected a crisis.",
         "He was experiencing euphoria at a body doing what male bodies do.",
         "An open question let him correct her."),
    BI("The hair loss that would be grief for one client is recognition for another.")],
5: [head("## Why Two Vignettes",
         "The same physical change can mean dysphoria or euphoria.",
         "Hair carries no inherent clinical meaning.",
         "Assuming which it is before asking is the error."),
    B("Their meaning lives in the client’s experience of them"),
    head("### The Asymmetry of the Errors",
         "Both therapists held assumptions; one tested hers with an open question.",
         "The other interpreted through her assumption and questioned Danielle’s identity.",
         "When the client contradicts your conceptualization, change the conceptualization."),
    B("Marcus’s therapist let her client’s experience become the data."),
    head("### The Cisgender Comparison Test",
         "Ask: would I raise this with a cisgender client making the same choice?",
         "If not, examine the assumption behind the question.",
         "Even a well-handled reaction can reveal assumptions worth taking to supervision."),
    B("If the answer is no, examine what assumption is driving the question."),
    head("### The Client’s Experience Is the Data",
         "A client’s report of their own experience is primary data.",
         "Clinical models are tools to recalibrate when they conflict with it.",
         "The skill is responding well when you predict wrong."),
    B("But when the tool contradicts the data, you do not discard the data."),
    head("### When Clinical Knowledge Becomes Clinical Assumption",
         "Population-level knowledge sharpens your ear and can’t replace listening.",
         "Use it to respond when a client raises hair.",
         "Don’t monitor every trans client’s hair for distress."),
    B("It is not meant to replace the listening.")],
6: [head("## Adornment and Modification as Reclamation",
         "Tattoos, piercings, and adornment can be acts of claiming the body.",
         "They often mark a shift from alienation toward ownership.",
         "Ask what a choice was like to make."),
    B("This shift is clinically significant."),
    head("### Makeup as Gendered Practice",
         "Many trans women learn makeup as adults, without years of practice.",
         "Stopping makeup can be a moment of clarity for trans men.",
         "Nonbinary clients may use makeup to disrupt binary expectations."),
    B("In all cases, the clinical framework is the same"),
    head("### Cultural Contexts of Adornment",
         "Adornment carries religious, cultural, and political meanings.",
         "Those meanings intersect with gender identity.",
         "Appearance is never a culturally neutral domain."),
    B("The clinician who treats appearance as a culturally neutral domain is missing essential context."),
    head("## Embodiment Without Medical Transition",
         "Many clients don’t pursue hormones or surgery, by choice or because of barriers.",
         "Presentation-based embodiment is the work itself.",
         "Never require clients to justify their identity."),
    B("A client who does not pursue hormones is not “less trans.”"),
    head("### The Role of Community and Models",
         "Seeing others embody gender without medical transition can validate and inform.",
         "The same spaces can fuel comparison and despair.",
         "Hold both realities."),
    B("The clinician’s job is to hold both realities")],
7: [head("## The Cost of Presentation Labor",
         "Daily presentation decisions add up to chronic cognitive load.",
         "Restroom avoidance has concrete health consequences.",
         "Unexplained fatigue may be presentation labor."),
    B("When a client says they are “tired for no reason,” presentation labor may be part of the reason."),
    head("### Exercise, Movement, and the Gendered Body",
         "Gyms, locker rooms, and pools are gendered spaces.",
         "Declining activity may reflect incompatible spaces more than low motivation.",
         "Help clients find movement that fits their embodiment needs."),
    B("Helping a client find forms of movement that work within their presentation constraints"),
    head("## The Mirror as Clinical Territory",
         "Mirror experiences change across a client’s process.",
         "Recognition in the mirror is a form of gender euphoria.",
         "Simple questions open this territory without mirror exercises."),
    B("When the mirror becomes unremarkable, something has healed."),
    head("## Joy in the Details",
         "Embodiment joy is often rooted in specific details.",
         "These moments show what’s working and where identity is moving.",
         "Resist redirecting joy to “deeper” material."),
    B("These moments are data.")],
8: [head("## Clinical Framework: Engaging with Embodiment",
         "Notice changes and offer the client the chance to talk about them.",
         "Follow the client’s language: “feel like myself” and “pass” point to different needs.",
         "Distinguish dysphoria from ordinary dissatisfaction, and refer when needed."),
    B("Follow the client’s language rather than substituting your own"),
    head("### Asking About Embodiment in Assessment",
         "Most intake forms skip the client’s relationship with their appearance.",
         "A few open questions signal that embodiment is clinical material.",
         "They work for any client."),
    B("These questions are open enough to avoid presumption"),
    head("### Holding Both Grief and Agency",
         "The body can be a source of grief and a site of creative agency.",
         "These coexist; they aren’t stages.",
         "Make room for both."),
    B("The clinician’s job is not to resolve this tension but to make room for both sides of it."),
    head("## What Clinicians Commonly Miss",
         "Unmentioned presentation changes, cost, and safety calculations are easy to miss.",
         "Hair concerns and small victories often go unaddressed.",
         "Ask about daily embodiment, not only medical milestones."),
    LEAD("In working with transgender clients around appearance and embodiment, several patterns of clinical oversight recur")],
}

for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    assert "!!! keypoints" not in t, f"lesson {n} already has key points"
    for e in eds:
        if e[0] == "LEAD":
            assert t.count(e[1]) == 1, (n, e[1][:70]); t = t.replace(e[1], "**" + e[1] + "**"); continue
        if e[0] in ("BOLD", "BOLDITALIC"):
            pre = e[1]
            assert t.count(pre) == 1, (n, t.count(pre), pre[:70])
            i = t.index(pre); j = sentence_end(t, i)
            if e[0] == "BOLD":
                t = t[:i] + "**" + t[i:j] + "**" + t[j:]
            else:
                assert t[i - 1] == " " and t[j] == " ", (n, pre)
                t = t[:i - 1] + "* ***" + t[i:j] + "*** *" + t[j + 1:]
        else:
            a, b = e
            assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
    p.write_text(t)
print("ok")
