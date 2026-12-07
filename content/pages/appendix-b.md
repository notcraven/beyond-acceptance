*Affirming Fields, Implementation Notes, and EHR Guidance*

## How to Use This Template

This appendix provides a field-by-field template for building (or retrofitting) an intake form that communicates competence from the very first interaction. It is not a form you photocopy and hand to clients. It is a guide to the information you need to collect, why each field matters, and how to implement these fields in the electronic health record (EHR) systems most clinicians actually use.

An intake form is never just an administrative document. It is the first clinical communication between you and your client. For transgender and nonbinary clients, every field on that form either signals safety or signals risk. A form that asks only for “gender: M/F” tells a nonbinary client something about the clinician behind it. A form that asks for a chosen name alongside a legal name tells them something different. Neither form is neutral. Both are communicating.

The fields below are organized into sections that mirror a typical intake workflow. Each section includes the recommended fields, the clinical rationale for including them, common implementation challenges, and specific guidance for building these fields in your EHR. At the end of the appendix, you will find a quick-reference table summarizing the full field set, and a section on EHR-specific implementation notes for the platforms most commonly used in outpatient mental health settings.

!!! note "Clinical Note"
    This template is designed for adult outpatient mental health settings. Clinicians working with adolescents should adapt fields for developmental appropriateness and consider legal requirements around parental consent, information sharing, and documentation that vary by jurisdiction. Clinicians in inpatient, group practice, or institutional settings may need to coordinate with billing departments and administrators to implement some of these changes. Start where you have control and advocate where you do not.

## Section 1: Name, Pronouns, and Identity

This section replaces the standard demographic block on most intake forms. The goal is to collect the information you need for clinical work, billing, and legal documentation while centering the client’s actual identity rather than treating it as an afterthought or a footnote to their legal records.

### Recommended Fields

Name you’d like me to use
{: .intake-field }

This is the primary name field. It should appear first, before the legal name. The ordering matters. When the legal name comes first, it communicates that the legal identity is the “real” one and everything else is an accommodation. When the name the client actually uses comes first, it communicates that you are organizing your understanding of this person around who they are, not what their documents say.

Legal name (if different from above)
{: .intake-field }

Marked explicitly as conditional. Many clients’ chosen name and legal name are the same. For those whose names differ, the parenthetical framing tells them you understand this is an administrative necessity, not a statement about which name is more real. This field exists for insurance billing, coordination of care with medical providers, and legal documentation. It should never be used in session, in the waiting room, or in communications the client has not explicitly authorized.

Pronouns
{: .intake-field }

An open text field, not a dropdown. Dropdowns communicate a closed set of options, and pronouns are not a closed set. Some clients use he/him. Some use she/her. Some use they/them. Some use neopronouns like ze/zir or xe/xem. Some use multiple sets and either rotate or use them in different contexts. Some use no pronouns at all and prefer their name only. An open text field accommodates all of these without forcing the client to select from a list that may not include them.

!!! caution "Caution"
    If your EHR system only supports dropdown fields for pronouns, build the most inclusive dropdown you can and add an “Other (please specify)” option with a free-text companion field. A limited dropdown with an escape hatch is better than a binary choice. But advocate with your vendor for open text support. The technology exists. The barrier is almost always organizational will, not technical capacity.

Gender identity
{: .intake-field }

Open text field. Not a dropdown, not a checkbox list. The clinical rationale here mirrors the pronoun field: gender identity is not a closed set of categories. While many clients will write “man,” “woman,” “nonbinary,” or “transgender,” others will write “genderqueer,” “two-spirit,” “genderfluid,” “agender,” “demiboy,” or something else entirely. The field should invite specificity without constraining it.

If you do use a checkbox or dropdown approach, include at minimum: Man, Woman, Transgender man, Transgender woman, Nonbinary, Genderqueer/genderfluid, Another identity (please describe), and Prefer not to say. Never use “Other.” The word “other” communicates that you have a list of real genders and then a catch-all category for everyone who doesn’t fit. “Another identity” communicates that the list is incomplete and you know it.

