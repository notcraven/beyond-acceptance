"""Module 9 hand pass: heading levels, callout styles, key points, one bold sentence per screen, bold lead-ins."""
import re
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/09")

def kp(*items): return '!!! keypoints "Key points"\n' + "".join(f"    - {i}\n" for i in items) + "\n"
def head(h, *items, new=None):
    """Add key points under heading h (optionally renaming it to `new`)."""
    return (h + "\n\n", (new or h) + "\n\n" + kp(*items))

def sentence_end(t, i):
    j = i
    while True:
        j = t.index(".", j + 1)
        nxt = t[j + 1:j + 2]
        if nxt in ("", " ", "\n", "”", "*") and not re.search(r"(?:\bal|\bU\.S|\be\.g|\bi\.e|\b[A-Z])$", t[i:j]):
            return j + 1 + (1 if nxt == "”" else 0)

def B(prefix):
    """Bold the whole sentence that starts with prefix."""
    return ("BOLD", prefix)

def S(prefix, new_prefix=None):
    """Bold a lead-in sentence (label) starting a paragraph."""
    return ("LEAD", prefix)

E = {
1: [head("## The Myth of the Single Story",
         "Every client brings race, body, faith, class, and national origin along with gender identity.",
         "Intersectionality (Crenshaw, 1989) describes how systems of oppression interact and compound.",
         "Seeing only gender means missing the client."),
    B("If you see only one part of your client, you are missing the client."),
    head("## Race and Ethnicity",
         "For many trans clients of color, race is the primary lens on the world.",
         "Trans women of color, especially Black trans women, face the highest rates of violence, homelessness, poverty, and HIV."),
    B("These numbers describe the daily lives of clients who may be sitting in your office."),
    head("### Compounded Minority Stress",
         "Racism and transphobia interact; they do not simply add together.",
         "Clients like Cam track gender safety and racial safety at the same time.",
         "Trans women of color face transmisogyny layered on racism."),
    B("He runs both calculations at once, in one body, in one moment, and your clinical conceptualization needs to hold that.")],
2: [head("### The Whiteness of “The Community”",
         "Many visible trans spaces are overwhelmingly white.",
         "Advice built on white, individualistic norms can cost clients of color their families and communities.",
         "Partial belonging, and the grief that comes with it, is clinical material.",
         new="## The Whiteness of “The Community”"),
    B("When you refer a client of color to community resources, ask yourself"),
    head("### Clinical Considerations for Working Across Race",
         "Your client may be assessing whether you can hold their race and their gender at once.",
         "Do your own learning, ask about the intersection, and expect racial dynamics in the relationship.",
         "Redirecting from racism to gender signals the limits of your competence."),
    B("What you demonstrate in the room answers those questions, whatever your intentions."),
    S("Do your own racial self-education."), S("Do not conflate oppressions."),
    S("Understand that “the trans community” is culturally specific."), S("Ask about the intersection explicitly."),
    S("Be prepared for the therapeutic relationship to carry racial dynamics."),
    (" The reading list in Appendix F includes resources.", "")],
3: [head("### Specific Considerations Across Racial and Ethnic Communities",
         "Particular communities bring particular pressure points.",
         "Black trans communities carry deep resilience, which is no reason to romanticize hardship.",
         "Familismo can make family both the deepest connection and the sharpest conflict.",
         new="## Specific Considerations Across Racial and Ethnic Communities"),
    B("Resilience born of necessity is different from thriving."),
    ("Asian American transgender clients may be navigating", "### Asian American, Arab American, and Indigenous Clients\n\n" + kp(
         "“Asian American” and “Arab American” each cover many countries, languages, and religions.",
         "Arab Americans are counted as White in federal data, which hides their health disparities.",
         "Two-Spirit and other Indigenous identities predate Western trans frameworks.") + "Asian American transgender clients may be navigating"),
    B("Clinicians should approach this with respect and without attempting to fit"),
    head("### Culturally Specific Experiences of Gender",
         "Many cultures hold long traditions of gender beyond the Western binary.",
         "A client in one of these frameworks may or may not also identify as transgender.",
         "Follow the client’s language for their own experience."),
    B("Your role is to understand their experience on its own terms")],
4: [head("## Disability and Neurodivergence",
         "Trans people are overrepresented in disability and neurodivergent communities.",
         "Autism is no reason to question a client’s gender identity.",
         "Treating gender as an autistic “fixation” has delayed care and broken trust."),
    B("The most important clinical implication: autism is no reason to question the validity of a client’s gender identity."),
    ("Autism can influence how a person experiences, understands, and communicates their gender.", "### How Autism Shapes Gender Experience\n\n" + kp(
         "Autism can shape how a client experiences and talks about gender.",
         "Precise or systematic language is a communication style.",
         "Sensory and executive function needs are practical barriers to plan around.") + "Autism can influence how a person experiences, understands, and communicates their gender."),
    B("These are practical barriers for your treatment plan to address."),
    S("Autistic clients may have a different relationship to social gender norms."),
    S("Autistic clients may communicate about gender differently."),
    S("Autistic clients may have specific sensory and processing needs that interact with gender transition:"),
    head("### Therapeutic Accommodations at the Intersection",
         "Make the therapeutic frame explicit.",
         "Adjust the room for sensory needs.",
         "Use concrete tools when emotions are hard to name, and help break transition tasks into steps."),
    B("Ask about sensory preferences and accommodate them."),
    S("Be explicit about the therapeutic frame."), S("Respect sensory needs in the therapy space."),
    S("Be prepared for alexithymia."), S("Recognize that executive function demands compound.")],
5: [head("### Physical Disability",
         "Physical disability complicates every stage of medical transition.",
         "Disability services and gender-affirming care rarely talk to each other.",
         "Your client’s exhaustion is a rational response to structural barriers.",
         new="## Physical Disability"),
    B("The cumulative effect is a client who must constantly advocate on two fronts"),
    head("### Chronic Illness",
         "Hormones interact with many chronic conditions and need medical monitoring.",
         "Support decision-making without minimizing risks or using them to discourage transition.",
         "Body fatigue is real and says nothing about ambivalence."),
    B("It is real, and it does not mean the client is ambivalent about transition."),
    head("### Mental Health Disability",
         "Mental health conditions were long used to deny or delay transition.",
         "A diagnosis does not invalidate gender identity or justify withholding care.",
         "Treat both at once; affirming care often helps the mental health condition."),
    B("The clinical reality is straightforward:")],
6: [head("## Faith and Spirituality",
         "Faith can hold loss, tension, love, and resilience at once.",
         "Many trans people have been harmed by religious institutions.",
         "Religious rejection can collapse a whole system of meaning."),
    B("Along with the real loss of community, it destabilizes a meaning-making system."),
    head("### Holding the Tension",
         "Do not assume a religious client is in denial or that leaving faith settled anything.",
         "Place faith in the resilience column, the stressor column, or both.",
         "Theological questions are clinical territory for the client."),
    B("Your role is to hold the tension between faith and identity without trying to resolve it."),
    head("### Specific Traditions, Specific Tensions",
         "Each tradition brings its own pressures and its own resources.",
         "Learn enough about your client’s tradition to ask good questions."),
    B("The through line for the clinician is the same:"),
    head("### Faith-Integrated Affirming Care",
         "Faith-integrated therapy can help clients reconcile faith and identity.",
         "Refer to a specialist when this work is outside your competence."),
    B("Faith-integrated work recognizes")],
7: [head("## Socioeconomic Status and Economic Realities",
         "Money shapes what is possible, prioritized, and deferred in nearly every session.",
         "Transition costs touch hormones, surgery, documents, and more.",
         "Financial grief, anger, and shame are therapeutic material."),
    B("The grief of wanting care you cannot afford is grief."),
    head("### Employment and Workplace Discrimination",
         "Trans people face discrimination at every stage of employment.",
         "Job searching can bring acute distress around references, gaps, and presentation.",
         "Employment instability is a chronic stressor that affects everything else."),
    B("Your therapeutic work here may include processing"),
    head("### Housing Instability and Homelessness",
         "Family rejection, job discrimination, and poverty converge into housing crisis.",
         "Shelters can be dangerous for trans residents.",
         "Practical, stability-focused therapy is appropriate therapy here."),
    B("For this client, that is appropriate therapy.")],
8: [head("## Immigration, Documentation, and National Origin",
         "Trans immigrants carry the vulnerabilities of immigration status and gender identity at once.",
         "Mismatched documents can mean an outing, suspicion, or detention.",
         "Any contact with a government system can carry consequences far beyond the moment."),
    B("A driver’s license with the wrong name and gender marker forces an outing every time it is presented."),
    head("### Cultural Context for Gender Across Nations of Origin",
         "Clients bring their country of origin’s understanding of gender.",
         "Asylum work can bring the therapy room into the legal system.",
         "Telling the story of persecution may be retraumatizing."),
    B("You may also need to understand that your client’s account of their gender identity may not map neatly"),
    head("### The Isolation of Multiple Marginalities",
         "Clients may be unaccepted in their immigrant community and misunderstood in trans spaces.",
         "Visibility carries different risks when it can lead to deportation.",
         "More active case management may be part of the work."),
    B("Their immigrant community may not accept their gender identity."),
    head("### Working with Interpreters and Across Language",
         "Gender vocabulary does not always translate.",
         "Brief interpreters and check that the interpretation feels accurate to the client.",
         "Small communities can make interpreter confidentiality a real concern."),
    B("Gender terminology is culturally and linguistically specific:"),
    head("## Additional Intersections",
         "Body size, rural life, and justice involvement each add specific barriers.",
         "BMI requirements can delay or block surgery.",
         "Gender and body image concerns can become intertwined with disordered eating."),
    B("Dysphoria related to body size and dysphoria related to gender can become intertwined"),
    head("### Rural and Geographic Isolation",
         "Rural clients may have few affirming providers and little anonymity.",
         "Telehealth helps but does not solve privacy, internet, or pharmacy access."),
    B("Telehealth has expanded access in meaningful ways"),
    head("### Incarceration and Justice System Involvement",
         "Trans people are overrepresented in the justice system.",
         "Incarceration brings high rates of violence and denied care.",
         "Reentry adds parole, employment, and housing barriers."),
    B("The system itself has likely been a site of gender-based harm.")],
9: [head("## When Identities Compound",
         "Clients live in bodies that hold every identity at once.",
         "Kai’s panic attacks make sense only when you see all of their identities together.",
         "Your task is to hold the complexity without simplifying it."),
    B("But your clients do not live in sections."),
    head("### The Intersectional Case Conceptualization",
         "Name the systems of power active in your client’s life and ask how they interact.",
         "Follow the client on which identity is most salient today.",
         "Check your own defaults and plan for the intersection itself."),
    B("A treatment plan that addresses gender dysphoria on Mondays"),
    S("What systems of power are active in this client’s life?"),
    S("Which identity is most salient for the client right now?"),
    S("What resources does the client have, and are they accessible across all of their identities?"),
    S("Where does the client experience belonging?"),
    S("What assumptions am I making based on my own positionality?"),
    S("How does my treatment plan account for the intersection, not just the individual identities?"),
    head("### From Conceptualization to Intervention",
         "Intersectional awareness should change what you do in session.",
         "Some “distorted” thoughts are accurate appraisals of racism and transphobia.",
         "Progress may look like triage, and the exhaustion deserves validation."),
    B("Challenging it as a cognitive distortion fails on two axes"),
    S("Adapt your therapeutic modality."), S("Adjust your referral network."),
    S("Be flexible about what “progress” looks like."), S("Validate the exhaustion."),
    head("## The Limits of Your Knowledge (And What to Do About Them)",
         "Ask the client with humility, without making them your teacher.",
         "Learn, consult, and refer when a need exceeds your competence.",
         "Know what your own identities bring into the room."),
    B("None of these positions is disqualifying"),
    S("Ask the client, with humility and without burden."), S("Do your own learning."),
    S("Seek consultation from clinicians who hold the relevant identities or expertise."),
    S("Know when to refer."), S("Examine your own intersections.")],
}

