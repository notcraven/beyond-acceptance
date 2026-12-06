"""Module 20 hand pass, part 2: key points and one bold sentence per screen. Run after m20_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/20")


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
1: [head("## The Creative Life as Clinical Territory",
         "Trans clients often do sophisticated identity work through creative practice.",
         "Treating it as a hobby misses where identity is taking shape.",
         "This module covers recognizing that work; art therapy is a separate discipline."),
    B("You are not prescribing creativity."),
    head("## The Rehearsal Function of Creative Expression",
         "Creative spaces give permission to try on names, pronouns, and presentations.",
         "Exploration there doesn’t carry the weight of a permanent declaration.",
         "Rehearsal links to ACT, narrative therapy, and minority stress resilience."),
    B("This is not avoidance."),
    head("### What Rehearsal Looks Like in Practice",
         "Theater, fiction, and sewing can all carry rehearsal.",
         "Slow the moment down and let the client examine the feeling.",
         "Avoid naming it for them before they’re moving toward it."),
    B("The rehearsal function is most powerful when the client arrives at their own recognition")],
2: [head("## Art-Making and the Body",
         "In creative work, the body is the instrument rather than the subject.",
         "That mediation can make body engagement possible when direct body work floods.",
         "Attention stays on the product or performance."),
    B("It is the instrument, not the subject."),
    head("### Visual Art and Photography",
         "Art can externalize experiences that are hard to put into words.",
         "Self-portraiture is an act of identity construction.",
         "Curating how one is photographed is a form of agency."),
    B("A client who cannot describe their dysphoria may be able to paint it."),
    head("### Dance, Movement, and Physical Performance",
         "Movement can build a positive relationship with the body through action.",
         "Avoiding movement may say something worth gently exploring.",
         "Unusual intensity about a performance deserves attention."),
    B("The body in motion is doing something rather than being evaluated.")],
3: [head("## Writing and Narrative Identity",
         "Writing is a direct form of authoring a self.",
         "Journals let clients practice the language of identity privately.",
         "Explore what the practice means without asking to read it."),
    B("When a transgender client writes, they are literally authoring a self."),
    head("### Fiction and the Autobiographical Imagination",
         "Fiction lets clients explore identity through characters who aren’t the self.",
         "Many trans adults recognize gender exploration in their early writing.",
         "Listen for the emotional core, not the literary quality."),
    B("You are not analyzing the text as literature."),
    head("### Poetry and the Language of Becoming",
         "Poetry offers language for experiences existing terms don’t capture.",
         "Skill doesn’t determine clinical significance.",
         "Attend to the reaching for words."),
    B("A client does not need to be a skilled poet for their poetry to carry clinical significance."),
    head("### Music, Voice, and Sound",
         "Voice is one of the most gendered parts of experience.",
         "Singing can help clients befriend a changing or chosen voice.",
         "Musical choices can reveal the interior world a client is building."),
    B("Singing, in particular, involves the whole body")],
4: [head("## Drag as Gender Laboratory",
         "Drag isn’t the same as being trans, and many performers are cisgender.",
         "For many trans and nonbinary people, drag is a space to explore identity.",
         "Its meaning for trans performers differs from its meaning for cisgender ones."),
    B("Drag is not the same as being transgender."),
    head("### What Clinicians Need to Understand",
         "Choosing a drag name may be a first act of self-naming.",
         "Drag families can be a client’s primary support system.",
         "Explore the post-performance crash instead of pathologizing it."),
    B("Rather than pathologizing this crash, explore what it reveals about what the client needs."),
    head("## Cosplay and Character Embodiment",
         "Cross-gender cosplay is common, so exploration there stays private.",
         "Conventions function as liminal spaces.",
         "Disproportionate emotional intensity is clinically meaningful."),
    B("The meaning is private, even when the presentation is public.")],
5: [head("## Recognizing Creative Expression as Clinical Material",
         "Not every creative act is about gender.",
         "Recurring themes like transformation, doubling, and rebirth may signal identity work.",
         "The emotional charge matters more than the theme."),
    B("The presence of these themes does not mean the client is transgender."),
    head("### A Framework for Engagement",
         "Notice without interpreting, and ask open questions about the experience.",
         "Follow the affect when it shifts.",
         "Respect the narrative distance the client has chosen."),
    B("The goal is to create space for the client to make connections, not to make connections for them.")],
6: [head("## Cultural Context: Creative Expression Across Communities",
         "Gender-expansive creative traditions vary across communities.",
         "Ballroom’s house system can be a client’s primary family.",
         "Losing a house or house parent can be a major bereavement."),
    B("The ballroom scene is organized around"),
    head("### Indigenous and Global Traditions",
         "Many cultures have gender-expansive traditions older than Western categories.",
         "Creative practice may be inseparable from cultural and spiritual identity.",
         "Ask clients to teach you, with humility."),
    B("When in doubt, ask the client to educate you"),
    head("### Fan Communities and Participatory Culture",
         "Fan fiction and fan art can normalize gender experimentation.",
         "Community responses give social validation that may be missing elsewhere.",
         "Assess what a client gets from these spaces before dismissing them."),
    B("For clinicians who are unfamiliar with fan communities, the key clinical insight is this")],
7: [head("## Avoidance vs. Processing: A Clinical Distinction",
         "Even creative avoidance produces material the client can examine later.",
         "Concern is warranted when it’s exclusive, distressing, or compulsive.",
         "Ask whether the engagement is serving the client."),
    B("Even when creative engagement functions as a defense, it is a defense that produces evidence."),
    head("### A Note on Scope: Therapeutic Art vs. Art Therapy",
         "Art therapy is a credentialed profession with its own training.",
         "You can recognize and engage with creative expression clients bring.",
         "Refer to an art therapist for structured therapeutic art-making."),
    B("You are not an art therapist unless you have completed that training."),
    head("## Integrating Creative Expression into Treatment Planning",
         "Ask about creative outlets at intake.",
         "Track creative life like any other significant domain.",
         "Document it as strength and identity development."),
    B("This doesn’t require overhauling your treatment approach.")],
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