Sex assigned at birth
{: .intake-field }

This field is clinically relevant for medical coordination, medication considerations, and understanding the client’s relationship to their body. It is not a substitute for gender identity and should never be treated as one. Options: Male, Female, Intersex, Prefer not to say. The “prefer not to say” option matters. Some clients experience being asked about their sex assigned at birth as invasive, particularly early in a clinical relationship. Allowing them to defer communicates that you will not force disclosures they are not ready to make.

Include a brief explanatory note on the form itself: *This information helps us coordinate care with medical providers and understand your full health picture. It will not be used in place of your gender identity.* This one sentence prevents the most common misunderstanding: that you are asking for their “real” gender.

Sexual orientation (optional)
{: .intake-field }

Mark this field as optional and open text. Sexual orientation is clinically relevant for many presenting concerns but is not information every client wants to disclose on a written form before they have met you. Making it optional respects the client’s right to decide when and how to share this information.

Some clients’ orientation is straightforward and stable; others are actively navigating shifts in attraction that may be related to their gender journey. An open text field allows for “questioning,” “it’s complicated,” or a simple “I’d rather discuss this in session.”

## Section 2: Contact Preferences and Safety

For many cisgender clients, the contact section of an intake form is administrative. For transgender and nonbinary clients, it can be a safety issue. A voicemail left using a name the client has not disclosed to their family, a letter sent to a shared address, an insurance explanation of benefits that arrives before the client is ready to have a conversation. These are not hypothetical risks. They are things that happen to real clients and sometimes result in loss of housing, loss of family relationships, or physical danger.

### Recommended Fields

Preferred method of contact
{: .intake-field }

- Phone call
- Text message
- Email
- Secure patient portal

Is it safe to leave a voicemail at this number?
{: .intake-field }

- Yes
- No
- Yes, but please use the following name only: <span class="blank"><span class="vh">(blank to fill in)</span></span>

Is it safe to send mail to your home address?
{: .intake-field }

- Yes
- No
- Please use the following alternate address: <span class="blank"><span class="vh">(blank to fill in)</span></span>

Is there anything I should know about contacting you safely?
{: .intake-field }

The open-ended safety question at the end is essential. It catches situations that your specific checkboxes cannot anticipate. A client may need you to know that their partner monitors their email. A client may need you to know that they share a phone with a family member on certain days. A client may need you to know that they are safe to contact freely, and that your asking, all by itself, told them something about how carefully you are thinking about their world.

!!! note "Clinical Note"
    Review the contact safety section with the client verbally at the first session, even if they have already filled it out on the form. Circumstances change. A client who was safely living alone when they completed the intake form may have a family member visiting next week. Building the habit of checking in about communication safety normalizes it as part of ongoing care rather than a one-time administrative task.

## Section 3: Relationship and Social Context

Standard intake forms ask about marital status and household composition. For transgender and nonbinary clients, these fields need adaptation to capture the social realities that shape their mental health, including chosen family structures, the degree to which they are out in different areas of their life, and the support systems (or lack thereof) that surround them.

### Recommended Fields

Relationship status
{: .intake-field }

Open text or an expanded set of options that includes: Single, In a relationship, Partnered, Married, Divorced, Widowed, It’s complicated, Prefer not to say. Avoid limiting this to legal marital statuses. Many transgender clients are in partnerships that may not be legally recognized, may have changed legal status as a result of transition, or may involve dynamics that “married” or “single” does not capture.

Who do you consider your primary support system?
{: .intake-field }

Open text. This question replaces or supplements the standard “emergency contact” section by centering the client’s own understanding of who supports them. For many transgender clients, their primary support system is chosen family (friends, partners, community members) rather than biological family. A question that assumes family-of-origin support misses clients whose most important relationships exist outside traditional kinship structures.

