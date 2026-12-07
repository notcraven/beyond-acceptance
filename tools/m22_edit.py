"""Module 22 hand pass, part 2: key points and one bold sentence per screen. Run after m22_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/22")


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
1: [head("## Gaming and the Gender Diverse Community",
         "Nearly one in five active gamers is LGBTQ+, and more among younger players.",
         "Over a third of LGBTQ+ gamers say games helped them discover their identity.",
         "There’s a meaningful chance your client’s gaming life holds important identity work."),
    B("LGBTQ+ people are not a niche demographic within gaming."),
    head("### The Stories Behind the Numbers",
         "Trans game makers and players describe games as early spaces of discovery.",
         "A client’s avatar may predate their relationship with their own name.",
         "This module is about the games clients already play."),
    B("If you do not ask about it, you may never know."),
    head("## Why Games Matter for This Population",
         "Games offer exploration without exposure.",
         "Controlling a congruent avatar can feel like somatic rehearsal.",
         "Being seen accurately in a game builds an expectation of recognition."),
    B("The client doesn’t imagine what it might feel like to have a different body.")],
2: [head("## Character Creation as Identity Work",
         "Character creators work like digital mirror exercises.",
         "Modern games increasingly decouple body, voice, and pronouns.",
         "Both “I finally felt like myself” and “It wouldn’t let me look like me” are clinical material."),
    B("The clinician’s job is to recognize it as such."),
    head("## The Safe Playground",
         "Single-player games offer controlled exposure with low stakes.",
         "For clients in hostile settings, a game may be the only place to exist as themselves.",
         "Distance reduces threat, as in therapeutic role-play."),
    B("The stakes are low.")],
3: [head("## Exploring Masculinity Through Play",
         "Narrative games can be laboratories for masculinity.",
         "Arthur Morgan’s arc lets players build masculinity through small repeated choices.",
         "Ask a transmasculine client what kind of man they built and why."),
    B("Redemption in the game is not grand."),
    head("### Kratos",
         "Kratos models unbecoming: dismantling an inherited masculinity.",
         "He wants to be different and has no template for it.",
         "His arc can open conversations about strength and vulnerability."),
    B("The game makes you feel the weight of a man who wants to be different but has no template for it."),
    head("### Tyler Ronan and Abby Anderson",
         "Tyler Ronan is a trans man whose masculinity the story never questions.",
         "The backlash to Abby’s body shows how rigidly gender presentation is policed.",
         "These examples can externalize dynamics without asking for personal examples."),
    B("It is simply true.")],
4: [head("## Exploring Femininity Through Play",
         "Games that center fashion and aesthetic play are laboratories for femininity.",
         "*Infinity Nikki* treats feminine expression as valid without a male gaze.",
         "Transfeminine people often face a double bind around femininity."),
    B("Games that celebrate femininity without conditions offer an alternative experience"),
    head("### Ordinary Feminine Experience",
         "Many games offer ordinary feminine life without gatekeeping.",
         "Social games add being treated as one’s gender by other players.",
         "Treat “I just really like playing as her” as clinical data."),
    B("What unites these examples is their ordinariness.")],
5: [head("## Narrative Games as Externalization",
         "Game stories let clients engage hard themes at a safe distance.",
         "Clients often process themes through games before processing them directly.",
         "Follow the thread when a client describes an emotional response."),
    B("These are not therapeutic detours."),
    head("## Multiplayer Environments as Social Rehearsal",
         "Multiplayer games let clients practice being seen by others.",
         "Online affirmation can build confidence for offline steps.",
         "Help clients manage hostile spaces without discouraging exploration."),
    B("Clinicians should be aware that online multiplayer spaces are not universally safe.")],
6: [head("## A Framework for Clinicians",
         "You don’t need to game to use this material.",
         "Ask about gaming at intake with simple, non-leading questions.",
         "Avoid framing gaming as a problem until there’s a reason to."),
    B("For transgender clients, gaming may be the opposite of avoidance."),
    head("### How to Recognize Therapeutic Relevance",
         "Notice consistent cross-gender character creation, gently and without assumption.",
         "Strong reactions to in-game identity moments are clinically meaningful.",
         "Game language about identity often describes incongruence."),
    B("These are not throwaway metaphors."),
    head("### How to Integrate Gaming into Treatment",
         "Integration doesn’t require playing the game.",
         "Use the avatar as an assessment tool and map euphoria.",
         "Use game stories as a bridge to the client’s own narrative."),
    B("This can yield more identity-relevant information in five minutes than several sessions of direct questioning."),
    head("### Quick Reference: Game Types and Therapeutic Applications",
         "Different game types support different therapeutic work.",
         "Each type has its own risks to watch for.",
         "Treat the table as a starting point.")],  # table-only screen: no bold sentence
7: [head("## Practical Exercises for Session Use",
         "Exercises translate in-game experience into self-understanding.",
         "The Mirror of Self explores self-perception through an authentic avatar.",
         "Euphoria Mapping records what produces congruence."),
    B("The goal is not simply to play but to translate in-game experiences into meaningful self-understanding."),
    head("### The Future Self",
         "Clients build and play as their future self.",
         "Afterward, explore what they want to carry into daily life.",
         "Ask what already exists and what one more piece would take."),
    B("In the following session, explore what parts of the experience they want to carry into their real life."),
    head("### When Games Reinforce Dysphoria",
         "In-game limitations can become material about systemic exclusion.",
         "Help the client separate personal inadequacy from systemic limitation.",
         "Let emotion lead before interpretation."),
    B("the game’s failure to represent them is not their failure to fit.")],
8: [head("## When Gaming Is Avoidance, and How to Tell the Difference",
         "Time spent tells you little about function.",
         "Ask whether play leaves the client more connected and whether it enriches or replaces life.",
         "Curiosity and integration suggest processing; vagueness and compartmentalization suggest avoidance."),
    B("Duration alone tells you nothing."),
    head("## What You Do Not Need to Know, and What You Do",
         "You don’t need to game or know the titles.",
         "Saying “I’m not familiar with that game” makes the client the expert.",
         "Dismissing gaming dismisses part of the client’s emotional life."),
    B("Neither of these responses is affirming."),
    head("## A Note on the Limits of Representation",
         "Body diversity, aging, disability, and race lag behind gender options in games.",
         "Missing sliders can mirror real-world exclusion.",
         "Noticing them can open conversations about visibility."),
    B("When a client notices which sliders do not exist, they start to see whose realities have been left out.")],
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
