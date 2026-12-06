"""Module 11 hand pass, part 2: key points under each screen's first heading and one bold sentence per screen.
Run after m11_structure.py."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/11")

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
1: [head("## No Window That Closes",
         "Transgender identity can surface at any age, and it’s real at every age.",
         "The clinical needs change across the lifespan. The validity of the identity doesn’t.",
         "Questions about timing can turn into gatekeeping. Meet the client at whatever age they arrive."),
    B("There is no window that opens and then closes."),
    head("## Children and Early Adolescents",
         "Most children have a sense of their gender by age three or four.",
         "Transgender children’s identities are as deeply held as their cisgender peers’.",
         "If you aren’t trained in developmental approaches to gender, refer. That’s responsible practice."),
    B("They are telling you who they are."),
    head("### What the Evidence Shows",
         "Children who are consistent, persistent, and insistent about their gender usually stay that way into adulthood.",
         "Gender exploration and nonconformity are also normal parts of development.",
         "Support the child’s exploration without rushing to a conclusion or blocking a path."),
    B("The clinical task is to support the child’s exploration"),
    head("### Social Transition in Childhood",
         "Social transition is fully reversible and linked to better mental health.",
         "Socially transitioned children show anxiety and depression levels similar to cisgender peers.",
         "Give parents’ fears clinical space without letting them override the child’s consistent self-report."),
    B("They are not, however, a reason to override")],
2: [head("## Medical Considerations in Adolescence",
         "Puberty blockers pause puberty and are reversible.",
         "Hormone therapy for older adolescents involves careful, individualized, multidisciplinary care.",
         "Your role is support and assessment. Medical eligibility isn’t yours to decide."),
    B("As a mental health clinician, your role in these medical decisions is to support"),
    head("### The Political Dimension",
         "Laws restricting care for minors aren’t based on clinical evidence.",
         "Major medical and mental health organizations support developmentally appropriate care for minors.",
         "Public debate about young people’s existence is a distal stressor; account for it in your work.",
         "In restricted jurisdictions, consult legal counsel and your ethics board (see Module 16)."),
    B("The politicization of gender-diverse youth is itself a source of harm.")],
3: [head("## Emerging Adults: The Twenties",
         "Many transgender people take their first concrete steps toward transition between eighteen and twenty-nine.",
         "Leaving home, finding language and community, and having room to think can all be catalysts.",
         "Transition stacks on top of the usual tasks of this stage: autonomy, relationships, career, separation from family."),
    B("The developmental tasks of this period"),
    head("### Clinical Considerations",
         "Developmental tasks collide: the family struggling with the client’s identity may also be paying for housing or insurance.",
         "College can be liberating and overwhelming, and campus systems may not be ready.",
         "Outside college, online communities often fill the gap. Treat them as real support."),
    B("For many transgender young adults, the internet"),
    head("### Family Renegotiation in the Twenties",
         "Coming out often overlaps with the work of renegotiating family relationships.",
         "Family rejection can cost housing, insurance, and safety as well as love.",
         "Conditional acceptance can be harder to name and grieve than outright rejection."),
    B("If your client has been rejected by their family, attend to the practical consequences"),
    head("### The Comparison Trap",
         "Clients may compare their bodies and progress to cisgender peers and other transgender people.",
         "Social media feeds a curated, unrealistic picture of transition.",
         "Ask about online communities with open curiosity. Suspicion closes the conversation."),
    B("Help the client examine what they are comparing themselves to")],
4: [head("## Adults in Midlife: The Thirties, Forties, and Fifties",
         "Coming out in midlife isn’t late. It often follows decades without language, safety, or room to act.",
         "A midlife client is transitioning inside an established life: career, home, partner, children, aging parents."),
    B("They are someone who has finally found the conditions"),
    head("### The Weight of Accumulated Life",
         "Midlife transition is like renovating a house while living in it.",
         "Plan treatment around the volume of simultaneous adjustments.",
         "Overwhelm isn’t the same as ambivalence about transition."),
    B("Treatment planning should account for this reality."),
    head("### Grief of Lost Time",
         "Grief for the years spent in a role that didn’t fit is near-universal in midlife transition.",
         "Anger, regret, and envy of younger people can complicate it.",
         "Resist reframing the loss. Sit with it, and let hope arrive on the client’s timeline."),
    B("Sitting with the loss (without rushing to silver linings) is what the client needs from you."),
    head("### Marriages and Long-Term Partnerships",
         "Coming out to a long-term partner is one of the most anxiety-laden steps.",
         "The partner’s grief and fear deserve space, and they don’t get a veto over the client’s identity.",
         "Support the process without predicting or prescribing whether the relationship lasts."),
    B("The partner’s grief, confusion, and fear are real and deserve clinical space")],
5: [head("## Careers and Professional Identity",
         "Coming out at work raises practical and existential questions about credibility, safety, and money.",
         "Employment discrimination against transgender people remains pervasive.",
         "Help with timing, disclosure, and HR conversations, and treat accurate fear as accurate."),
    B("The fear of professional consequences is real"),
    head("### Children and Parenting During Transition",
         "Young children usually follow the adults’ emotional cues and adjust well.",
         "Adolescents and adult children may react with embarrassment, betrayal, or grief.",
         "A child’s first reaction isn’t the final word. Adjustment is a process."),
    B("When working with a transitioning parent, help them understand"),
    head("### The “Midlife Crisis” Dismissal",
         "Clients often hear that their gender identity is a midlife crisis.",
         "A midlife reckoning may be what finally makes the identity impossible to ignore.",
         "Validate the client’s frustration without defending the identity."),
    BX("The identity doesn’t need to be proven. It needs to be supported.")],
6: [head("## Older Adults: The Sixties and Beyond",
         "Transgender older adults are often invisible in clinical discussion.",
         "Many came of age when their identity was pathologized or criminalized.",
         "Believe them, support them, and don’t ask them to justify decades of survival."),
    B("What they need from you is neither complicated nor easy:"),
    head("### Coming Out Later in Life",
         "Relief and grief often arrive together, and both are real.",
         "Anger at the world, at specific people, and at themselves is common.",
         "Shift “Why didn’t I do this sooner?” toward what made it impossible then and what has changed."),
    BX("The client did not fail to act. They survived until acting became possible."),
    head("### The Body in Later Life",
         "Hormone therapy in older adults is generally safe and effective with age-aware medical oversight.",
         "Beginning hormones can reconnect a client with a body they’ve long felt apart from.",
         "Surgery is an option for some older clients; choosing it or declining it needs no justification.",
         "Assuming it’s too late for medical transition is ageist."),
    B("The broader clinical point is this:"),
    head("### Social Isolation and Support Networks",
         "Older transgender adults often have smaller support networks, for cumulative reasons.",
         "LGBTQ+ spaces tend to center younger people.",
         "Help clients find connection, and acknowledge how hard vulnerability is after decades of self-protection."),
    B("Clinically, this means attending to the client’s social world")],
7: [head("## Long-Term Care and End-of-Life Concerns",
         "Clients may fear care facilities where staff misgender them or ignore their name.",
         "Fear that dementia could erase a hard-won identity deserves practical attention.",
         "Ask about end-of-life planning: advance directives, healthcare proxies, and documented wishes."),
    B("This is a fear that deserves to be taken seriously"),
    head("### Historical Context Matters",
         "Older clients may have lived through police raids, the AIDS crisis, and harmful psychiatric practices.",
         "Distrust of institutions and reluctance to disclose are adaptive responses.",
         "Use the client’s own language for their identity, even if it’s older vocabulary."),
    B("It is the ground your client stands on.")],
8: [head("## Nonbinary Experience Across the Lifespan",
         "Nonbinary people exist at every age.",
         "Young nonbinary people are often told they’re confused or “not really trans.”",
         "For older nonbinary adults, new language can bring clarity and deepen lost-time grief.",
         "Follow the client’s goals, which may include some medical steps and not others."),
    B("Support what the client is actually seeking"),
    head("## The “Too Late” Myth",
         "The belief that transition has an age limit is common and harmful.",
         "Internalized ageism, youth-focused culture and media, and past medical practice all feed it.",
         "You may meet it in clients, families, colleagues, and yourself."),
    B("This belief is a lie."),
    head("### How the Myth Manifests Clinically",
         "The myth shows up directly (“I’m too old for this”) and indirectly, as avoidance or resignation.",
         "Fears about passing have some basis in physical reality and are inflated by a culture that equates success with invisibility.",
         "Help the client separate what they want from what they’ve been told to want."),
    BX("Passing is not the goal of transition. Authenticity is."),
    head("### Dismantling the Myth in Session",
         "Skip the platitude. Help the client examine where the belief came from and what it costs.",
         "Externalize the belief, explore its cost, offer counter-narratives as information, and sit with ambivalence.",
         "Ambivalence reflects real stakes. It doesn’t mean the identity is uncertain."),
    B("If you help the client examine where the belief came from")],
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