Are you open about your gender identity in the following areas?
{: .intake-field }

| Area of Life | Yes | No | Partially | Not Applicable |
| --- | --- | --- | --- | --- |
| At home / with family |   |   |   |   |
| At work / school |   |   |   |   |
| With friends |   |   |   |   |
| In your community |   |   |   |   |
| With medical providers |   |   |   |   |
| Online |   |   |   |   |

This disclosure grid does critical clinical work in a compact space. It tells you where the client is navigating concealment stress, where they have social support, and where the gaps are. A client who is out everywhere except at work is carrying a different clinical burden than a client who is out nowhere except online. You need this information to conceptualize accurately, and most intake forms do not ask for it.

Note the inclusion of “online.” For many clients, particularly those early in their process or in unsupportive environments, online spaces are where their gender identity is most fully realized. Excluding digital life from this assessment misses a significant source of both support and stress (see Module 21).

## Section 4: Medical and Transition-Related History

This section gathers the medical information you need to provide competent clinical care without turning the intake form into an interrogation. The principle is straightforward: collect what is clinically relevant, make it clear why you are asking, and give the client control over how much they share on paper versus in session.

!!! caution "Caution"
    Do not ask for a comprehensive surgical history on a written intake form. This is the single most common mistake clinicians make when trying to build “trans-inclusive” paperwork. A detailed inventory of what a client has or has not done to their body, presented as a checklist on a form they may be filling out in a waiting room, communicates voyeurism rather than clinical competence. You will learn about your client’s medical history over time, in session, in conversation. The intake form’s job is to establish the basics so you can provide safe care from day one.

### Recommended Fields

Are you currently receiving gender-affirming medical care? (hormones, surgical care, etc.)
{: .intake-field }

- Yes (please describe briefly): <span class="blank"><span class="vh">(blank to fill in)</span></span>
- No
- I am seeking gender-affirming care
- Prefer to discuss in session

Do you have a primary care provider who is aware of your gender identity?
{: .intake-field }

- Yes
- No
- I am looking for one

Are there any medications you are currently taking that I should be aware of?
{: .intake-field }

Note that this is a general medication question, not a question specifically about hormone therapy. It normalizes gender-affirming medications as part of a client’s overall health picture rather than singling them out as a special category. A client on testosterone will list it here alongside their antidepressant and their allergy medication. That is exactly how it should be treated.

Is there anything about your body or physical health that you’d like me to understand as we begin working together?
{: .intake-field }

This open-ended question is the most important field in this section. It gives the client an invitation to share what they want you to know about their physical experience without dictating what that should be. One client will write about chronic pain from binding.

Another will write about the joy of starting hormones. Another will leave it blank and bring it up in week four when they are ready. All of these responses are clinically useful information, including the blank one, which tells you the client needs more trust before they discuss their body.

## Section 5: Mental Health History and Presenting Concerns

The mental health history section of your intake form likely does not need a complete overhaul for transgender and nonbinary clients. What it needs is one or two additional fields that acknowledge the specific stressors this population carries, and careful attention to framing that does not pathologize gender identity itself.

### Standard Fields to Retain

Your existing fields for previous therapy experience, psychiatric history, current symptoms, substance use, and trauma history should remain as they are. These are clinically necessary regardless of the client’s gender identity. The adaptations below supplement, rather than replace, your standard mental health intake.

### Additional Recommended Fields

Have you previously worked with a therapist on gender-related concerns?
{: .intake-field }

- Yes
- No
- I have tried but did not find it helpful

The third option matters. Many transgender clients have had negative experiences with mental health professionals: ranging from subtle pathologizing to explicit gatekeeping to conversion therapy. A client who checks “I have tried but did not find it helpful” is giving you critical information about what they expect from you and what they need you to do differently. Follow up in session.

Are any of the following currently affecting your well-being? (Check all that apply)
{: .intake-field }

