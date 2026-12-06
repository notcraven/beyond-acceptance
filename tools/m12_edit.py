"""Module 12 hand pass, part 2: key points under each screen's first heading and one bold sentence per screen.
Run after m12_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/12")

def kp(*items): return '!!! keypoints "Key points"\n' + "".join(f"    - {i}\n" for i in items) + "\n"
def head(h, *items): return (h + "\n\n", h + "\n\n" + kp(*items))

def sentence_end(t, i):
    j = i
    while True:
        j = min(k for k in (t.find(".", j + 1), t.find("?", j + 1), t.find("!", j + 1)) if k != -1)
        nxt = t[j + 1:j + 2]
        if nxt in ("", " ", "\n", "”", "*") and not re.search(r"(?:\bal|\bU\.S|\be\.g|\bi\.e|\b[A-Z])$", t[i:j]):
            return j + 1 + (1 if nxt == "”" else 0)

def B(prefix): return ("BOLD", prefix)
def BX(exact): return ("BOLDX", exact)

E = {
1: [head("## Why This Conversation Matters",
         "Sexuality is among the most clinically significant topics with transgender clients, and among the most avoided.",
         "Avoiding it tells clients this part of their life is unspeakable.",
         "You don’t need to raise it unprompted. Make the room safe enough that the client can."),
    B("Your job is to make the room safe enough"),
    head("## The Silence Around Sex",
         "Clinician discomfort, fear of seeming voyeuristic, and assumptions of difference keep the door closed.",
         "Precision answers the voyeurism concern: ask what’s clinically relevant.",
         "The approach is the one you use with any client’s sexual concerns.",
         "A client who never mentions sex may be waiting to see if it’s safe."),
    B("The only way to know is to create the opening.")],
2: [head("## Creating the Opening",
         "Follow the client’s lead, and also create space.",
         "One well-timed, open-ended question can do it without intruding."),
    B("A single, well-timed, open-ended question can create that opening"),
    head("### When to Create the Opening",
         "Natural moments include starting hormones, new relationships, body image concerns, and surgery.",
         "A shift in affect can signal an unspoken topic.",
         "You don’t need to wait for a crisis."),
    B("You need to create one clear moment"),
    head("### Language That Opens the Door",
         "Tone matters more than wording: matter-of-fact, warm, and clinically grounded.",
         "If the client declines, respect it and don’t keep circling back.",
         "Don’t assume a transgender client has sexual concerns tied to gender."),
    B("If the client declines to engage, respect that completely.")],
3: [head("## Body Image During Sex",
         "Sex is often when awareness of the body, and dysphoria, peaks.",
         "Clients may avoid intimacy, dissociate, restrict it, or push through.",
         "These patterns call for attention when they cause distress or limit connection."),
    B("Gender dysphoria doesn’t pause for intimacy."),
    head("### The Clinical Work",
         "The goal is presence, pleasure, and connection, even with dysphoria in the picture.",
         "Name the pattern without pathologizing it, and separate desire from capacity.",
         "Map where the body is intolerable, neutral, or euphoric.",
         "Strategies that work for the client don’t need to be overcome."),
    B("The clinical question is whether the client is satisfied with their experience"),
    head("### Dissociation During Sex",
         "Dissociation during sex is common and can be driven by dysphoria, trauma, or both. Assess which.",
         "Adapt grounding for sexual contexts: pause signals, anchoring touch, verbal connection.",
         "Normalize it as protection, and build conditions for staying present."),
    B("The goal isn’t to stop dissociating by force of will")],
4: [head("## Changes in Sexual Function During Hormone Therapy",
         "Changes in sexual function are an expected effect of hormone therapy.",
         "Many clients aren’t prepared for them.",
         "Your role is the emotional side: understanding, normalizing, and processing."),
    B("Your role is to understand what your client is experiencing"),
    head("### Testosterone",
         "Libido often rises sharply within weeks.",
         "Arousal and orgasm can change, along with genital sensitivity.",
         "Clients may find these changes affirming, overwhelming, or complicated."),
    B("For others, particularly those with histories of sexual trauma"),
    head("### Estrogen and Anti-Androgens",
         "Spontaneous libido and erections often decrease, and arousal becomes more diffuse.",
         "Some clients welcome these changes; others feel grief or relational strain.",
         "The prescriber manages dosing. You work with what the changes mean to the client."),
    B("Your role is the emotional landscape:"),
    head("### What Not to Say",
         "Well-meant responses can tell clients their experience doesn’t deserve attention.",
         "Ask how the client feels about a change before pointing to the prescriber."),
    B("Certain clinical responses to sexual function changes do more harm than good")],
5: [head("## Disclosure to Sexual Partners",
         "Disclosure to a partner carries vulnerability, possible rejection, and sometimes physical risk.",
         "Clients deserve clinical support with it."),
    B("It isn’t a simple communication task."),
    head("### The Decision to Disclose",
         "There’s no universally correct time to disclose, or decision about whether to.",
         "Help the client weigh hopes, fears, outcomes, and what they need to feel safe."),
    B("Your role is to help them think through the decision"),
    head("### Processing Rejection",
         "Rejection after disclosure touches several wounds at once.",
         "Let the grief have room before offering perspective.",
         "Help the client separate the other person’s limits from a belief that they’re unlovable."),
    B("At the same time, help the client distinguish"),
    head("### Safety",
         "Transgender people, especially transgender women of color, face disproportionate violence.",
         "Include safety planning when disclosure could be dangerous.",
         "Treat safety concerns as information."),
    BX("Do not treat safety concerns as anxiety to be managed. Treat them as information to be respected.")],
6: [head("## Navigating New Sexual Identities",
         "Transition can change the social meaning of a client’s attractions even when the attractions stay the same.",
         "Clients may lose a community, need new language, or come out again."),
    BX("This can be exhilarating. It can also be deeply disorienting."),
    head("### When Attractions Shift",
         "For some clients, the attractions themselves change during transition.",
         "Research on why, and how often, is mixed.",
         "The shift carries clinical weight whatever its cause."),
    B("What is not in dispute is that a meaningful number"),
    head("### When a Shift Collides with Identity",
         "A shift in attraction can feel like losing a label and a home.",
         "Changes in attraction have been linked to depression and self-harm, so take them seriously.",
         "Some clients feel a revelation; others feel disrupted. Both responses are valid."),
    B("They are experiencing a genuine change in their internal landscape"),
    head("### Holding the Exploration",
         "A shift in attraction says nothing about whether the client’s gender identity is stable.",
         "Sexual identity is the client’s to define.",
         "Normalize the uncertainty and resist pushing toward a label."),
    BX("A change in who you are attracted to isn’t a change in who you are.")],
7: [head("## Post-Surgical Sexuality",
         "After genital surgery, sensation, anatomy, and communication with partners all involve new learning.",
         "Integration is physical and psychological."),
    B("The body they are now navigating is, in a very literal sense, new."),
    head("### The Integration Process",
         "Many clients find surgery affirming and deeply satisfying.",
         "Others feel grief or a gap between expectation and reality.",
         "Disappointment doesn’t mean the client made a mistake."),
    BX("Neither response is wrong. Both deserve clinical space."),
    head("### Sensation and Relearning",
         "The brain needs time, often months, to map new sensation.",
         "Encourage exploration over performance.",
         "Ask about anatomical details only when the client raises them and they’re clinically relevant."),
    B("Encourage clients to approach this process with curiosity")],
8: [head("## Supporting Couples Through Intimacy Changes",
         "Transition changes intimate relationships, and the partner’s experience matters clinically too.",
         "The transgender partner’s identity isn’t negotiable, and the other partner’s grief isn’t transphobia.",
         "Give the partner’s adjustment its own frame, and help the couple build new language for intimacy.",
         "Help the couple reach clarity, even if the relationship ends."),
    B("The clinical work is to create enough space for both experiences"),
    head("## Joy, Pleasure, and the Affirmed Body",
         "Many clients experience sex in an affirmed body as a revelation.",
         "Sexual joy and euphoria are therapeutic outcomes.",
         "Slow down and explore joy with the same attention you give distress."),
    B("When a client reports sexual joy, don’t rush past it")],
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
        elif e[0] == "BOLDX":
            assert t.count(e[1]) == 1, (n, t.count(e[1]), e[1][:70])
            t = t.replace(e[1], "**" + e[1] + "**")
        else:
            a, b = e
            assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
    p.write_text(t)
print("ok")
