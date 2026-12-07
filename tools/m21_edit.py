"""Module 21 hand pass, part 2: key points and one bold sentence per screen. Run after m21_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/21")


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
1: [head("## Digital Identity and Online Spaces",
         "For many trans people, gender identity first becomes real online.",
         "Online spaces support identity development, community, and practice disclosing.",
         "Treating online life as separate from real life is an outdated framework."),
    B("Clinicians who treat online life as separate from “real life” are operating with an outdated framework."),
    head("## The Internet as Gender Laboratory",
         "Online spaces lower the social friction of trying a new name or pronouns.",
         "Rehearsing online works like a staged approach.",
         "Ask what the experience has been like."),
    B("The internet is not a substitute for the physical world; it is a rehearsal space for it."),
    head("## Names, Pronouns, and Avatars: The First Acts of Self-Determination",
         "Typing a chosen name may be the first time a client sees it attached to themselves.",
         "Avatars are visual statements about how a person wants to be seen.",
         "The gap between online and offline recognition is clinical material.")
    ,B("Notice what the clinician does here: they do not evaluate.")],
2: [head("## Community and Belonging",
         "Online community may be the only place a client’s identity is unremarkable.",
         "It provides information, modeling, peer support, and belonging.",
         "Losing access can mean losing all of these at once."),
    B("For many transgender people, online community is where that resilience factor lives."),
    head("### A Different Kind of Coming Out",
         "The first coming out may be to an online community.",
         "It often precedes in-person disclosure by months or years.",
         "Asking about online life, without surveillance, invites it into therapy sooner."),
    B("Not asking guarantees they will share it later, or not at all."),
    head("## The Information Pipeline",
         "Clients often arrive having researched extensively.",
         "Engage with what they’ve learned before correcting it.",
         "Help clients build their own way to evaluate sources."),
    B("The clinician’s role is not to police the pipeline but to help the client develop their own evaluative framework.")],
3: [head("## Social Media and the Comparison Trap",
         "Transition timelines and curated images set implicit benchmarks.",
         "For trans clients, appearance distress is often about safety and recognition.",
         "Name the grief and introduce the idea of curation."),
    B("For a transgender person, it is often about survival."),
    head("## Online Risks Specific to Transgender Users",
         "Doxxing can expose gender history to audiences the client didn’t choose.",
         "Old photos and tags can out clients without consent.",
         "The internet is both a space of freedom and a place where past selves persist."),
    B("For a client who is selectively out, doxxing can collapse the boundaries they have carefully constructed"),
    head("### Harassment and Targeted Campaigns",
         "Harassment of visible trans people is organized and persistent.",
         "It costs clients spaces they relied on and demands constant vigilance.",
         "It can link self-expression with punishment."),
    B("Online harassment of transgender people is organized, persistent, and often specifically aimed at visible transgender individuals."),
    head("### Misinformation and Predatory Content",
         "Anti-trans content is often designed to appear balanced.",
         "Questioning youth face grooming and harmful communities.",
         "The evidence doesn’t support the contagion model."),
    B("Some of this content specifically targets people who are questioning or early in their process")],
4: [head("## The Split-Self Experience",
         "Feeling more real online is a rational adaptation to constraint.",
         "Managing concealment across environments carries real costs.",
         "Integration is the goal, on the client’s timeline."),
    B("The split is between a self that is free and a self that is constrained"),
    head("## Parasocial Relationships with Transgender Creators",
         "Trans creators offer modeling, education, and aspiration.",
         "A creator’s harassment, departure, or detransition can hit hard.",
         "Ask who clients follow to understand their models of possibility."),
    B("None of these responses are irrational."),
    head("## Platform-Specific Considerations",
         "Platforms differ in how they shape exploration, community, and risk.",
         "Specific platforms will change; the dynamics will last.",
         "When you don’t know a platform, ask the client to describe it."),
    B("When a client mentions a platform you are not familiar with, say so.")],
5: [head("## Working with Parents and Digital Life",
         "Parents often believe the internet caused their child’s identity.",
         "Distinguish cause from context: finding language isn’t being taught to feel.",
         "Turban et al. found no evidence for social contagion."),
    B("The clinician can help the parent understand that the internet made the identity visible, not that it made the identity exist."),
    head("### Access Restriction as Safety Measure",
         "Taking away a phone can remove support, information, and self-expression at once.",
         "Any restriction needs a plan to replace those functions.",
         "Monitoring identity content is surveillance."),
    B("The answer cannot be “nowhere.”"),
    head("### Centering the Client",
         "Your primary obligation is to the client.",
         "Parents get support processing their response, not a vote on their child’s identity.",
         "You can be a bridge only if you keep the client’s trust."),
    B("A parent does not get to vote on whether their child is transgender.")],
6: [head("## Clinical Framework: Engaging with Digital Identity",
         "Five questions open a client’s online life without technical expertise.",
         "They ask who the client is there, what they get, what’s hard, who they follow, and what loss would mean.",
         "They’re invitations, not an assessment battery."),
    B("They are not an assessment battery; they are invitations"),
    head("### Integration as a Therapeutic Goal",
         "Integration brings the online and offline selves closer together.",
         "It often happens in small steps, each requiring a safety check.",
         "Support the process without directing it."),
    B("The timeline belongs to the client."),
    head("## Generational Differences in Digital Identity",
         "Younger clients may not experience online and offline as separate.",
         "Midlife clients may find language for something carried for decades.",
         "Older clients may feel alienated by youth-centered spaces."),
    B("The emotional intensity of late-discovery connection should not be mistaken for impulsivity.")],
7: [head("## When Digital Engagement Becomes Avoidance",
         "Online life expanding while offline life contracts can signal avoidance.",
         "Explore what the client is avoiding instead of restricting their online engagement.",
         "The gap between online and offline is the problem to work on."),
    B("The online space is not the problem."),
    head("## A Note on Your Own Digital Literacy",
         "You don’t need to use these platforms, only to follow the conversation.",
         "Never look up a client’s online presence.",
         "Access to their digital life is by invitation only."),
    B("Your access to it is by invitation only."),
    head("## Returning to Ellis",
         "Ellis’s therapist can treat the disclosure as a risk, a phase, a problem, or a self.",
         "Asking about the experience of being called Rowan opens the door.",
         "Offering to use Rowan in session brings the digital self into the room."),
    B("They have simply said: who you are in that space is welcome in this one.")],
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