- Stress related to being transgender or nonbinary in my current environment
- Anxiety about safety or acceptance
- Grief or loss related to my gender journey
- Challenges in relationships related to my identity
- Difficulty accessing gender-affirming care
- Stress related to the current political environment
- Body-related distress
- None of the above (my concerns are not primarily gender-related)

This checklist does two things simultaneously. First, it gives the client a way to name gender-related stressors without having to generate the language from scratch: some of these items name experiences clients have not previously had validated as legitimate clinical concerns.

Second, the final option (“my concerns are not primarily gender-related”) tells the client that you will not assume everything about their mental health is about being transgender. Both signals matter. The client who checks five boxes and the client who checks only the last one are both telling you exactly what they need.

!!! note "Clinical Note"
    The inclusion of “stress related to the current political environment” reflects a clinical reality, not a political statement. Research consistently demonstrates that anti-transgender legislation and political rhetoric function as chronic distal stressors with measurable mental health impacts. A clinician who does not screen for this is missing a significant contributor to their client’s presenting concerns. See Module 6 for a full treatment of the minority stress framework and its clinical applications.

## Section 6: Goals and Expectations

Most intake forms include some version of “What brings you to therapy?” and “What are your goals?” These fields need minimal adaptation. What they need is one additional question that addresses an expectation many transgender clients carry into the therapy room based on the historical role mental health professionals have played as gatekeepers.

### Recommended Fields

What brings you to therapy at this time?
{: .intake-field }

What would you most like to get out of our work together?
{: .intake-field }

Is there anything you want me to know about what you are hoping for (or concerned about) in starting therapy?
{: .intake-field }

The third question is the adaptation. It gives the client space to name fears, expectations, or past experiences that might shape how they engage with you. A client might write: “I’m afraid you’ll try to talk me out of transitioning.” Another might write: “I’ve been told I need a therapist’s letter and I’m worried this will be gatekeeping.”

Another might write: “I just want to talk about my anxiety. I’m tired of every therapist making everything about gender.” Each of these responses is a gift. They tell you what the client needs you to be before you have even met.

## EHR Implementation Guide

The fields above are clinically sound. The challenge is getting them into the software systems that run your practice. Every EHR handles custom fields differently, and most were not designed with transgender and nonbinary clients in mind. What follows is practical guidance for the platforms most commonly used in outpatient mental health settings, along with general strategies that apply regardless of your specific system.

### General Principles

Before diving into platform-specific guidance, three principles apply across all systems.

**Separate the clinical record from the billing record.** Most EHR systems maintain a client-facing clinical record and a back-end billing record. The legal name and sex assigned at birth (as required by insurance) should live in the billing fields. The name the client uses, their pronouns, and their gender identity should live in the clinical fields and should be what appears on session notes, appointment reminders, client-facing communications, and anything the client sees.

This separation is technically possible in every major EHR: it is standard practice for clients who use a name different from their legal name for any reason, not just gender-related ones.

**Custom fields are your friend.** If your EHR’s built-in demographic fields do not support the information you need to collect, most systems allow you to create custom intake fields that appear on your intake forms, are stored in the client record, and are visible to you in session. Use them. A custom field for pronouns is better than no field for pronouns, even if it does not auto-populate into every system template.

**Document your workarounds.** If your EHR forces compromises (a binary-only gender field that you cannot change, a “preferred name” field that does not appear on appointment reminders), document what you have done and why, and communicate the limitations to your client. Transparency about system constraints builds trust. Pretending the constraints don’t exist erodes it.

!!! caution "Caution"
    Do not store a client’s transgender status or transition history in a “notes” or “alert” field that pops up when any staff member opens the chart. These alert fields are designed for allergy warnings and safety information. Using them to flag a client’s gender identity (however well-intentioned) treats that identity as a warning rather than a fact. It also exposes the client’s transgender status to every person in your practice who opens their file, including billing staff, front desk personnel, and any clinician who covers for you.

### Platform-Specific Guidance

