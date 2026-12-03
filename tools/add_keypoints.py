"""One-time: insert key points and bold the key sentence on each screen of Modules 1 and 2.

Key points live in the lesson Markdown as a `!!! keypoints` block under each screen's
first heading, so they can be edited alongside the text from now on.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from screens import split_screens  # noqa: E402

KP = {
 ("01", 1): [
  (["Willingness to help is where competence starts. It isn’t competence yet.",
    "Most missteps with trans clients come from gaps in knowledge more than gaps in empathy.",
    "This module builds the shared foundation everything after it depends on."],
   "But willingness alone is not competence."),
  (["The field spent decades treating gender variance as a disorder.",
    "DSM-III (1980) introduced “Transsexualism”; DSM-IV (1994) renamed it Gender Identity Disorder.",
    "Under DSM-IV, a trans person with no distress was still diagnosable."],
   "The very existence of a transgender identity was classified as pathology."),
  (["Clinicians became gatekeepers who decided whether a client was “trans enough” for medical care.",
    "Clients learned to perform the narrative clinicians expected, even when it didn’t fit their lives."],
   "The clinical encounter became a test to pass rather than a space to be understood."),
  (["Every major professional organization now opposes conversion therapy.",
    "Subtler forms persist: repeatedly asking why, requiring extended evaluation, treating transition as a last resort.",
    "Module 16 covers this in depth."],
   "may be practicing a soft version of conversion without recognizing it"),
  (["Gatekeeping taught many trans people to see therapists as obstacles to care.",
    "The informed consent model, endorsed by WPATH, treats the client as the authority on their own gender.",
    "DSM-5 (2013) shifted the focus to distress; ICD-11 moved gender incongruence out of the mental disorders chapter."],
   "Under informed consent, the client is treated as the authority on their own gender."),
  (["Diagnostic changes don’t erase what clients have lived through or been warned about.",
    "Guardedness, rehearsed answers, or testing your knowledge may be self-protection.",
    "You don’t need to carry guilt for this history. You do need to understand it."],
   "But diagnostic manuals don’t erase institutional memory."),
 ],
 ("01", 2): [
  (["Gender identity is a person’s internal sense of their own gender. It isn’t chosen and can’t be seen from outside.",
    "Expression (clothing, voice, mannerisms) doesn’t reliably indicate identity.",
    "Don’t assess identity by how a client looks."],
   "do not assess a client’s gender identity based on how they look."),
  (["Orientation is who someone is attracted to. Identity is who they are.",
    "A trans woman attracted to women is a lesbian. A trans man attracted to men is gay.",
    "Questioning a transition because of attraction confuses the two."],
   "Gender identity describes who a person is."),
  (["Sex assigned at birth is what a doctor recorded about an infant’s body.",
    "When assigned sex and identity don’t align, the identity is what matters.",
    "Identity, orientation, and assigned sex are three separate pieces of information."],
   "When these two things do not align, the identity is what matters."),
 ],
 ("01", 3): [
  (["Gender exists on a spectrum: at either end, between, outside, fluid, or absent.",
    "Nonbinary is an umbrella term. Follow the client’s language.",
    "Culture-specific identities like Two-Spirit, hijra, and fa’afafine aren’t interchangeable with Western terms."],
   "your job is to follow their language, not to impose your own."),
  (["Nonbinary clients appear in every module, and their needs differ from binary trans clients’ in ways that matter.",
    "The table previews nonbinary-specific considerations module by module.",
    "Three themes recur: social illegibility, no clear destination, and a category much of the world doesn’t recognize."],
   "That awareness will serve your nonbinary clients better than any single section can."),
 ],
 ("01", 4): [
  (["Nonbinary and binary trans clients share a lot, and their clinical pictures still differ in kind.",
    "A binary trans woman moves toward a category the world has. A nonbinary person asks the world to recognize one it largely lacks."],
   "They are about kind."),
  (["Binary trans people are often seen incorrectly. Nonbinary people are often not seen at all.",
    "Forms, databases, restrooms, and records assume a binary. That erasure is a daily distal stressor.",
    "Anxiety may come from the constant labor of moving through a world with no place for them."],
   "The result is not misrecognition but erasure"),
  (["Many nonbinary clients have no binary “after” to arrive at.",
    "Exploring without a fixed endpoint isn’t being stuck or indecisive.",
    "Uncertainty about medical steps is separate from certainty about identity."],
   "They are doing the harder work of building a path that does not yet exist."),
  (["Nonbinary clients face invalidation from cisgender society and from inside trans communities.",
    "Feeling unwelcome in a trans group may reflect a structural problem.",
    "Avoid reassuring them the community is supportive. For nonbinary people, that support is inconsistent."],
   "recognize that this is a minority-within-a-minority stress"),
  (["Ask, use what the client tells you, and skip any debate about grammar.",
    "They/them users are misgendered constantly, mostly from inertia, and weigh each time whether to correct.",
    "If a client says “I understand if that’s hard for you,” decline the out."],
   "This calculus is clinical material."),
  (["Many nonbinary clients want care that fits neither the masculinizing nor the feminizing template.",
    "Partial medical transition is a complete path when it’s what the client wants.",
    "Letters for nonbinary clients may need extra specificity, and access barriers may be higher."],
   "has not stopped short. They have arrived."),
  (["Some nonbinary clients experience gender as fluid; others as entirely stable.",
    "Fluidity isn’t confusion. The client’s self-report is the authority.",
    "Support where the client is now, without anchoring treatment to a destination you’ve imagined."],
   "The clinician’s discomfort with fluidity is the clinician’s material, not the client’s."),
 ],
 ("01", 5): [
  (["The “born in the wrong body” script is one story among many.",
    "It became dominant partly because gatekeeping required clients to tell it.",
    "Measuring every client against it causes real clinical harm."],
   "treating it as the template against which all transgender experiences should be measured causes real clinical harm"),
  (["People come to understand their gender at every age.",
    "Some pursue extensive medical transition, some partial, some none.",
    "Dysphoria is common and not required. Euphoria matters too."],
   "There is no “too late.”"),
  (["Skepticism about late realization shows up in your questions and your pace.",
    "The client then has to manage your doubt on top of their own grief.",
    "Your role is to support self-understanding. Judging whether it’s “trans enough” falls outside it."],
   "This is not care. It is an additional burden."),
  (["Transition aligns external life with internal gender. It isn’t one event or a straight line.",
    "Social transition covers name, pronouns, presentation, and legal documents.",
    "For some people, social transition is the whole of it."],
   "For some people, social transition is the entirety of their transition, and it is complete in itself."),
  (["Medical transition is individual: hormones, some surgeries, all, or none.",
    "Don’t assume medical transition is why a trans client came to therapy.",
    "If surgery is clinically relevant, the client will tell you."],
   "do not assume medical transition is the goal."),
  (["Internal transition is self-understanding, self-acceptance, and identity consolidation.",
    "It runs on its own timeline and continues after external steps are “complete.”"],
   "Internal transition is frequently where the therapeutic work lives."),
 ],
 ("01", 6): [
  (["Most harm comes from unexamined assumptions, more than from bad intent.",
    "The table pairs eight common assumptions with what’s actually true.",
    "Recognizing yourself in one is useful information."],
   "It is information."),
  (["Gender-accepting clinicians have no hostility and use correct pronouns when they remember.",
    "Gender-affirming clinicians have done the preparation: knowledge, examined assumptions, an affirming environment.",
    "For clinical work, acceptance falls short."],
   "It is not good enough for clinical work."),
  (["You wouldn’t list eating disorders as a specialty because you accept people who have them.",
    "Clients who meet an unprepared clinician have their fears confirmed.",
    "The gap between intention and impact is invisible to the clinician on the wrong side of it."],
   "Acceptance is a starting point. It is not a destination. And it is not a qualification."),
  (["You don’t need to finish the course before seeing another trans client.",
    "Be honest about where you are on the continuum, and keep moving.",
    "Like couples or trauma work, this population requires specific knowledge."],
   "But you do need to be honest with yourself about where you are on that continuum, and you need to commit to continuing to move."),
 ],
 ("01", 7): [
  (["Precise, current language signals safety. Outdated language signals risk.",
    "Drop “preferred” from “preferred pronouns.” Share yours and ask theirs, with every client.",
    "Practice pronouns out loud. If you misgender someone, correct briefly and move on.",
    "Use the client’s current name in every record and communication."],
   "a brief correction respects the client. An extended apology centers you."),
  (["Current terms center the person’s identity over their medical history or body.",
    "Use “transgender” as an adjective, and “sex assigned at birth” in place of “biological sex.”",
    "Language changes. When you don’t know a term, ask. When one is outdated, update."],
   "When in doubt, choose the language that recognizes the person first."),
  (["The field has a distress bias. Gender euphoria is clinically significant.",
    "Euphoria often confirms and sustains identity, and it coexists with grief and stress.",
    "Ask about what’s going right, and stay with it."],
   "If you only have language for your client’s distress, you are missing half of their experience."),
 ],
 ("02", 1): [
  (["Affirming care is an ethical obligation under every major U.S. mental health code.",
    "On gender-diverse clients, the codes are directive.",
    "Knowing what they require is the baseline of ethical care."],
   "The codes of ethics that govern your license require it."),
  (["C.5 prohibits discrimination based on gender identity.",
    "C.2.a requires practicing within your competence and expanding it to serve the clients you’ll likely see.",
    "A.11.a and A.11.b: referral rests on competence. Personal values aren’t a basis."],
   "they are part of the general population you have already agreed to serve."),
  (["1.05 requires education about gender identity and expression.",
    "4.02’s word “facilitate” reaches discriminatory systems you know about and leave in place.",
    "6.04 makes advocacy for policy change a professional obligation."],
   "The language here—particularly “facilitate”—extends beyond the clinician’s own behavior."),
 ],
 ("02", 2): [
  (["The AAMFT code applies to work with the whole family system.",
    "Principle I means affirming the trans member’s identity instead of treating it as the family’s problem.",
    "Sections 1.1 and 3.1 prohibit discrimination and require maintained competence."],
   "which includes affirming the transgender member’s identity"),
  (["Principle E requires respect for differences based on gender identity.",
    "Standards for affirming care exist, so 2.01 asks whether you’ve engaged with them.",
    "The 2015 APA Guidelines are advisory and reflect the profession’s consensus."],
   "The question is whether the clinician has engaged with it."),
  (["All four codes agree: nondiscrimination is mandatory, competence is ongoing, referral is clinical, and responsibility includes systems.",
    "Seeing trans clients is part of general practice.",
    "Personal values that block affirming care describe a competence limit."],
   "This isn’t specialty work. It’s general practice."),
 ],
 ("02", 3): [
  (["The codes respond to a history of clinicians acting as gatekeepers.",
    "Clients had to match a rigid “correct” narrative to access care."],
   "Therapy became an audition."),
  (["DSM-III and DSM-IV classified the identity itself as a disorder.",
    "DSM-5 and ICD-11 moved away from that, and only recently.",
    "Your client may have spent years in a system that treated their therapist as a judge."],
   "The therapeutic relationship they form with you begins in the shadow of that history, whether or not either of you names it."),
  (["Conversion therapy has no evidence base and causes documented harm.",
    "It exists on a spectrum, and milder forms show up in well-meant work.",
    "The shared assumption is that the identity is a problem to interrogate."],
   "But conversion therapy exists on a spectrum, and some of its milder forms can appear in well-intentioned clinical work."),
  (["Client wariness is an adaptive response to recent history.",
    "Trust is earned. Transparency about your training and role is reparative."],
   "That wariness is not paranoia."),
 ],
 ("02", 4): [
  (["Gatekeeping and informed consent define the orientation of your work.",
    "Under gatekeeping, the clinician decides whether the client is “really” trans.",
    "It penalized honesty and rewarded compliance."],
   "It taught clients to perform rather than explore."),
  (["Under informed consent, the client is the expert on their identity and the clinician is a collaborator.",
    "Your role covers risks and benefits, capacity, and ongoing support.",
    "You don’t grant or deny permission."],
   "The client already knows."),
  (["For a letter request, your job is capacity, understanding, co-occurring conditions, and support.",
    "A letter is a clinical document, separate from a reward or an endorsement."],
   "This means a letter of support is a clinical document, not a reward."),
  (["Psychosis: stabilize first, then return to the request, without denying the identity.",
    "Urgency: ask whether the issue is the timeline or your expectations.",
    "Ambivalence is normal. Meet system requirements without adopting the gatekeeping stance."],
   "Informed consent does not require that the client move at your pace."),
 ],
 ("02", 5): [
  (["Affirming care is a clinical orientation applied to all your work.",
    "It requires clinical knowledge, ongoing self-examination, and an environment that signals safety."],
   "Affirming care requires four things, and all four are non-negotiable."),
  (["Your clinical expertise and the client’s lived expertise are both necessary.",
    "Affirming care keeps clinical judgment. Rubber-stamping requests is no care at all."],
   "The best clinical work happens when both forms of expertise are respected and working together."),
  (["Treating everyone “the same” usually means treating everyone as cisgender, heterosexual, white, able-bodied, and neurotypical.",
    "Context changes the clinical picture of common concerns.",
    "You already adapt to context for veterans or survivors of domestic violence."],
   "Context is not a departure from clinical rigor. It is clinical rigor."),
 ],
 ("02", 6): [
  (["You’re expected to know your limits and actively expand them.",
    "Transgender identification is estimated at 0.5% to 1.6% of U.S. adults, so general practice includes trans clients.",
    "Learning is continuous."],
   "competence is not a credential you earn once but a practice you maintain."),
  (["Consult when your general skill is enough and you want guidance on specifics.",
    "“I don’t know, and I’m going to find out” builds trust.",
    "Bring questions to consultation or research. A trans colleague isn’t your resource library."],
   "The former builds trust. The latter erodes it."),
  (["Refer when needs far exceed your competence and the situation is urgent or high-stakes.",
    "Referrals must be warm and clinically based.",
    "Reflexive referral burns out one colleague and keeps everyone else from learning."],
   None),
 ],
 ("02", 7): [
  (["Workplaces sometimes push against what the codes require.",
    "Your professional code supersedes your employer’s preferences.",
    "Document concerns, seek guidance, consult, and decide whether you can practice ethically there."],
   "your professional code of ethics supersedes your employer’s preferences."),
  (["Policies targeting trans people are chronic distal stressors in your client’s life.",
    "The codes ask you to recognize harm and advocate for well-being, without partisanship.",
    "Silence about harmful policies is abdication."],
   "It is abdication."),
  (["Competence is pursued continuously.",
    "Standards and evidence keep changing, so a single training doesn’t last.",
    "Know what you know, know what you don’t, and have a plan."],
   "Clients do not need a perfect clinician. They need an honest, competent, and growing one."),
  (["Listing competence you lack makes a trans client’s search longer and harder.",
    "Represent yourself accurately while you build competence.",
    "Learning from clients is normal. Making them the curriculum is the problem."],
   "There is no shame in being at the beginning. The shame is in pretending you are not."),
 ],
}


def kp_block(points):
    return '!!! keypoints "Key points"\n' + "\n".join(f"    - {p}" for p in points) + "\n"


def bold_in(screen, phrase):
    # first occurrence inside a normal paragraph (not a heading, callout, table, or key points)
    lines = screen.split("\n")
    for i, ln in enumerate(lines):
        if phrase in ln and not ln.startswith(("#", "    ", "|", "!!!")):
            lines[i] = ln.replace(phrase, f"**{phrase}**", 1)
            return "\n".join(lines)
    raise SystemExit(f"bold target not found: {phrase}")


root = Path(__file__).parent.parent / "content/modules"
for (m, n), items in KP.items():
    p = root / m / f"lesson-{n}.md"
    screens = split_screens(p.read_text(encoding="utf-8"))
    if len(screens) != len(items):
        raise SystemExit(f"{m}/{n}: {len(screens)} screens, {len(items)} key point sets")
    out = []
    for s, (points, phrase) in zip(screens, items):
        if phrase:
            s = bold_in(s, phrase)
        first = s.split("\n", 1)
        if first[0].startswith("#"):
            s = first[0] + "\n\n" + kp_block(points) + "\n" + first[1].lstrip("\n")
        else:
            s = kp_block(points) + "\n" + s
        out.append(s.rstrip() + "\n")
    p.write_text("\n".join(out), encoding="utf-8")
    print(f"{m}/{n}: {len(out)} screens")