def dialogue(t):
    """Turn glued dialogue quote boxes into In session script boxes, one speaker per paragraph."""
    def fix(m):
        body = m.group(1).strip()
        parts = re.split(r"(?=\b(?:Clinician|Client):)", body)
        lines = [re.sub(r"^(Clinician|Client):\s*", r"**\1:** ", p.strip()) for p in parts if p.strip()]
        return '!!! script "In session"\n' + "\n\n".join("    " + l for l in lines) + "\n"
    return re.sub(r'!!! quote ""\n    ((?:Client|Clinician):[^\n]*)\n', fix, t)

for n, eds in E.items():
    p = D / f"lesson-{n}.md"; t = dialogue(p.read_text())
    if n == 9:
        old = re.search(r'!!! quote ""\n    \*(Kai is .*?)\*\n\n    \*(No single chapter.*?)\*\n', t, re.S)
        t = t.replace(old.group(0), '!!! case "Kai"\n    ' + old.group(1) + "\n\n" +
                      old.group(2).replace("No single chapter in this course", "No single module in this course") + "\n")
    for kind, *rest in [(e[0], e[1]) if e[0] in ("BOLD", "LEAD") else ("REPL", e) for e in eds]:
        if kind == "REPL":
            a, b = rest[0]
            assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
        else:
            pre = rest[0]
            assert t.count(pre) == 1, (n, kind, t.count(pre), pre[:70])
            i = t.index(pre)
            j = i + len(pre) if kind == "LEAD" else sentence_end(t, i)
            t = t[:i] + "**" + t[i:j] + "**" + t[j:]
    p.write_text(t)
print("ok")