The following notes reflect the capabilities of major EHR systems as of December 2026. Software updates frequently; verify current capabilities with your vendor. If your specific platform is not listed here, the general principles above will guide your implementation, and your vendor’s support team can help you identify equivalent features.

#### SimplePractice

SimplePractice supports custom intake forms through its Client Portal. You can build a fully customized intake questionnaire with open text fields, checkboxes, and dropdown menus that clients complete before their first session. The client profile’s “What name do they go by?” field holds the name the client uses, and SimplePractice puts that name in place of the legal first name in reminders and emails; superbills and insurance claims keep the legal name. The profile also includes a free-text Gender Identity field, which you can add to the Client Portal demographics form so clients describe their gender identity and pronouns in their own words.

*Limitation:* The Gender Identity field holds gender identity and pronouns in a single entry of up to 140 characters, and the separate Sex field is the one insurance billing uses. If you want pronouns in a field of their own, add a custom question to your intake questionnaire. Tell your client where each answer will appear so a sex marker on a billing document doesn’t arrive as a surprise.

#### TherapyNotes

TherapyNotes allows custom intake forms with a range of field types. The Patient Info tab has a Preferred Name field; when it’s filled in, TherapyNotes shows that name first throughout the system, with the legal first name in parentheses, and uses it in appointment reminders and the client portal. Claims keep the legal name. The tab also has a Pronouns field, displayed beside the client’s name on the chart, and separate fields for Birth Sex, Gender Identity, and Sexual Orientation. Custom intake questions can supplement them.

*Limitation:* Some auto-generated documents may still use the legal name. Check each automated communication your system sends and adjust templates where possible. Where adjustment is not possible, inform your client so a reminder using their legal name does not arrive unexpectedly.

#### Jane App

Jane App offers extensive form customization and has made deliberate efforts to support inclusive demographic collection. The platform supports separate “Preferred Name” and “Legal Name” fields, with the preferred name displaying on the schedule and in most client-facing communications. Pronouns have their own field, which clients can fill in when they create their online profile; Jane shows them beside the client’s name on the profile, at the top of the chart, and in the appointment panel. Financial documents such as receipts, invoices, and insurance forms keep the legal name.

*Strength:* Jane’s form builder is among the most flexible in the outpatient mental health space. The disclosure grid described in Section 3 above can be built as a custom intake section with minimal workaround.

#### Epic and Other Large Systems

If you work within a larger health system using Epic, Cerner, or a similar enterprise EHR, your ability to customize intake forms is likely constrained by institutional policy. Most enterprise systems added Sexual Orientation and Gender Identity (SOGI) fields when federal EHR certification required them. The HTI-5 final rule, published in 2026, removed sexual orientation, gender identity, name to use, and pronouns from the data elements certified systems must support, so these fields are now optional for vendors and institutions.

These fields typically include expanded gender identity options and a “preferred name” or “name to use” field. Advocate within your institution for SOGI fields to stay active, or to be activated if they are not already, and for the “name to use” field to be displayed prominently in the chart header.

*Strategy for institutional settings:* You cannot always change the system, but you can supplement it. Use a paper or digital pre-session questionnaire that collects the information your EHR cannot, and store the responses in a clinical note. This is not ideal (information buried in notes is harder to reference than information in structured fields), but it ensures you have what you need for competent care while advocating for system-level change.

## The Front Desk Conversation

Your intake form is only as good as the people who interact with clients before you do. If your intake form asks for pronouns but your front desk staff call every client “ma’am” or “sir” based on their appearance, the form is performative. If your EHR displays the client’s chosen name but the receptionist reads the legal name off the insurance card in a full waiting room, the technology is meaningless.

Implementing an affirming intake form requires a brief conversation with everyone in your practice who touches client records or interacts with clients before they reach your office. That conversation should cover three things: the chosen name is the name you use, always; pronouns are in the chart and should be respected; if you are unsure about something, ask the client directly and privately rather than guessing. This is not sensitivity training. It is a procedural briefing about how your practice handles client information. Frame it that way and it lands better.

