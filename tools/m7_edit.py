"""One-time hand pass for Module 7 lessons. Each edit must match exactly once."""
from pathlib import Path
D = Path("/home/claude/beyond-acceptance/content/modules/07")
def kp(*items):
    return '!!! keypoints "Key points"\n' + "".join(f"    - {i}\n" for i in items) + "\n"
def head(h, *items):
    return (h + "\n\n", h + "\n\n" + kp(*items))
def B(s): return (s, "**" + s + "**")

EDITS = {
1: [
 ("You’re reading a 22-chapter book about", "You’re taking a 22-module course about"),
 head("## Introduction",
      "Transgender clients come to therapy for the same reasons anyone does.",
      "Seeing nothing but a client’s transness limits you as much as refusing to see it.",
      "Let the client decide when gender is relevant."),
 B("The clinician’s task is to be prepared for both and to let the client determine which is which."),
 head("## The Overcorrection Problem",
      "Clinicians new to affirming care risk seeing every presentation through a gender lens.",
      "Sometimes gender has nothing to do with the presenting concern.",
      "Centering gender when the client hasn’t is a clinical error."),
 B("Centering gender when the client hasn’t is a clinical error in its own right."),
 ("Consider the following clinical scenarios", "### Assumption or Attunement\n\n" + kp(
      "In each scenario, the overcorrection reaches for gender first.",
      "The affirming response treats the presenting concern with standard clinical skill.",
      "Stay open to gender becoming relevant.") + "Consider the following clinical scenarios"),
 ("|  |  |  |\n| :-: | :-: | :-: |\n| Presenting Concern | Overcorrection Response | Affirming Response |\n",
  "| Presenting Concern | Overcorrection Response | Affirming Response |\n| --- | --- | --- |\n"),
 B("The distinction is between *assumption* and *attunement*."),
],
2: [
 head("## The Clinical Principle: Follow the Client",
      "The client decides what therapy is about.",
      "Following the client is basic practice in client-centered therapy, motivational interviewing, and CBT.",
      "Identity-affirming practice is always appropriate; identity-focused work depends on the client."),
 B("The foundational principle is simple to state: the client gets to decide what therapy is about."),
],
3: [
 head("## Affirming Without Centering: A Practical Framework",
      "Correct name, pronouns, and language are baseline care.",
      "Announcing your affirming behavior turns it into a performance.",
      "Do it, and don’t announce it."),
 B("Just use the correct pronouns."),
 head("### Informed Awareness Without Assumption",
      "Your knowledge tunes your ear without setting the agenda.",
      "Hold cultural knowledge as a hypothesis.",
      "Consider every explanation for a concern before reaching for the identity-related one."),
 ("The clinician who has read this course knows", "The clinician who has worked through this course knows"),
 B("That knowledge tunes the clinician’s ear, so they are ready to hear something if the client raises it without having to raise it themselves."),
 head("### Periodic Check-Ins",
      "Open-ended check-ins leave room for gender-related concerns without spotlighting gender.",
      "Match how often you check in to the relationship and the presentation.",
      "The client chooses whether to walk through the door."),
 ("\\\\[presenting concern\\\\]", "[presenting concern]"),
 B("Each one opens a door the client can walk through or not."),
 head("### Recognizing the Intersection When It Appears",
      "A colleague misgendering the client is relevant; a project deadline usually isn’t.",
      "Respond to identity-related material as it emerges.",
      "The client signals which moment is which."),
 B("The client will signal which moment is which, if the clinician is listening."),
],
4: [
 head("## Common Traps for Well-Intentioned Clinicians",
      "These traps come from enthusiasm, and invested clinicians are the most likely to fall into them.",
      "A routine gender check-in tells the client you see their gender first.",
      "Clients years into transition can find it especially reductive."),
 B("“How are things going with your transition?” as a routine session opener signals that the clinician views the client’s gender as their most important characteristic."),
 head("### Attributing All Distress to Minority Stress",
      "Trans clients get depressed and anxious for all the reasons anyone does.",
      "Announcing your training asks the client for credit.",
      "Learn about transgender experience outside the session, without using the client as your teacher."),
 B("If every problem is attributed to being trans, the implicit message is that being trans is the problem."),
 ("is the voyeurism problem in a different costume", "is the voyeurism problem (covered in Module 15) in a different costume"),
 head("### Surprise When Gender Isn’t Central",
      "Surprise that a client is settled reveals an assumption that trans clients are always in crisis.",
      "Many transgender people are settled and living their lives.",
      "Ignoring gender fails the test of clinical judgment as surely as centering it."),
 ("identity\\!”", "identity!”"), ("so well\\!”", "so well!”"),
 B("A clinician’s surprise at this reality says more about the clinician’s expectations than about the client’s experience."),
],
5: [
 head("## The “Well” Trans Client",
      "Some transgender clients are thriving and in therapy for ordinary reasons.",
      "Be a good therapist, with your affirming knowledge in the background.",
      "A client who doesn’t need your specialized knowledge is material for supervision."),
 B("The clinical task here is straightforward: be a good therapist."),
 ("mention something about their body that has been bothering them.\n\nA client who has been settled", "mention something about their body that has been bothering them. A client who has been settled"),
 head("## When Gender Emerges Unexpectedly",
      "A gender-related disclosure can surface months into unrelated work.",
      "Give it full attention, and let the client decide what happens next.",
      "Hold both: the presenting concern and the client’s identity."),
 ('!!! quote ""\n    *A transgender client has been in therapy', '!!! case ""\n    A transgender client has been in therapy'),
 ("unsure what to do.*", "unsure what to do."),
 ("\n\nReceive the disclosure with the weight it carries.", "\n\n**Receive the disclosure with the weight it carries.**"),
 ("\n\nGive it appropriate clinical attention.", "\n\n**Give it appropriate clinical attention.**"),
 ("\n\nFollow the client’s lead about what happens next.", "\n\n**Follow the client’s lead about what happens next.**"),
 ("The clinician’s task is to:", "The clinician’s task has three parts."),
],
6: [
 head("## Implications for Case Conceptualization and Treatment Planning",
      "Gender identity belongs in your understanding of the client without automatically becoming a treatment target.",
      "Choose assessment instruments based on the presenting concern.",
      "Gender-related stressors enter the formulation when the assessment reveals them."),
 B("It does not automatically become a treatment target."),
 head("### Case Conceptualization",
      "Lead the conceptualization with the presenting concern.",
      "Keep minority stress as background awareness.",
      "Gender identity is one element among many in the full picture."),
 B("But the case conceptualization leads with the presenting concern, because that is what the client came in for."),
 head("### Treatment Planning",
      "A treatment plan for generalized anxiety looks like a treatment plan for generalized anxiety.",
      "Apply adaptations when the clinical situation calls for them.",
      "Add a gender identity goal only if the client names one."),
 ("described in other chapters of this course. Mindfulness exercises may require the modifications discussed in the modality adaptations chapter",
  "described in other modules of this course. Mindfulness exercises may require the modifications discussed in Module 14"),
 B("The client’s goals are the client’s goals."),
],
7: [
 head("## Supervision and the Clinician’s Own Process",
      "Overcorrection often comes from the clinician’s anxiety about getting it right.",
      "Bring the urge to apply your knowledge to supervision.",
      "Holding knowledge lightly is a skill that develops with practice."),
 B("This is normal, and it is the clinician’s material to bring to supervision."),
 ('!!! quote ""\n    *“I notice', '!!! script "Questions for supervision"\n    *“I notice'),
],
}
for n, eds in EDITS.items():
    p = D / f"lesson-{n}.md"; t = p.read_text()
    for old, new in eds:
        c = t.count(old)
        assert c == 1, (n, c, old[:70])
        t = t.replace(old, new)
    p.write_text(t)
print("ok")
