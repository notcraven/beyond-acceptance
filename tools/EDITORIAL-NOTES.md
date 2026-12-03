# Editorial notes from the conversion

## Course framing

The material is published only as this course. Book framing has been replaced throughout Module 1, the Part One introduction, the Before We Begin page, and the glossary:

- "this book" → "this course"; "Chapter N" → "Module N"; "this chapter" → "this module"
- "Author's Note" → "Before We Begin" (page title and nav); "as a reader" → "as a learner"
- Origin story: the guide "had outgrown a practice resource. It was the skeleton of a full course. This is that course."
- Closing line: "Now turn the page" → "Let's begin"
- Kept as written: references to DSM and ICD chapters, the SOC-8's chapters, and the textbook chapter missing from graduate training

`tools/import_chapter.py` applies the mechanical swaps to new modules and lists lines that need a human decision.

## Chapter cross-references

Several cross-references in the manuscript follow an earlier chapter order. The pattern is consistent:

| Old number | Current chapter |
| --- | --- |
| 7 | 8 Grief, Loss, and the Meaning of Time |
| 8 | 9 Intersectionality in Practice |
| 9 | 10 Family Systems and Relationship Work |
| 12 | 14 Adapting What You Already Know |
| 13 | 15 When You Mess Up |
| 14 | 16 The Diagnostic and Political Landscape |
| 17 | 19 The Body as Canvas |
| 18 | 20 Creative Expression and Identity Work |
| 19 | 21 Digital Identity and Online Spaces |
| 20 | 22 Gaming and Interactive Media |

Not every chapter uses the old numbers (the Chapter 1 nonbinary table already uses current numbers), so each module needs a manual check rather than a blanket find-and-replace.

### Fixed in Module 1

- Lesson 1: conversion therapy "Chapter 14" → 16
- Lesson 4: embodiment practices "Chapter 17" → 19
- Lesson 5: grief "Chapter 7" → 8; family "Chapter 9" → 10; hormones "Chapter 5" → "Chapters 4 and 5"
- Lesson 6: mistakes "Chapter 13" → 15

### Fixed in Module 2

- Lesson 1: advocacy "Chapter 15" → Module 17
- Lesson 3: diagnostic landscape and conversion therapy "Chapter 14" → Module 16 (two places)
- Lesson 7: advocacy "Chapter 15" → Module 17 (two places); "the ethics chapter" → "the ethics module"
- Lesson 1: ACA citation updated from the 2005 numbering ("A.11.b: Inability to Assist Clients") to the 2014 code: A.11.a, Competence Within Termination and Referral, and A.11.b, Values Within Termination and Referral

### Fixed in Module 3

- Lesson 3.6: “Chapter 13 explores this distinction in greater depth” → Module 12 (Sexuality, Intimacy, and the Body), which holds the curiosity-versus-voyeurism discussion. **Please confirm.** Module 7 also covers “treating the client as an educator,” and Module 15 touches on questions that cross into voyeurism.
- Appendix C, Domain 5 item: “(see Chapter 12)” for adapting modalities → Module 14.
- Appendix C, Domain 9 intro: “(see Chapter 15)” for advocacy → Module 17.

### Fixed in the glossary

All chapter references remapped with the table above.

### Seen in later chapters, not yet fixed

- Chapter 5 points to "Chapter 9" for family systems (should be 10)
- Chapter 11 points to "Chapter 9" for relationships (should be 10)
- Chapters 16 and 17 point to "Chapter 16" for clinician self-care (should be 18)

## Other manuscript items