!!! script "Sample Script for Front Desk Briefing"
    “We’ve updated our intake forms to collect a few additional pieces of information: specifically, the name clients want us to use, their pronouns, and their gender identity. Going forward, the name in the ‘preferred name’ field is the name we use in all client interactions, in the waiting room, on the phone, in appointment reminders. If the chart shows pronouns, use them. If you’re unsure, it’s always fine to ask: ‘What name would you like me to use?’ and ‘What pronouns do you use?’ These are professional questions, the same as confirming a phone number or date of birth.”

## Quick-Reference: Complete Field Summary

The following table summarizes every recommended intake field, organized by section, with the field type and a brief note on clinical purpose. Use this as a checklist when building or auditing your intake form.

| Section | Field | Type | Clinical Purpose |
| --- | --- | --- | --- |
| Identity | Name you’d like me to use | Open text | Primary identifier; appears first |
| Identity | Legal name (if different) | Open text | Billing/insurance; conditional |
| Identity | Pronouns | Open text | Avoid dropdown; accommodate all sets |
| Identity | Gender identity | Open text | Client’s own language; not constrained |
| Identity | Sex assigned at birth | Select + decline | Medical coordination; not identity |
| Identity | Sexual orientation | Open text (optional) | Clinically relevant; client-controlled timing |
| Contact | Preferred contact method | Checkbox | Client preference; safety informed |
| Contact | Voicemail safety | Checkbox + text | Prevents inadvertent outing |
| Contact | Mail safety | Checkbox + text | Prevents inadvertent outing |
| Contact | Open-ended safety note | Open text | Catches unanticipated situations |
| Social | Relationship status | Open text / expanded select | Inclusive of diverse structures |
| Social | Primary support system | Open text | Centers chosen family |
| Social | Disclosure grid | Matrix | Maps concealment stress and support |
| Medical | Current gender-affirming care | Checkbox + text | Baseline medical picture |
| Medical | Aware PCP | Checkbox | Coordination of care readiness |
| Medical | Current medications | Open text | General; normalizes GAHT |
| Medical | Body/health open question | Open text | Client-directed; builds trust |
| Mental Health | Previous gender-related therapy | Checkbox | Identifies past experience/harm |
| Mental Health | Current gender-related stressors | Checklist | Screens minority stress domains |
| Goals | What brings you to therapy | Open text | Standard; retain as-is |
| Goals | Therapy goals | Open text | Standard; retain as-is |
| Goals | Hopes and concerns about therapy | Open text | Surfaces gatekeeping fears |

## A Note on Form Language

The language of your intake form communicates as much as its content. Two principles should guide every word on the page.

**Ask for what you need, and explain why you need it.** Clients are more willing to share sensitive information when they understand its purpose. Brief parenthetical explanations, such as “(This helps us coordinate care with your medical providers)” or “(This information is used only for insurance billing),” take up minimal space and significantly increase client trust and form completion.

**Use the language of invitation, not extraction.** “Is there anything you’d like me to know” is an invitation. “Describe your transition history” is an extraction. The difference is not just tone; it is a clinical stance. An invitation communicates that the client controls the pace and scope of disclosure.

An extraction communicates that you have decided what information you need and the client’s job is to provide it. Across every section of this template, the open-ended questions are invitations. They are there because the most important clinical information is often what the client chooses to tell you, not what you thought to ask.

!!! important "Closing Reflection"
    An intake form is a promise. It tells the client what kind of clinician you are before you have said a single word. A form that asks their name (their real name) first, that checks whether it is safe to contact them, that gives them room to say what matters on their own terms, that treats their body as their business and their identity as their authority: that form is doing clinical work before the first session begins.Build it once. Update it as you learn. And remember that the best intake form in the world is only the beginning. What matters most is what you do with the information your client trusts you with.
