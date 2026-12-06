"""Module 15 hand pass, part 2: key points and one bold sentence per screen. Run after m15_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/15")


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
def BI(prefix): return ("BOLDITALIC", prefix)   # a mid-paragraph sentence inside an italic case paragraph


E = {
1: [head("## The Inevitability of Mistakes",
         "Every clinician who works with transgender clients will make mistakes.",
         "Fear of mistakes makes clinicians stilted and avoidant, which is its own harm.",
         "Competent care is defined by accountability."),
    B("The question is what kind of clinician you will be when you do."),
    head("## Misgendering: The Most Common Mistake",
         "Misgendering is the mistake clinicians fear most and make most often.",
         "It lands on top of misgendering the client already carries from the rest of their day.",
         "A single slip rarely ends the relationship; the response decides what happens next."),
    B("What damages trust isn’t the mistake itself."),
    head("### The Misgendering Response Protocol",
         "Correct yourself briefly, skip the long apology, skip the explanation, and move on.",
         "Practice until the response is automatic.",
         "Keep the client’s experience at the center of the session."),
    B("You need to override those instincts with a response that is brief, clean, and returns the focus to your client.")],
2: [head("## The Anatomy of Over-Apologizing",
         "Over-apologizing reverses the direction of care in the room.",
         "It asks the client to reassure you and spends their session time on your guilt.",
         "A brief correction shows accountability without asking for anything back."),
    B("But the over-apology does something the clinician doesn’t intend"),
    head("### When It Was Not a Slip",
         "A slip is a motor error; an embedded error reveals the frame you were holding.",
         "Use the same protocol in session.",
         "Reflect more deeply afterward when the error was conceptual."),
    B("But the reflection afterward should be more searching"),
    head("### When Misgendering Becomes a Pattern",
         "Repeated misgendering is a clinical problem to address actively.",
         "Causes include an untrained motor habit, unconscious bias, or an identity you haven’t fully integrated.",
         "Don’t ask the client for patience; the work is yours outside the room."),
    B("A single slip is a mistake.")],
3: [head("## Microaggressions in the Therapy Room",
         "Microaggressions convey demeaning messages, often without the speaker noticing.",
         "In therapy they come from the person the client chose to trust.",
         "The work is learning to hear your words the way your client hears them."),
    B("It is the place the client came to be safe."),
    head("### What You Say and What Your Client Hears",
         "Many well-meant statements carry assumptions about passing, choice, or legitimacy.",
         "Use the table to catch these patterns in your own speech."),
    B("It is a starting point for developing the self-awareness"),
    head("### The Intent vs. Impact Distinction",
         "Microaggressions don’t require malice to cause harm.",
         "Impact is defined by what the client receives.",
         "Examine the assumption that produces the statement."),
    B("The goal is to close the gap."),
    head("### A Vignette: The Well-Intentioned Compliment",
         "Praising how well a client passes ties your approval to their appearance.",
         "Tracking the client’s emotional state works better."),
    BI("This tracks the emotional state rather than evaluating the appearance."),
    head("### Microaggressions You May Not Recognize in Your Own Practice",
         "Some microaggressions live in the therapeutic frame instead of a single sentence.",
         "Watch for making gender the focus, treating the client as a spokesperson, surprise at normalcy, and using the client as a teacher."),
    B("The distinction is between learning about the population and learning about the person.")],
4: [head("## The Line Between Curiosity and Voyeurism",
         "Clinical curiosity is essential.",
         "Curiosity that serves the clinician crosses a line more often than clinicians realize."),
    B("The problem arises when that interest follows the clinician into the therapy room"),
    head("### The Three-Question Test",
         "Ask whether the information serves the client’s goals.",
         "Ask whether you’d ask a cisgender client the same thing.",
         "Ask whether the client would feel respected if they heard your motivation."),
    B("It takes seconds and will save you from the majority of voyeuristic missteps."),
    head("### Common Voyeuristic Pitfalls",
         "Anatomy questions, before-and-after interest, sexual curiosity, and transition-as-spectacle are common pitfalls.",
         "Follow the client’s lead when they raise these topics.",
         "If you’ve “always wondered,” write it down and look it up later."),
    B("Your client is living their life."),
    head("### A Vignette: The Question That Did Not Need to Be Asked",
         "One unneeded question about the body can flatten a session.",
         "The question failed every part of the three-question test."),
    BI("Jordan hadn’t raised their body as a concern.")],
5: [head("## Rupture and Repair in the Therapeutic Relationship",
         "Ruptures happen in every therapeutic relationship.",
         "Transgender clients often carry histories of harm from helping professionals.",
         "That history makes repair essential."),
    B("This history doesn’t make the therapeutic relationship fragile."),
    head("### Recognizing a Rupture",
         "Many ruptures go unannounced.",
         "Watch for withdrawal, deflection, testing, missed sessions, and emotional flattening.",
         "Direct feedback is a gift; repaired ruptures can strengthen the alliance."),
    B("Receive this as the gift it is."),
    head("### Step One: Acknowledge What Happened",
         "Name the rupture yourself; don’t wait for the client.",
         "Name the specific behavior and its likely impact."),
    B("Name the mistake or the rupture directly."),
    head("### Step Two: Take Responsibility Without Centering Yourself",
         "Process your guilt on your own time.",
         "In session, take responsibility and invite the client’s experience."),
    B("One response asks for comfort."),
    head("### Step Three: Listen",
         "Listen fully, without defending or explaining your intent.",
         "Repair can model accountability many clients rarely see."),
    B("You are modeling that harm can be named, held, and repaired."),
    head("### Step Four: Change the Behavior",
         "Repair is complete when the behavior changes.",
         "Clients watch what you do more than what you say."),
    B("Repair without behavior change is just an apology")],
6: [head("## When Repair Is Not Possible",
         "Sometimes a client decides to leave.",
         "Respect the decision and offer a warm, easy referral.",
         "Afterward, take what you missed to supervision."),
    B("Respect the client’s decision."),
    head("### A Vignette: The Rupture That Was Not Named",
         "A well-meant caution can land as gatekeeping.",
         "Unnamed ruptures can end therapy before repair is possible."),
    BI("If Gloria had caught the shift in session eight and named it, there might have been something to repair."),
    head("## How to Handle Not Knowing Something",
         "Don’t pretend to know.",
         "Don’t make the client your textbook.",
         "Don’t repeat “I’m still learning” across sessions."),
    B("The labor of your education belongs to you."),
    head("### What to Do Instead",
         "Ask what something means to this client specifically.",
         "Say you’ll read up between sessions.",
         "Track the emotion even when the details are unfamiliar."),
    B("The first is a clinical question.")],
7: [head("## Building a Practice of Accountability",
         "Make accountability structural, part of your habits and systems.",
         "Arrange consultation with someone experienced in gender-affirming care.",
         "A trans colleague isn’t your consultant."),
    B("Consultation isn’t a sign of weakness."),
    head("### Review Your Own Reactions",
         "After sessions, reflect on discomfort, curiosity, assumptions, and moments the client pulled back.",
         "Use correct names and pronouns in your notes and thoughts too."),
    B("The goal is self-awareness, not self-punishment."),
    head("### Invest in Ongoing Education",
         "Gender-affirming care keeps evolving.",
         "Build continuing education into your calendar, including trainings led by transgender clinicians.",
         "Competence is a practice you maintain."),
    B("Competence isn’t a credential you earn once."),
    head("## Safe Enough, Not Perfect",
         "Referring out is for genuine lack of competence, which learning and consultation can build.",
         "The standard is safe enough: effort, quick correction, and responsibility.",
         "Safe enough demands honesty, which is harder than perfection."),
    B("The standard isn’t perfection.")],
}

for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    assert "!!! keypoints" not in t, f"lesson {n} already has key points"
    for e in eds:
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