- Before We Begin (formerly the Author's Note): "The Contract Between Us" appeared twice (plain and bold). The site keeps the bold version.
- Chapter 1: the nonbinary pull quote appeared twice. The site keeps the one closing Lesson 1.4.
- Chapter 9 is marked DRAFT in the manuscript.
- Chapter 1 cites intersex variation at about 1.7% (Blackless et al., 2000). That figure is widely cited and also contested; Sax (2002) argues for a far lower figure under a narrower definition. Worth a qualifying clause for a clinical audience.
- Glossary: "Ballroom culture" was filed after "Bottom surgery". The site sorts alphabetically.
- Module 2, Lesson 1: the text credits the 2017 NASW revision with naming gender identity and expression in standard 1.05. The 2017 revision is best known for retitling 1.05 ("Cultural Awareness and Social Diversity"); the 2021 revision restored "Cultural Competence." Worth confirming which revision added the gender identity language before citing a year.
- Module 2, Lesson 3: the gatekeeping-era paragraph cites Coleman et al. (2022), the SOC-8, for the early Standards of Care. A citation to an early SOC edition would fit better.

## Chunking for accessibility (Modules 1–2 and Before We Begin)

Wording is unchanged. Structure changed in these ways:

- Paragraphs over 90 words were split at sentence boundaries (three splits that broke a deliberate sentence pair were rejoined).
- Subheads added to long sections. Module 1: "From diagnosis to disorder," "Gatekeepers and the performed narrative," "Conversion therapy, overt and subtle," "Repairing trust," "What your client carries into the room" (Lesson 1.1); "Many paths, all real," "The clinical cost" (1.5); "Acceptance is not a qualification," "Moving along the continuum" (1.6).
- Lists already present in sentences became bullets: gatekeeping criteria (1.1), the "correct" narrative (2.3), the clinician's job with a letter request (2.4), practical steps in an institutional conflict (2.7), and the four points the codes share (2.2, numbered).
- Bold lead-ins: code section labels (2.1, 2.2), the three "What about…" cases (2.4), and the three referral principles (2.6).
- One key sentence bolded per section, and a key points block added at the top of every section.
- Lessons 1.4 and 2.2 had no level-two headings, so their headings were promoted one level for correct heading order.

## Doc sync, December 3, 2026

Edits to the Author's Note, Part One introduction, Chapter 1, and Chapter 2 were carried into the site (430 automatic edits plus 7 by hand). Choices made along the way:

- The doc now keeps the plain copy of "The Contract Between Us." The site keeps its bold lead-in formatting with the new wording.
- Your rewrite "The result is erasure rather than misrecognition" replaced a sentence the site had bolded; the new wording is bolded.
- Two callouts I had rebuilt by hand (the DMV script in 1.4 and "Making room for euphoria" in 1.7) now use your punctuation again.
- In Lesson 2.2, the codes' four shared points stay a numbered list without "First," "Second," "Third," or "And," matching your removal of those words.
- Still differing from the doc on purpose: course framing ("this course," "Module"), corrected module numbers (the doc still uses the older chapter numbers in several cross-references), the ACA A.11 citation, subheads, key points, and bold sentences.
- The nonbinary pull quote still appears twice in the doc (end of the spectrum section and end of the nonbinary section). The site shows it once, at the end of Lesson 1.4.

## Saved for a future module

The headshot story (cut from Before We Begin) now appears in Lesson 1.6 as its own section, “What affirming care looks like,” between “Acceptance is not a qualification” and “Moving along the continuum.” It uses the full Google Doc wording, a subhead and key points were added, and the sentence “She asked one precise, curious, affirming question…” is bolded. The sync tool now looks for Author's Note edits in Lesson 1.6 too.

## Module 3 and the practice audit, December 3, 2026

Built from Chapter 3 and Appendix C. Choices made along the way:

- **Opening case:** the italic first-person vignette became the module's opening case, split into five paragraphs at the doc's breaks. Your inverse italics on “something” and “not” are kept as emphasis.
- **Lessons:** seven, one per audit domain plus the first session and “I treat everyone the same.” Lesson 3.1 opens with a new subhead, “Before the first session,” over the chapter's introduction. Lesson 3.3 has a new subhead, “When the concern is turning clients away,” above that callout; Restrooms sits under it as a smaller heading.
- **Formatting only:** the four front desk training topics have bold lead-ins; the three “A cisgender client’s…” comparisons in Lesson 3.7 are bullets; the trainer script is a numbered list. The callout titles stuck to the first word of their text in the export (“DesignIf,” “LanguageYou”) were separated.
- **Typo fixed:** “The’are grieving a parent” → “They’re grieving a parent” in Lesson 3.6. The doc still has the typo.
- **Straight apostrophes:** 30 in the chapter text were curled to match Modules 1 and 2.
- **Links:** “Appendix C” in Lesson 3.1 and on the audit step links to the new practice audit page.
- **Checklist:** the chapter's condensed checklist (27 items, six areas) is an interactive step, “Your practice audit,” between Lesson 3.7 and the practice scenarios. It uses the four statuses from Appendix C, keeps a tally per area, and adds three priority fields.
- **Appendix C** is a standalone page, practice-audit.html, linked from Module 3 and the home page. Every item, intro, and band uses your wording. Cuts for the interactive version: “At the end of each domain, tally your results and transfer them to the summary scoring table at the end of the checklist.” and “Transfer your domain tallies to the table below.” (the page tallies automatically). Changed: “the fact that you are holding this document” → “the fact that you are working through this audit.” The page highlights the interpretation band that matches the In Place count once any item is answered.
- **No references file:** Chapter 3 has no in-text citations.
- **Doc sync:** two Module 2 edits from the doc were applied (“neurotypical, because” and “aren’t” in Lesson 2.5). The sync tool now covers Chapter 3 and Appendix C.
