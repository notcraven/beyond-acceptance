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

### Fixed in Module 4

None needed. Chapter 4 and the Part Two introduction refer only to Chapters 4–7, which keep their numbers.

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

## Module 4 and the Part Two introduction, December 4, 2026

Built from the PART TWO section and Chapter 4, using the doc as of December 4 (it includes your new Chapter 4 edits: contractions, and parentheses or colons in place of dashes). Choices made along the way:

- **Part Two introduction** (`content/pages/part-2.md`): the “*Chapters 4–7*” line is dropped; the page kicker already says “Modules 4–7.” Course framing: “These four chapters” → modules, “This is the chapter that” → module, “three chapters of” → modules (twice), “The chapters in Part Two” → modules, and “who has read Parts One and Two” → “who has completed Parts One and Two.”
- **Opening case:** the Rosa and Kiley vignette, split into six paragraphs at the doc’s breaks.
- **Lessons:** seven. 4.1 literacy and informed consent; 4.2 testosterone; 4.3 estrogen and the second puberty; 4.4 surgery; 4.5 fertility and letters of support; 4.6 supporting medical decisions; 4.7 access, coordination, and what not to say.
- **Headings:** in 4.4, “Transmasculine Surgeries,” “Transfeminine Surgeries,” and “What You Should Never Do” became smaller headings so both procedure tables share one screen. One added subhead: “During and After Recovery” in 4.4, where the preparation and recovery section ran past 450 words.
- **Formatting only:** bold lead-ins on the parallel items in 4.2 (what testosterone doesn’t do), 4.3 (what estrogen doesn’t do), 4.4 (never do), 4.5 (a few things to notice), 4.6 (after medical transition), and 4.7 (how to coordinate). Lists written as sentences became bullets: when letters are needed and what a letter should include (4.5), emotions before an intervention and themes during transition (4.6), and when coordination is appropriate (4.7).
- **Sample letter:** the export flattened it into one line. It now has its line breaks back (letterhead, recipient block, paragraphs, signature) in a new “Sample letter” callout style. Wording unchanged.
- **Gatekeeping vignette (4.1):** shown in a new “case” style (body font, italic, purple rule) instead of the large display-font quote style. Module 3’s two client-journey vignettes in Lesson 3.7 now use the same case style (switched December 4 at your request; Bangers was hard to read at paragraph length).
- **Hormone timeline tables (4.2, 4.3):** on phones, each value now carries its column name (“Onset,” “Full Effect,” “Clinical Notes”), since the header row is hidden there. This applies to any table with three or more columns.
- **Escapes:** stray backslashes in the “What not to say” table were removed.
- **Straight apostrophes** in your new edits were curled to match the rest of the site.
- **Wrap-up:** the closing holds Moving Forward, the Chapter Summary paragraph, and the closing pull quote (“in this chapter” → module). Chapter 4 has no pointer to Chapter 5, so the wrap-up doesn’t either.
- **Part Two color:** purple #7B4AE2 behind dark text is 3.44:1, below AA. Numbered chips (reflection letters, the current lesson number, home-page module numbers) now use light purple #B59CFF in Part Two.

### References to check in Chapter 4

- **Pfaff (2022)**, “Post-surgical depression…,” *Transgender Health, 7*(4): I couldn’t find this article, and its DOI (10.1089/trgh.2021.0055) doesn’t resolve to it. It supports the sentence about post-surgical depression in Lesson 4.4. Please confirm the source or replace it.
- **Morrison et al.**: fixed December 4, 2026, in the doc and on the site (2016, *Plastic and Reconstructive Surgery, 137*(6), 1759–1770; authors corrected to Gast and Cederna). The issue and pages were re-suggested in the doc after the first suggestion lost them.
- **Rachlin (2018)**: the second edition of *Trans Bodies, Trans Selves* is 2022, subtitled *A Resource by and for Transgender Communities*. The year, subtitle, and page range need checking.
- **Ashley (2019)** is cited for coining “gender euphoria.” That article is about the misuse of “gender dysphoria”; the term “gender euphoria” predates it. Beischel et al. (2022) may be the better sole citation there.
- **Mizock & Lundquist (2016)** is a qualitative study of clinician missteps. The sentence citing it says clinician knowledge is “a significant predictor” of trust, disclosure, and retention, which is stronger than that study supports.

## Module 5, December 4, 2026

Built from Chapter 5 after Cort accepted the humanizer suggestions (the doc as of 9:30 a.m.).

- **Opening case:** Marty’s pronoun in “The checklist was already forming in her mind” → “his,” to match the rest of the case. The doc still says “her.”
- **Course framing:** “That chapter is the map” → “That module is the map.” Chapter 4 references → Module 4, and Chapter 10 → Module 10, as the import does.
- **Lessons:** seven, following the chapter’s sections. 5.1 the timeline and the first dose; 5.2 the emotional changes from the inside; 5.3 euphoria; 5.4 partners and family; 5.5 the social world; 5.6 when the plan changes; 5.7 the language of presence.
- **Vignettes** (Elise, Darian, Jordan, Nadia, Terrence, Mia) use the case style. The paragraph splitter had divided Elise’s vignette; it is one block again.
- **Added subheads** in 5.5: “Being Read as Male” and “Being Read as Female,” because the section ran to 618 words.
- **Scripts in 5.7:** the three script tables are script callouts with one line per item. The “Instead of / Try” pairs are on separate lines. Wording unchanged.
- **Wrap-up:** the closing pull quote is the closing. Chapter 5 has no Moving Forward section.

### References to check in Chapter 5

Judging by their titles, several citations don’t support the sentences they’re attached to:

- **Defreyne et al. (2019)**, a study of prolactin and cyproterone acetate, is cited for reduced crying on testosterone and for emotional “awakening.”
- **Motta et al. (2022)**, a review of psychological assessment tools, is cited for emotional awakening and for how emotions feel on estrogen.
- **Alegría (2018)**, on parents of transgender children and youth, is cited for partners.
- **Ashley & Ells (2018)**, on insurance coverage of facial feminization surgery, is cited for centering euphoria over dysphoria.
- **MacKinnon et al. (2020)**, on pre-transition assessments, is cited for reasons clients stop GAHT.

### Citation fixes suggested in the doc, December 4, 2026

Tracked suggestions in Chapters 4 and 5 (21 in all). Once Cort accepts them, sync Modules 4 and 5 from the doc and update both references.md files.

- Ch 4, alliance sentence: reworded to what Mizock & Lundquist (2016) found (education burdening). The old wording claimed clinician knowledge “predicts” trust, disclosure, and retention.
- Ch 4, Rachlin (2018), twice: replaced with Mizock & Lundquist (2016) (gatekeeping is one of the missteps clients reported) and Schulz (2018). Rachlin’s entry deleted. Ashley (2019, *Journal of Medical Ethics*), on gatekeeping and referral letters, is a closer fit for the letter sentence if Cort wants to add it; it is already in Chapter 8’s references.
- Ch 4, “what Ashley (2019) termed gender euphoria” → “what is often called gender euphoria (Beischel et al., 2022).” **Ashley (2019, *Perspectives*) is now uncited in Chapter 4, but its entry is identical to another chapter’s, so it could not be removed by find-and-replace. Delete it by hand.**
- Ch 4, Pfaff (2022) → Ghoneim & O’Hara (2016), *BMC Surgery*, a review of depression after surgery. Pfaff’s entry deleted; Ghoneim’s added after Deutsch (2016).
- Ch 5, emotional “awakening”: “Qualitative research … has consistently documented” → “Many clients describe this as an emotional ‘awakening’.” Defreyne and Motta citations removed here and from the crying and estrogen sentences. No verifiable study was found for those three claims, so they now stand as client descriptions without citations. Both references deleted.
- Ch 5, partners: Alegría (2018, parents of trans youth) → Alegría (2010), relationship challenges after disclosure, *Journal of Psychiatric and Mental Health Nursing*.
- Ch 5, centering euphoria: Ashley & Ells (2018) → Benestad (2010), “From gender dysphoria to gender euphoria,” *Sexologies*. Benestad added after Beischel; Beischel’s second author corrected to Gauvin, S. E. M.
- Ch 5, stopping GAHT: MacKinnon et al. (2020) → MacKinnon et al. (2022), *JAMA Network Open*, on discontinuing or reversing gender-affirming treatment.
- Deleted entries leave empty paragraphs in the reference lists; delete them when accepting.

### Sync, December 4, 2026

Synced the 21 accepted citation suggestions into Modules 4 and 5 (27 edits placed by `sync_from_doc.py`). Reference deletions and the new Ghoneim and Benestad entries were placed by hand because the tool could only partly match them. Removed from Module 4 references: Pfaff 2022, Rachlin 2018, Ashley 2019. Removed from Module 5 references: Ashley & Ells 2018, Defreyne 2019, Motta 2022. Replaced Alegría 2018 with Alegría 2010 and MacKinnon 2020 with MacKinnon 2022. Every in-text citation in both modules now has a reference entry.

## Chapter 6 humanizer pass, December 4, 2026

Full pass on Chapter 6 (The Minority Stress Framework), sent to the Google Doc as 261 tracked suggestions across 87 paragraphs. Source script: `tools/ch6_rewrite.py`, request builder: `tools/build_ch6.py`. Every citation and number was checked against the original; none changed. All em dashes outside quoted titles were removed. Headings, the presentations table, the Aisha conceptualization box, the assessment list items, and the DMV client quote were left as written. The en dashes in "minority stress–informed" were kept.

The builder now splits callout boxes at their internal line breaks so no suggestion crosses one.

### References to check in Chapter 6

- Ryan et al. (2009) studied White and Latino lesbian, gay, and bisexual young adults and measured depression, suicide attempts, illegal drug use, and unprotected sex. The sentence citing it claims transgender youth and adults and lists homelessness. Either narrow the claim or add a trans-specific source.
- Restar et al. (2024) uses "..." in the author list. APA 7 lists up to 20 authors in full.
- Beischel et al. (2022) is missing its issue number, (3).

## Module 6, December 4, 2026

Built from the accepted Chapter 6 text. Eight lessons instead of seven, because the applied half of the chapter (presentations table, assessment, conceptualization, treatment planning, common misses) runs about 2,000 words.

- Lesson split: 6.1 Framework and Model; 6.2 Distal intro, Discrimination, Violence and Harassment; 6.3 Rejection, Systemic Erasure, Cumulative Weight; 6.4 Political Environment; 6.5 Proximal Stressors and the Stress Cascade; 6.6 Resilience Factors; 6.7 Presentations table, Applying the Framework, Assessment, Case Conceptualization; 6.8 Treatment Planning and What Clinicians Commonly Miss.
- Added subheads: "Discrimination in Healthcare" (6.2), "Three Clinical Implications" (6.4), "Treatment Planning in Practice" (6.8).
- Rejoined paragraphs the importer split mid-list ("If someone confronts me", "Some follow every bill", "When a state bans", "The internalized transphobia reduces", "Standard depression treatment").
- "In session" boxes use the note style (the case style italicizes every paragraph); the scenario lines stay italic. Antonio is a plain `case` vignette. Aisha’s conceptualization is a `case` box titled "Conceptualization example" with labeled bullets and a numbered list of targets.
- The four assessment areas are bullets with bold labels. The five common misses have bold lead-in sentences.
- Cross-reference: "Chapter 12 addresses these modality-specific adaptations" now points to Module 14.
- "Returning to Aisha from the opening vignette" became "opening case". "this book" became "this course" in 6.1, 6.6, 6.8, and the closing.
- Opening holds the Aisha box. Closing holds the Chapter Summary, with the three key concepts as bullets and the final "lens" paragraph. The reflection intro combines the box’s opening line with its closing line about questions five and six.
- References copied as they stand in the doc. The three Chapter 6 reference issues logged above (Ryan 2009 scope, Restar "...", Beischel issue number) are still open.

## Chapter 7 humanizer pass, December 4, 2026

Full pass on Chapter 7 (When Gender Isn’t the Presenting Concern), sent to the Google Doc as 124 tracked suggestions across 61 paragraphs. Source: `tools/ch7_rewrite.py`, builder: `tools/build_ch7.py`. No citation or number changed. All em and en dashes outside the references were removed. The overcorrection table (apart from one dash), the three check-in prompts, the composite scenario, and the supervision questions were left as written. The Part Three introduction that follows the chapter was not touched.

Two content fixes rode along as suggestions:

- **Introduction, second paragraph:** the original gave the “deficit of knowledge” to the clinician who can only see transness and the “surplus” to the one who won’t see it. The rewrite puts them the right way round.
- **Reflection question 5** quoted the vignette as “doesn’t make every session about me being trans.” It now matches the vignette: “doesn’t try to connect everything to me being trans.”

Two headings changed: “The Basics Are Background, Not Foreground” → “The Basics Stay in the Background,” and “Periodic Check-Ins, Not Constant Inquiry” → “Periodic Check-Ins.” The closing pull quote was cut to its last sentence. “Earlier chapters” became “other chapters,” because the modality adaptations chapter comes later.

### References to check in Chapter 7

Several citations don’t appear to support the sentences they’re attached to. None were changed.

- **Worthington & Dillon (2011)** is a comment on another article about measuring multicultural competence. It doesn’t describe clinicians “overcentering” identity.
- **Owen et al. (2011)**, as listed, is about racial and ethnic microaggressions in therapy. It doesn’t draw an enacted versus performed competence distinction.
- **Kivlighan, Hooley, & Englar-Carlson (2019)**: the chapter, the book title (“The psychology of group perception”), and the editors couldn’t be matched to a real publication. The multicultural orientation framework is usually credited to Jesse Owen and colleagues; the right source still needs to be found and checked.
- **Rider et al. (2019)** surveyed nurses and physicians about adolescent transgender health. It doesn’t address affirming versus identity-focused care or what clients hear.
- **Shelton & Delgado-Romero (2011)** studied sexual orientation microaggressions reported by LGBQ clients. It doesn’t cover clients “across marginalized identities” or clinicians advertising their competence.
- **Hansen et al. (2006)** surveyed psychologists’ multicultural practices. It doesn’t show clinicians struggling with clients who lack the expected presentation.
- **Katz-Wise et al. (2018)** is about sexual orientation fluidity among gender minority adults. It doesn’t validate the PHQ-9.
- **Persons, Hong, & Guthrie (2018)** is a general CBT case formulation chapter. It doesn’t present a model “for transgender clients.”
- **Burkard et al. (2006)**, as listed, is about therapist self-disclosure in cross-cultural counseling. A different 2006 Burkard et al. article on culturally responsive and unresponsive cross-cultural supervision, also in the Journal of Counseling Psychology, may be the intended source; check it before swapping.
- **Matsuno & Israel (2018)** is the TRIM resilience intervention model. Whether it draws the identity-affirming versus identity-focused distinction should be confirmed.
- **Singh (2018)** is quoted as saying “resilience is not the absence of adversity, and wellness is not the absence of identity.” Confirm the wording exists in the workbook or rephrase it as a paraphrase.
- **Applegarth & Nuttall (2016):** confirm the “whole person, not a transition story” client statement.
- **McLemore (2018)** is about misgendering. It supports pre-transition photos loosely at best.

## Module 7, December 4, 2026

Built from the accepted Chapter 7 text, seven lessons: 7.1 Introduction and The Overcorrection Problem; 7.2 Follow the Client; 7.3 Affirming Without Centering; 7.4 Common Traps; 7.5 The “Well” Trans Client and When Gender Emerges Unexpectedly; 7.6 Case Conceptualization and Treatment Planning; 7.7 Supervision.

- Course framing: “You’re reading a 22-chapter book” → “You’re taking a 22-module course”; “has read this course” → “has worked through this course”; “other chapters of this course” → “other modules”; “this chapter” → “this module” throughout.
- Cross-references: “the modality adaptations chapter” → Module 14; “the voyeurism problem” now says “(covered in Module 15)”; the closing’s “the first pages of this book” → “Module 1.”
- Added subhead “Assumption or Attunement” (7.1) before the overcorrection table, which got a proper header row.
- The check-in prompts (7.3) and supervision questions (7.7) use the script style (“Check-in prompts,” “Questions for supervision”), since the quote style sets them in Bangers. The composite scenario in 7.5 is a plain `case` vignette.
- 7.5: the three clinician tasks have bold lead-ins, and “The clinician’s task is to:” became “The clinician’s task has three parts.” Rejoined the “Well is also not a permanent state” paragraph the importer split.
- Opening holds the vignette. Closing holds “The Bigger Picture” with course framing, ending on the pull quote. The reflection intro keeps the doc’s wording.
- Title uses a curly apostrophe (“Isn’t”) in curriculum.yml and module.yml.
- References copied as they stand in the doc. The Chapter 7 citation problems logged above are still open.

## Part Three introduction and Chapter 8 humanizer pass, December 4, 2026

Full pass on the Part Three introduction and Chapter 8 (Grief, Loss, and the Meaning of Time), sent to the Google Doc as 272 tracked suggestions across 84 paragraphs. Source: `tools/ch8_rewrite.py`, builder: `tools/build_ch8.py`. No citation or number changed. Every em dash outside client dialogue and the references was removed; dialogue inside the vignettes (Mara, David, Janelle, Alex, Marcus, Sofia, Theo) keeps its dashes. Headings were not changed.

- Two figurative uses of “texture” were rewritten (“the default texture of daily life,” “the texture of a life”).
- Lost-time grief was “the most acute and least well-understood” form and prior-self grief “the most complex and least understood.” Lost time is now “the most acute”; prior self is “among the most complex.”
- The closing “A Final Thought” box and the “Your role when a client is holding grief and joy” paragraph were tightened the most.

**Builder bug caught before sending.** One request (the “Medical transition has limits” paragraph) came out misaligned, because Chapter 14 repeats that paragraph’s opening sentences and the builder widened the find text without keeping the replacement in step. It was fixed by hand before sending. `tools/verify.py` now applies every request to the export and confirms each rewritten paragraph comes out exactly; run it before sending any pass. Chapters 6 and 7 were re-checked against the accepted doc and match exactly.

### References to check in Chapter 8

- **Ashley (2019)** is cited for gender euphoria (“The Grief That Coexists with Joy”). Chapter 4’s matching citation was replaced with Beischel et al. (2022) for the same reason; the same swap would fit here.
- **James et al. (2016)**, the 2015 survey, is cited for the current political hostility (“Grief in the Current Political Moment”). The 2022 U.S. Trans Survey report or the Movement Advancement Project citation alone would fit the claim better.
- **Stroebe & Schut (2010)** is cited for the caution about prolonged grief disorder, which entered the DSM in 2022. The 2010 paper can support the oscillation point but not anything about the diagnosis.
- **Lev (2004)** is listed with Routledge as publisher here and Haworth Clinical Practice Press in Chapter 7. The original publisher was Haworth; pick one.
- **Singh (2018)**, a workbook, is the only source for collective grief. Worth checking it covers the concept.

## Part Three page and Module 8, December 4, 2026

**Part Three page** (`content/pages/part-3.md`) holds the Part Three introduction as accepted, with course framing: “The chapters that follow” → “The modules that follow” (twice), “The chapter teaches you” → “The module teaches you,” “All six chapters” → “All six modules,” and the importer’s Chapter 8–13 → Module 8–13 and “this book” → “this course.”

**Module 8** was built from the accepted Chapter 8 text in eight lessons: 8.1 The Grief No One Prepared You For and Disenfranchised Grief; 8.2 Taxonomy intro, Lost Relationships, Lost Safety; 8.3 Lost Time and Prior Self; 8.4 The Body, the Unlived Life, and How Grief Enters the Room; 8.5 the Dual Process Model; 8.6 Meaning-Making and The Grief That Coexists with Joy; 8.7 Collective Grief and Working with Grief; 8.8 the Political Moment, Pathologizing, and the Lifespan.

- The seven vignettes use the `case` style without the doc’s italics markup (the style italicizes them anyway).
- Bold lead-ins replaced subheads where sections were too short to stand as screens: the six clinical principles in 8.7 (Name it, Validate the loss, Do not rush to silver linings, Follow the client’s oscillation, Be prepared for grief that is not linear, Hold the paradox) and the three lifespan stages in 8.8. Bold lead-ins were also added to the five ways grief enters the room (8.4) and the DPM orientation labels (8.5).
- Added subheads: “When Grief Doesn’t Follow a Script” (8.7, before the last three principles) and “Lost Faith in Progress” (8.8).
- “covered later in this chapter” (meaning-making) → “covered in Lesson 8.6.”
- Opening holds the Mara box (“the subject of this chapter” → “this module”). Closing holds “A Final Thought.” The reflection intro keeps the doc’s wording.
- References copied as they stand in the doc. The Chapter 8 citation problems logged above are still open.

## Citation fixes for Chapters 6, 7, and 8, December 4, 2026

Sent to the Google Doc as 32 tracked suggestions (`tools/cite_fix_678.py`), each applied once except the Lev publisher fix, which also corrected a second Routledge copy of the same entry in a later chapter. Not yet synced to Modules 6–8: sync after Cort resolves them.

**Chapter 6**
- Family rejection sentence: added Klein & Golub (2016, trans and gender nonconforming adults, suicide attempts and substance misuse) and James et al. (2016, USTS: 8% of those out to family were kicked out) beside Ryan et al. (2009). Klein entry added; it sits one line out of alphabetical order (before Price) because the neighboring entries also appear in other chapters.
- Restar et al. (2024): the author list in the doc was wrong (Everhart, Evans, Jackson, Dierst-Davies, Benson, Corliss). Replaced with the 17 actual authors.
- Beischel et al. (2022): issue (3) added.

**Chapter 7** (some citing sentences reworded so the claim matches the source)
- Worthington & Dillon (2011) → Mizock & Lundquist (2016), “gender inflation.”
- Matsuno & Israel (2018) as source of the identity-affirming/identity-focused distinction → distinction kept, unattributed. Matsuno & Israel now cited for resilience beside Singh.
- Owen et al. (2011) enacted vs performed competence → distinction kept, unattributed; outcome claim now cites Davis et al. (2018), the multicultural orientation review. **Owen 2011 entry is now uncited in Chapter 7 but identical to another chapter’s entry, so it couldn’t be deleted by find-and-replace. Delete it by hand.**
- Kivlighan et al. (2019, unverifiable) → Davis et al. (2018).
- Rider et al. (2019), twice → Mizock & Lundquist (2016).
- Applegarth & Nuttall (2016) client quote (unverifiable) → sentence replaced, cites Mizock & Lundquist.
- Shelton & Delgado-Romero (2011): sentence now states what the study found (LGBQ clients; overidentifying and overemphasis as microaggressions).
- Hansen et al. (2006) → Mizock & Lundquist (2016), “gender generalizing.”
- Katz-Wise et al. (2018) for PHQ-9 validity → Borgogna, Brenner, & McDermott (2021); sentence now flags item 9’s heavier weight for gender minority respondents.
- Persons et al. (2018): sentence no longer claims a trans-specific model.
- Burkard et al. (2006): reference swapped to the supervision article (JCP 53(3), 288–301) and the sentence rewritten to its findings.
- Singh (2018) “put it plainly” attribution removed.
- New entries Borgogna, Davis, Mizock; Davis and Mizock each sit one line out of alphabetical order.

**Chapter 8**
- Ashley (2019) → Beischel et al. (2022) for gender euphoria; Ashley entry deleted, Beischel added.
- James et al. (2016) dropped from the political-moment sentence (Movement Advancement Project 2024 stays).
- Prolonged grief caution: Stroebe & Schut (2010) → Norwood (2013); Stroebe & Schut (1999).
- Lev (2004) publisher → Haworth Clinical Practice Press.
- **Singh (2018) for collective grief is unchanged.** No verified replacement found.

## Chapter 9 humanizer pass, December 4, 2026

213 tracked suggestions across 93 paragraphs (`tools/ch9_rewrite.py`, `tools/build_ch9.py`; verified with `verify.py`, every rewritten paragraph reproduced exactly, each request applied once). Dialogue boxes and the Cam vignette left as written; “Full stop.” in the autism Clinical Note kept as Cort’s voice. All dashes outside dialogue removed. The Arab American paragraph’s straight quotes and apostrophes are now curly.

Content fix riding along: “The CBT adaptation discussed in Chapter 12” → Chapter 14 (Adapting What You Already Know).

Removed lines worth Cort’s eye: “It means they are a human being dealing with a lot.” (body fatigue paragraph), “Resilience born of necessity is not the same as thriving” became “is different from thriving.”

**Citation flags, not changed:**
- Kattari et al. (2020): the entry’s title, volume, and DOI are a 2015 article on racial and ethnic differences in health-care discrimination. It is cited for physical disability, body size, and rural access.
- Domínguez et al. (2016): the entry is a positive psychology framework (Psychological Services 12(2), which is 2015). It is cited for familismo.
- Baker et al. (2021) is a review of hormone therapy and mental health outcomes. It is cited for insurance coverage and denials.
- Abboud et al. (2024), Chaudhry et al. (2025), and Warrier et al. (2020) are cited in the text but have no reference entries.
- van der Miesen et al. (2016): co-author names in the entry look wrong; worth checking.
- Ashley (2019) here is the Journal of Medical Ethics article on gatekeeping, a different source from the Ashley (2019) removed from Chapter 8.

## Chapter 9 citation fixes, December 4, 2026

13 tracked suggestions (`tools/cite_fix_9.py`), each applied once. Sent while the Chapter 9 humanizer suggestions were still pending; no find text overlapped them.
- Physical disability: Kattari et al. (2020) → Kattari, Walls, & Speer (2017, disability and discrimination in social services) and Mulcahy et al. (2022, unmet health care needs of disabled transgender people). Kattari 2020 entry replaced with the 2017 one.
- Body size: Kattari → Brownstone et al. (2021), BMI requirements for surgery.
- Rural: Kattari → Horvath et al. (2014), rural vs non-rural transgender adults.
- Familismo: Domínguez et al. (2016) → McCandless-Chapman et al. (2024), “precarious familismo.” Domínguez entry deleted.
- Insurance denials: Baker et al. (2021) → James et al. (2016) (USTS: 55% of those seeking surgery coverage and 25% seeking hormone coverage were denied). **Baker entry is now uncited in Chapter 9 but identical to another chapter’s entry, so delete it by hand.**
- Added missing entries: Abboud et al. (2024; sample is Arab sexual minority cisgender men), Chaudhry et al. (2025; Culture, Health & Sexuality, on health care use by Arab sexual minority women migrants, a looser fit for the visibility sentence), Warrier et al. (2020).
- van der Miesen et al. (2016): replaced the unverifiable book chapter with the same group’s narrative review (International Review of Psychiatry 28(1)).
- New entries Brownstone and Chaudhry sit one line out of order (after Coleman); Warrier sits after White, M.

## Citation sync to Modules 6 to 8, December 4, 2026

Synced from the resolved doc with `tools/sync_from_doc.py` (58 edits). The sync tool can’t insert new reference entries, so Klein & Golub (M6), Borgogna and Mizock & Lundquist (M7), and the Burkard, Davis, Beischel, and Lev entries were fixed by hand with italics. Uncited entries removed from the Module 7 list: Applegarth, Katz-Wise, Kivlighan, Rider, Worthington & Dillon, and Owen et al. (2011). **Owen (2011) is still in the doc’s Chapter 7 list and is uncited there.**
`sync_from_doc.py`: the Chapter 8 end pattern now accepts `# CHAPTER 9` (Cort made it a heading).

## Module 9: Intersectionality in Practice, December 4, 2026

Built from the resolved Chapter 9 (humanizer pass and citation fixes accepted). Nine lessons:
- 9.1: lines 3253–3284
- 9.2: 3285–3320
- 9.3: 3321–3342
- 9.4: 3343–3384
- 9.5: 3385–3408
- 9.6: 3409–3464
- 9.7: 3465–3498
- 9.8: 3499–3552
- 9.9: 3553–3624

Differences from the doc:
- Lesson 2 drops “The reading list in Appendix F includes resources.” The manuscript has no Appendix F (A to E are glossary, intake form, practice audit, modality table, advocacy self-assessment). Flagged for Cort.
- Kai’s vignette is a `case` box; the guidance paragraph after it (“No single chapter in this course…” → “No single module in this course…”) is regular text.
- Four dialogue boxes became `script "In session"` boxes, one speaker per paragraph.
- Added subheads: “Asian American, Arab American, and Indigenous Clients” (9.3) and “How Autism Shapes Gender Experience” (9.4).
- Bold lead-ins for the working-across-race guidance, the autism paragraphs and accommodations, the case conceptualization questions, the interventions, and the limits principles.
- References sorted alphabetically with italics added (the doc list had Brownstone, Chaudhry, Mulcahy, Warrier, Hayek, and Meyer out of order).
- The DRAFT line under the chapter title is not on the site.

## Chapter 10 humanizer pass, December 4, 2026

Sent 164 tracked suggestions covering 97 paragraphs (`tools/ch10_rewrite.py`, `build_ch10.py`, `ch10_requests.json`). Every suggestion matched exactly once.
- Removed em dashes and “not X but Y” constructions throughout. Dialogue and script boxes keep Cort’s dashes.
- Content fixes:
  - Cut the reference to “the framework introduced in Part Four of the guide set.”
  - “Chapter 11 addresses this” now reads Chapter 12.
  - “disenfranchised grief from Chapter 7” now reads Chapter 8.
- Cut the closing line “Everything else is detail.”
- Both tables are untouched in the doc. The export loses line breaks inside cells (“isauthentic”), so the cells need spaces added when Module 10 is built.
- Citation flags, left unchanged:
  - De Cuypere & Vercruysse (2009) is cited for regret rates, but the paper is about eligibility criteria.
  - Brill & Pepper and Malpas (2011) focus on children but are cited for claims about adult families.

## Module 10: Family Systems and Relationship Work, December 4, 2026

Built from the resolved Chapter 10 (all 97 rewritten paragraphs accepted as suggested). Structure pass in `tools/m10_structure.py`, key points and bold in `tools/m10_edit.py`. Nine lessons:
- 10.1: lines 3748–3792
- 10.2: 3793–3829
- 10.3: 3830–3871
- 10.4: 3872–3923
- 10.5: 3924–3967
- 10.6: 3968–4016
- 10.7: 4017–4051
- 10.8: 4052–4107
- 10.9: 4108–4166

Differences from the doc:
- Both tables rebuilt with the cell spacing the plain export drops (“isauthentic”); text taken from the comment-mode export, which keeps the line breaks as spaces. Header row is sentence case.
- Course framing: “This chapter addresses” → “This module addresses”; “Chapter 12 addresses this” → “Module 12”; “Chapter 8” → “Module 8”; “described elsewhere in this book” → “elsewhere in this course.”
- Bold subheads in the doc became `####` under their section: the four family-session steps (10.2), three couples principles (10.4), the three age groups (10.5), and the three event types (10.7).
- Callouts: the clinician lines in 10.2 and 10.4 are `script "In session"`; “Instead of / Try” is `script "Instead of, try"`; the six-year-old script is `script "What a parent might say"`; the workplace rehearsal is `script "Rehearsing the conversation"` with one speaker per paragraph and its commentary as a regular paragraph under a new subhead, “What Rehearsal Sounds Like.” The workplace summary box is a `takeaway`.
- Titled callouts keep the doc label: “Caution: Centering the Wrong Process,” “Clinical Note: The Limits of Family Work,” and so on.
- Bold lead-ins on every labeled bullet list.
- The opening vignette is the module’s opening case; “Moving Forward” and the final pull box are the closing; reflection questions and references moved to module.yml and references.md (italics added).

## Chapter 10 pronoun sync and citation suggestions, December 4, 2026

- Synced Cort’s edit to “Returning the Voicemail” (they/them → he/him for the client) into Lesson 10.3 with `sync_from_doc.py`.
- Sent nine citation suggestions to the doc (`tools/cite_fix_10.py`), pending Cort’s review:
  - Foundational principle: Brill & Pepper → Dierckx et al. (2017) and Lev (2004).
  - Prior contact: Brill & Pepper → Cheso et al. (2024). This study measured contact and prejudice in general samples, not in families.
  - Regret rates: De Cuypere & Vercruysse → Thornton et al. (2024), which compares regret across surgeries and life decisions, and Wiepjes et al. (2018). Bustos stays.
  - Disclosure principles: Brill & Pepper → Dierckx et al. (2016, 2017).
  - Trusted adult outside the family: Brill & Pepper → Dierckx et al. (2016).
  - Kept as is: Brill & Pepper for the parent reframe and for misinformation, since both claims are about parents. Malpas (2011) is kept for family-session structure, because no adult-focused source found supports those specific points as well.
  - Reference list: five entries added and De Cuypere removed. Cheso sits one place out of order (after Coleman), and so does Thornton (after Wahlig).
- After Cort resolves the suggestions, sync Module 10 and fix its references.md by hand.

## Contraction pass, Chapters 5 to 10, December 4, 2026

Cort asked for an approachable, conversational voice: contractions throughout (“do not” → “don’t,” “it is” → “it’s,” “let us” → “let’s”). Chapters 1 to 4 are already in Cort’s voice and were left alone.
- **Doc:** about 600 tracked suggestions across Chapters 5 to 10, made with `tools/contractions.py`. It skips headings, reference lists, and text inside quotation marks. It also leaves the full form where contracting reads wrong:
  - “who they are.” and “the person they are now”
  - “work on it is,” where “it” is an object
  - “arriving there is,” where “there” is a place
  - two emphatic lines in Chapter 10: “Everything was not fine” and “the client’s identity is not negotiable”
- One borderline suggestion Cort may want to reject: “all of it’s the work” (Chapter 5).
- Mechanics: a suggestion’s find text can’t reach into an earlier pending suggestion or across a hidden line break inside a callout box, and list markers (“- ”) aren’t doc text. The script handles all three. Already-sent requests are in `contr_sent.json`.
- **Site:** contractions applied to Claude-written text in Modules 5 to 10, 99 lines in all (key points, objectives, quick checks, scenarios, quiz items, case-return intros, takeaways), using `tools/contract_site.py`. Cort’s lesson prose, openings, closings, and reflection questions will arrive through the doc sync once he resolves the suggestions.

## Humanizing scrapped; Chapter 5 hand edits synced, December 5, 2026

Cort is handling the voice revision himself, chapter by chapter, and has dropped the humanizer passes. Chapter 5 now has his hand edits, synced to Module 5 (30 edits). The sync used a Chapter-5-only export: the old baseline with only Chapter 5 swapped in, so half-finished work in other chapters stays off the site.
- The doc reads “This isn't pathologyThis is not pathology.” This looks like a pending suggestion or leftover text. The site uses “This isn’t pathology.” Flagged to Cort.
- The doc heading “euphoria as a Clinical Event” is lowercase, which looks like a typo. The site keeps it capitalized. Flagged to Cort.
- One reflection question gained a colon, so it’s now quoted in module.yml.
- Not yet synced: the Chapter 10 citation changes (accepted in the doc) and whatever contraction suggestions Cort accepted in Chapters 6 to 10. Sync each chapter when Cort says it’s ready.

## Site becomes the master copy; final doc sync of Chapters 6 to 10, December 5, 2026

- Last doc-to-site sync for Chapters 6 to 10, 126 edits:
  - Chapter 9: the contraction suggestions Cort accepted.
  - Chapter 10: the accepted citation changes, the accepted contractions, and Cort’s edit to the voicemail section (“You don’t schedule the session yet.”).
  - Module 10’s references.md was rebuilt by hand: Cheso, both Dierckx entries, Thornton, and Wiepjes added; De Cuypere removed; sorted and italicized.
- The doc has “necessarily\s” in 11 places across several chapters, probably from a find-and-replace. Plain spaces were used on the site for the two that fell in synced chapters. Flagged to Cort.
- From now on, Cort edits built modules in Pages CMS. The doc is an archive for them, and `SITE_MASTER` in the sync tool skips them.

## Cort’s doc edits to Chapters 6 to 8 and the Part Two and Three introductions, December 5, 2026

Synced at Cort’s request with `--include-site-master` (no edits had been made in Pages CMS yet): 73 edits across Modules 6 to 8, part-2.md, and part-3.md. The Part One introduction had no changes in the doc.
- The earlier “necessarily\s” fix turned into “necessarily \1” plus the rest of the next word (“\1rong,” “\1epressed”) in 10 places. The site uses “wrong” in Lesson 8.8. Tracked suggestions were sent to restore the other nine in the doc.

## Chapters 9 and 10 doc edits pushed (2026-12-05)

Cort edited Chapters 9 and 10 in the Google Doc after restoring it from version history (a regex replace had damaged every apostrophe). Synced with a hybrid export (baseline plus the restored doc's Chapters 9 and 10) and `--include-site-master`; no Pages CMS commits touched Modules 9 or 10. 24 edits, 0 manual: contractions throughout, "First/Second/Third" list openers dropped in 9.6 and 10.5, and a colon replacing a dash in 10.1. Baseline updated.

## Module 11 built: Across the Lifespan (2026-12-05)

Built from Chapter 11 of the new working doc, “Copy of Beyond Acceptance” (ID `1S5amnm_rDSewfEMjuN5orv6kCN1WZqU3IsuoPJK2gqY`), which replaced the original after it broke. The original’s export had 25 “(\1)” remnants where parentheticals and lists had been; the copy has none. Edits scripted in `tools/m11_structure.py` and `tools/m11_edit.py`.
- **Lessons (eight):** 11.1 intro and young children; 11.2 adolescence and politics; 11.3 emerging adults; 11.4 midlife, lost time, partnerships; 11.5 work, parenting, “midlife crisis”; 11.6 older adults; 11.7 long-term care, end of life, history; 11.8 nonbinary lives and the “too late” myth.
- **Added heading:** the chapter’s untitled opening section is “No Window That Closes” (11.1). Doc `#` sections became `##`, their subsections `###`; 11.2, 11.5, and 11.7 open on a promoted `##`.
- **Callouts:** “A Necessary Caveat” is `important`; “Watch For This” is `caution`; the two dialogue boxes are `script "In session"` with bold speaker labels, the *Not:* lines as their own paragraphs, and the commentary under the box as a regular paragraph. The 11.8 dialogue’s straight single quotes around “looking like a woman” were curled; stray backslashes before “!” removed.
- **Bullets:** the four “clinical directions” in 11.8 are a list with bold lead-ins.
- **Typo fixed:** “the parents’s fears” → “the parents’ fears” (11.2). Flagged to Cort.
- **Course framing:** “this book/chapter” → “this course/module”; “The client who opens this chapter” → “The client in this module’s opening case” (11.6); the closing’s “opening vignette” → “opening case.”
- **Cross-references checked:** Chapter 8 (grief) → Module 8, Chapter 10 (relationships) → Module 10, Chapter 16 (legal and political) → Module 16. All already correct.
- **Opening** holds the Anne vignette. **Closing** holds “The Through Line” and the final pull box. The Chapter Summary is left out; the takeaways cover it. Reflection intro keeps the doc wording plus the standard notes line.
- **References:** italics added; “T'Sjoen” curled. The American Medical Association is cited in 11.2 with no reference entry. Flagged to Cort.
- Added to `SITE_MASTER`; Pages CMS config regenerated.

## Module 12 built: Sexuality, Intimacy, and the Body (2026-12-05)

Built from Chapter 12 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m12_structure.py` and `tools/m12_edit.py`.
- **Lessons (eight):** 12.1 why the conversation matters and the silence around sex; 12.2 creating the opening; 12.3 body image and dissociation; 12.4 sexual function and hormones; 12.5 disclosure; 12.6 new sexual identities; 12.7 post-surgical sexuality; 12.8 couples, joy, and pleasure.
- **Added headings:** “Why This Conversation Matters” (the untitled opening, 12.1); in 12.6, “When Attractions Shift,” “When a Shift Collides with Identity,” and “Holding the Exploration,” so no screen runs past about 450 words.
- **Lists:** the four reasons for silence (12.1), the four clinical-work principles (12.3), and the five couples principles (12.8) are bullets with bold lead-ins. The “These include when…; when…” sentence in 12.2 is a bulleted list (“These include:”), each item capitalized; no words changed.
- **Callouts:** case vignettes inside lessons are `case`; the four opening lines in 12.2 are one `script "Ways to open the door"` box; the “What Not to Say” table’s first row is now its header (the export had an empty header row, which axe flags).
- **Cross-references:** “Part Five of the original guide rightly warned against” → “Module 15 rightly warns against” (12.1; the curiosity-versus-voyeurism material is in Chapter 15). “Chapter 12” (somatic approaches) → Module 14. “Chapter 13” (curiosity-versus-voyeurism test) → Module 15. Flagged to Cort.
- **Course framing:** “a chapter on transgender sexuality … a chapter on transition” → “a module…” (12.8). The opening case keeps “the grief chapter that every client … eventually opens,” since it’s a figure of speech.
- **Opening** holds the vignette. **Closing** holds the first Chapter Summary paragraph and the final “Can I talk about sex?” paragraph (“opening vignette” → “opening case”). The rest of the summary is covered by the takeaways. Reflection questions come from the closing box (“this chapter” → “this module”).
- **References:** link markup and angle brackets removed, italics added, “T'Sjoen” curled. Two entries look wrong and are flagged to Cort: Bauer, Lawson, & Metzger (2024) has the same title as Thurston & Allan (2018) and may not exist as cited (cited three times in 12.3 and 12.6); LeBreton et al. (2017) lists authors “Brassard, P., Bhus, S., & Bhus, M.,” which don’t match the published paper.
- The doc export also carried Cort’s “s’s” → “s’” fixes in Chapters 1 to 11. The site already had the correct forms.

## Module 12 references verified (2026-12-06)

Every entry checked against Crossref, PubMed, or the publisher’s page.
- **Removed (doesn’t exist as cited):** Bauer, Lawson, & Metzger (2024). Its title belongs to Thurston & Allan (2018), and no such chapter turns up. Citations removed from 12.3 (two: pushing through dysphoria; dissociation during sex, now uncited, flagged to Cort) and 12.6 (Thurston & Allan stays).
- **Wrong authors, cited name changed in the text:** “Kranz et al. (2024)” is Klöbl, Reed, Handschuh, … Kranz, Lanzenberger, & Spies (2024), *Archives of Sexual Behavior, 53*(5), 1859–1871 (12.6). “Boyce et al. (2024)” is Closson, Boyce, Johns, Inwards-Breland, Thomas, & Raj (2024), e2419137 (12.5). “Morgan et al. (2022)” is Compton & Morgan (2022), pages 225–248 (12.1).
- **Wrong journal:** Platt & Bolland (2018) is “Relationship partners of transgender individuals: A qualitative exploration,” *Journal of Social and Personal Relationships, 35*(9), 1251–1272.
- **Corrected details:** Defreyne et al. (2020) was missing Heylens; Defreyne et al. (2021) had the wrong author list and pages (now Defreyne, Elaut, Den Heijer, Kreukels, Fisher, & T’Sjoen; 33(7), 694–702); Dickenson et al. (2023) pages are 171–198; LeBreton et al. (2017) authors corrected (Bélanger, Ruffion, Terrier); van de Grift et al. (2016) authors corrected (Haraldsen, Dikmans, Cerwenka, Kreukels; no Gijs, no group author); Katz-Wise middle initial “J. M.”; Compton & Morgan issue “3–4.”
- **Checked and correct:** APA (2015), Auer et al. (2014), Coleman et al. (2022), Holmberg et al. (2019), both Katz-Wise, Kloer et al. (2021), Manrique et al. (2018), Meier et al. (2013, including the 40% figure), Morris et al. (2020), Özer et al. (2023), Peitzmeier et al. (2020), Rosenberg et al. (2019), Rowniak & Chesla (2013), Thurston & Allan (2018), Unger (2016). The “over 900” ENIGI participants (469 + 433) and Katz-Wise’s 58.2% match their abstracts.

## Modules 1–11 references verified (2026-12-06)

164 unique entries checked. Journal articles were checked against Crossref (authors, year, volume, issue, pages, DOI); books, chapters, and reports against publisher pages and library catalogs, or as standard editions. Script: `tools/fix_refs_m1_11.py`.
- **Doesn’t exist as cited (flagged to Cort, not changed):** Persons, Hong, & Guthrie (2018), “Case formulation in cognitive behavioral therapy,” in Leahy (Ed.), *Science and practice in cognitive therapy*. The book’s table of contents has no such chapter. Cited in 7.6 as “Persons and colleagues (2018).”
- **Wrong authors, so the citation changed:** “Price et al. (2024)” is Lee, Hobbs, Hobaica, DeChants, Price, & Nath (2024), *Nature Human Behaviour, 8*(11), 2096–2106 (6.4, 6.7, Module 6 knowledge check). “Hayek et al. (2022)” is El Hayek et al. (2023), 70(11), 2439–2461 (9.3). Sue & Sue (2019, 8th ed.) is Sue, Sue, Neville, & Smith, now “Sue et al. (2019)” (7.1). Barlow et al. UP therapist guide, 2nd ed., is 2018 with the 2nd edition’s authors; the listed authors were the 1st edition’s (7.5, now 2018).
- **Wrong title, journal, pages, and DOI (same authors and year):** Strang et al. (2018) is “They thought it was an obsession”: Trajectories and perspectives… *Journal of Autism and Developmental Disorders, 48*(12), 4039–4055.
- **Wrong authors (citation unchanged):** Walters et al. (2006) (Ronquillo, Bhuyan; not Stately, Balsam). Burnes et al. (2010) (Scofield, Roan; no “McLaughlin”); title has no colon.
- **Wrong DOI:** Drescher (2010) → 10.1080/19359701003589637.
- **Formatting:** entries glued together split apart (Benson/Borgogna in Module 7; Coleman/Cheso, White Hughto/Wiepjes, and a duplicate Thornton in Module 10); missing spaces before DOIs (Module 9); SOC-8 issue standardized as “(Suppl. 1)”; same-surname entries ordered per APA.
- Everything else matched its record.

## Module 13 built: Trauma-Informed Practice with Transgender Clients (2026-12-06)

Built from Chapter 13 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m13_structure.py` and `tools/m13_edit.py`.
- **Lessons (ten):** 13.1 why trauma needs its own framework, interpersonal and family trauma; 13.2 medical, institutional, chronic minority stress; 13.3 fetishization as trauma; 13.4 fetishization in practice; 13.5 EMDR and CPT; 13.6 PE, somatic, IFS; 13.7 retraumatization, complex trauma and identity; 13.8 crisis, suicidality, safety planning; 13.9 hospitalization, politics, collective crises, making the call; 13.10 ongoing trauma and the framework table.
- **Headings:** the doc’s unmarked fetishization and crisis subheads became `###`/`####`; added “Target Selection and the Cognitive Interweave” (13.5) and “Stabilization First” (13.10) to keep screens near 450 words.
- **Callouts:** “The appreciation trap” is its own caution label; the clinician/client exchange (13.4) is `script "In session"`; the “Instead of / Try / The difference” box (13.9) is `script "Scripted example"`; the italic crisis summary (13.9) and “Closing reflection” (13.4) are `takeaway`. Presentation and hospitalization lists got bold lead-ins. Both tables got real header rows.
- **Course framing and cross-references:** “Why Trauma Deserves Its Own Chapter” → “…Own Module”; “If you have read the preceding chapters” → “If you have worked through the earlier modules”; “grief chapter” → “grief module”; “the somatic work section… the modality adaptations chapter” → “Module 14’s somatic work section… its modality adaptations”; somatic section and CBT adaptation “Chapter 12” → Module 14 (and “introduced” → “introduces”); voyeurism “Chapter 13” → Module 15; “companion chapter” (the “well” client) → Module 7; political landscape “Chapter 14” → Module 16 (twice); creative/digital “Chapters 18–20” → Modules 20–22; closing “The chapter you have just read” → “This module.” Flagged to Cort: the opening paragraph says these appear in earlier modules, but Module 14 comes after this one.
- **Typos/escapes:** “individuals’s” → “individuals’”; escaped asterisks around *timeline* and *process* fixed.
- **References verified:** Nickerson (2017) doesn’t exist as cited (no such chapter or book); entry and its citation in the EMDR section removed, flagged. dickey & Singh (2017) is an edited book by Singh & dickey (Eds.); citation now “Singh & dickey, 2017.” “National Center for Transgender Equality (2024)” is James, Herman, Durso, & Heng-Lehtinen (2024); citation now “James et al., 2024.” Seelman et al. (2017) authors corrected (Xavier-Brier, Kattari). White Hughto’s name corrected; that entry isn’t cited in the text (flagged). Fredrickson & Roberts issue added. SAMHSA citation spelled out on first use. All others matched Crossref or the publisher.
- **Statistics flagged to Cort (not changed):** 13.1 attributes 65% past-year discrimination, 10% physically attacked, and 14% sexual assault to the 2022 USTS. The Early Insights report gives 3% physically attacked in the past year and reports neither of the other two figures. 13.8 says 33% seriously considered suicide in the past year; the Williams Institute’s 2026 analysis of the 2022 USTS reports 38.9%.
- **Statistics corrected (2026-12-06, at Cort’s request):** 13.1 now reports the 2022 USTS Early Insights figures for the past year: 30% verbally harassed and 3% physically attacked because of gender identity or expression, and 48% of those who saw a health care provider had at least one negative experience because they were transgender (replacing 65% discrimination, 10% attacked, 14% sexual assault). 13.8 now says 39% seriously considered suicide in the past year and 5% attempted it, citing Herman, Kopparam, & Scheim (2026), Williams Institute (added to references), replacing 33%.
- **Module order fixed (2026-12-06, at Cort’s request):** Module 14 comes after this one, so forward references now read as forward. 13.1: “It is flagged in Module 14’s somatic work section… and in its modality adaptations” → “Later in the course, Module 14 flags it in the somatic work section… and in the modality adaptations”; key point “earlier modules” → “other modules.” 13.5: “the choice and consent framework from the somatic work section in Module 14” → “the choice and consent framework (covered in more depth in Module 14’s somatic work section)”; “the CBT adaptation discussed in Module 14” → “discussed later in Module 14.” 13.6 already reads “Module 14 introduces.”

## Module 14 built: Adapting What You Already Know (2026-12-06)

Built from Chapter 14 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m14_structure.py` and `tools/m14_edit.py`. The doc export had no edits to built modules since the last sync.
- **Part Four page** (`content/pages/part-4.md`) holds the Part Four introduction with course framing: “These five chapters” → “modules”; “the chapter you will return to” → “the module”; “The title of the chapter” → “The title of the module”; “the chapter lays out” and “The chapter helps you” → “the module”; “This is not a chapter about” → “a module about”; Chapter 14–18 → Module 14–18.
- **Lessons (eleven):** 14.1 the premise and CBT’s sorting step; 14.2 thought record and behavioral activation; 14.3 DBT; 14.4 ACT; 14.5 narrative therapy; 14.6 somatic work; 14.7 grief-informed approaches; 14.8 mindfulness; 14.9 EMDR, psychodynamic, MI; 14.10 treatment planning and Jaylen; 14.11 integration, conceptualization errors, consultation, and the quick-reference table. Opening vignette (Angelo), The Through Line (closing, with its pull quote), and reflection questions are in module.yml; “this chapter” → “this module” in the closing and question 6.
- **Headings:** the doc’s unmarked treatment-planning subheads became `###`; the five mindfulness modifications became `####` under “Modifications That Work.”
- **Callouts:** story boxes are `case`; “Composite Vignette: Jaylen” is `case` with its dimension labels split into bold-labeled paragraphs; the “and” statements are `script "Holding both"`; the DEAR MAN example is `script "DEAR MAN for a provider conversation"` with one bullet per letter; externalizing questions are `script "Externalizing questions"`; the two mindfulness instructions are `script "Try this"`; the hybrid-thought line (14.1) is `script "In session"`; the somatic caution’s lead-in became its label (“When to pause body-based work”); the closing box of the treatment-planning section is `takeaway`. The “### Clinical Note” heading in 14.2 is now a Clinical Note box. The fused-thoughts list (14.4) and the unique outcomes (14.5) are bullets.
- **Moved:** the caution “This is not the same as silver-lining the client’s pain…” sat after Collective Grief in the doc; it’s about meaning-making, so it now closes the Meaning-Making section (14.7).
- **Left as written, flagged:** 14.2’s closing Clinical Note repeats the “double benefit” point from the paragraph before it and from the earlier note.
- **References verified (Crossref, publisher pages):** Austin & Craig (2015) DOI corrected to 10.1037/a0038642 (the doc’s DOI belongs to an unrelated article). Pachankis (2015) pages are 1843–1860. Ashley’s “The misuse of gender dysphoria” is in the 2021 print issue (online 2019): entry and 14.2 citation now 2021. Beck (1979) paperback publisher is Meridian. Nickerson (2017) is an edited book: “Nickerson, M. (Ed.).”, Springer Publishing; it does exist and has chapters on EMDR with LGBTQ and transgender clients. Everything else matched its record or the already verified entry in an earlier module.
- **Flagged to Cort:** Bränström & Pachankis (2020), cited in 14.6 for post-surgical body integration, received a published correction (August 2020): reanalysis showed no advantage of surgery for later mental health care use, and the study doesn’t address somatic work. Bockting et al. (2013) is in the reference list but never cited.
- **Narration:** added AND (emphasis in the “and” statements), SUDS, DEAR, MAN, GIVE, FAST, and TIPP to `SAY_AS_WORD`.

## Module 15 built: When You Mess Up (2026-12-06)

Built from Chapter 15 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m15_structure.py` and `tools/m15_edit.py`. The new export’s only changes to built modules were straight-to-curly quotes (Modules 10 and 12), which the site already had.
- **Lessons (seven):** 15.1 mistakes, why misgendering hurts, the protocol; 15.2 over-apologizing, embedded errors, patterns; 15.3 microaggressions; 15.4 curiosity and voyeurism; 15.5 rupture and the four repair steps; 15.6 when repair fails, the Aiden vignette, not knowing something; 15.7 accountability practice and Safe Enough, Not Perfect. The Antoine vignette is the opening; the Chapter Summary and the final box are the closing.
- **Muhammad is he/him throughout (Cort, 2026-12-06).** The doc had she/her in the vignette (“He knows she needs to say something, but her mind…”) and throughout “When It Was Not a Slip”; both now read he/his.
- **Garbled doc text fixed (Cort approved):** 15.5 “Avoidance communicayou didn’t notice… trusttes one of two things” → “Avoidance communicates one of two things: you didn’t notice, or you don’t care. Neither builds trust.” 15.6 “it is notrtable, and” → removed (“It isn’t comfortable, and it isn’t supposed to be.”). 15.7 “Thificient… indefinitels book is a foundation… andy.” → “This course is a foundation. It isn’t sufficient on its own, and it won’t remain current indefinitely.” 15.2 “If this is the this is the case” → “If this is the case.” These still need fixing in the doc.
- **Course framing:** “No chapter can prevent” → “No module”; “this chapter is about” → “this module”; “this entire chapter” → “this entire module”; “if you have read this book” → “this course”; “before you read this chapter” → “this module.”
- **Callouts:** the four-step protocol is `script "The four-step protocol"` as a numbered list with bold steps; the three-question test is `script` with each question bold; the repair example is `script "Example"`; vignettes are `case`. Escaped asterisks in the two tables and “amazing\\\!” fixed; “---her son” → “—her son.”
- **Bold lead-ins:** misgendering-pattern causes, systemic microaggressions, voyeuristic pitfalls, rupture signs, what not to do and what to do instead, and the five self-review questions.
- **References verified:** dickey & Singh (2017), “Finding a competent and affirming therapist,” pp. 3–22, doesn’t exist; chapter 1 of that book is the editors’ “Introduction” (pp. 3–18). Entry removed; citation in 15.5 now “Singh & dickey, 2017” (the edited book, already listed). Houghton & Tasker (2023) couldn’t be found (its DOI belongs to an unrelated 2024 article); entry and its citation in 15.7 removed, so “there aren’t enough specialists in gender-affirming care to serve the population” is now uncited (flagged). McLemore (2018) “individuals’s” typo fixed. Italics restored throughout (the doc’s list had lost them). Everything else matched Crossref or the verified entry in an earlier module.
- **Flagged to Cort:** Shelton & Delgado-Romero (2013) studies LGBQ clients’ experiences of microaggressions; it’s cited in 15.1 for clinicians becoming stilted from anxiety, which it doesn’t directly address.
- **New sources (Cort, 2026-12-06):** 15.7’s specialist-shortage line now cites Stryker, Pallerla, Yockey, Bedard-Thomas, & Pickle (2022), *Transgender Health, 7*(1), 68–77, which reports that prepared clinicians can’t meet demand because the workforce is small. 15.1’s line about anxious clinicians becoming stilted and avoidant now cites Giovanardi et al. (2026; online 2025), *International Journal of Transgender Health, 27*(3), 1376–1393 (cisgender therapists’ insecurity and fear of incompetence with trans patients), and Mizock & Lundquist (2016) (the “gender avoidance” misstep); Shelton & Delgado-Romero (2013) removed. Both new entries checked against Crossref.

## Module 16 built: The Diagnostic and Political Landscape (2026-12-06)

Built from Chapter 16 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m16_structure.py` and `tools/m16_edit.py`. The new export also had Cort’s edits to Chapter 15 (dash removals and a table cell); Module 15 is site-master, so those weren’t synced.
- **Lessons (ten):** 16.1 the landscape and the diagnosis; 16.2 the political dimension, depathologization, Jordan; 16.3 session notes and why records leave the room; 16.4 the protective documentation framework, comparison table, implementing it; 16.5 billing, records requests, jurisdiction, liability insurance; 16.6 legal navigation, name changes, gender markers; 16.7 mismatched documents, the emotional range, clinician letters, blocked transition; 16.8 conversion therapy; 16.9 detransition and retransition; 16.10 telehealth, law and ethics, moral injury. Kai and Dr. Reyes are the opening; the two paragraphs after the reflection questions are the closing (“this chapter” → “this module”).
- **Course framing:** importer handled “this chapter/book”; also “isn’t met by reading a book” → “by taking a course.” A heading “## The Diagnostic and Political Landscape” (the module title) was added over the three introductory paragraphs, which had none.
- **Cross-references:** “grief framework from Chapter 7” → Module 8; “Chapter 8 explored… faith” → Module 9 (both old numbering). Module 2, 4, 5, 6, 8, and 18 references checked and kept.
- **Callouts:** Clinical Note, Caution, and Ethical Code Reference headings became boxes; the scripted name-change example was rebuilt with **Client / Less effective / More effective** labels (and “\\\!” fixed); the four what-to-say lines in 16.9 are `script "What to say"`; the informed-consent and telehealth check-in lines are `script "In session"`; Jordan and Ava are `case`; the Legal Transition summary is `takeaway`. Takeaway label “: This Is Not Sanitizing Your NotesA concern” fixed. The doc repeats the “Notice what the right column preserves” paragraph; the repeat is cut. Italic list-paragraphs (records exposure, framework principles, implementation steps) now have bold lead-ins in roman type; lowercase “euphoria.” → “Euphoria.”
- **Facts updated (Cort’s standing instruction):** 16.8 said the Supreme Court was “poised to hear a case”; *Chiles v. Salazar* was decided March 31, 2026 (8–1, Colorado’s ban as applied to talk therapy is viewpoint-based speech regulation). The sentence now says so. 16.9 said regret rates are “typically in the range of 1–3% (Bustos et al., 2021)” for “medical interventions”; Bustos is a surgery meta-analysis (27 studies, 7,928 patients) with pooled regret of about 1%, and the sentence now says that.
- **References verified:** Amith et al. (2023) isn’t the LawAtlas dataset’s author; it was created by Walter-McCabe, Kinney, & Kiperman and published October 2025. Entry and citation corrected. MAP & The Trevor Project (2025) title corrected to *LGBTQ policy spotlight: Laws protecting LGBTQ youth from conversion “therapy”* (July 2025; it confirms 23 states + DC). The AAMFT (2019) entry’s URL and title couldn’t be confirmed; AAMFT’s position against gender identity change efforts is in its undated gender-affirming care position statement, so the entry is now AAMFT (n.d.) and the citation reads “n.d.” Italics restored; everything else matched Crossref or a verified entry. `tools/check_citations.py` now accepts n.d.
- **Flagged to Cort:** James et al. (2016), National Center for Transgender Equality (2024), and American Psychiatric Association (2022) are in the reference list but not cited in the chapter.
- **Narration:** MAP added to `SAY_AS_WORD` (“Map”).
- **Uncited references now cited (Cort, 2026-12-06):** 16.1 “…their sex assigned at birth” → adds “(American Psychiatric Association, 2022)” (the DSM-5-TR defines the diagnosis). 16.7 “…where their documents don’t match each other” → adds “(James et al., 2016)” (2015 USTS: 11% had their preferred name and gender on all IDs, 68% on none). 16.9 adds one Claude-written sentence after the Bustos figure, restoring the hormone side of Cort’s “medical interventions” claim: “In the 2022 U.S. Transgender Survey, 98% of respondents receiving hormone therapy said it made them more satisfied with their lives (James et al., 2024).” The NCTE (2024) entry is the Early Insights report, whose recommended citation is James, Herman, Durso, & Heng-Lehtinen (2024); entry replaced with that form (same as Module 13).
- **Module 15 synced from the doc (Cort, 2026-12-06):** Cort’s two edits to Chapter 15 since the build: 15.1 table, “—her son. Sorry.” → “Her daughter—her son. Sorry.”; 15.5 “important—though it is—but” → “important, though it is, but.” Applied by hand (only two lines changed) and added to `tools/m15_structure.py`.

## Module 17 built: Advocacy as Professional Practice (2026-12-06)

Built from Chapter 17 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m17_structure.py` and `tools/m17_edit.py`.
- **Lessons (six):** 17.1 the gap, why advocacy gets its own module, the ethical mandate; 17.2 micro- and meso-level advocacy; 17.3 macro-level advocacy and finding your level; 17.4 the current landscape, knowing your state, your professional voice, documentation, coalitions; 17.5 professional advocacy and personal activism; 17.6 the neutrality question and sustainable advocacy. Yali and Adrian are the opening (“This chapter is about that gap” → “This module”); the Chapter Summary and the Closing Reflection box are the closing.
- **Advocacy Self-Assessment** (the manuscript’s Appendix E material at the chapter’s end) is an interactive step, “Advocacy self-assessment,” between Lesson 17.6 and the practice scenarios: 22 items in four areas, your wording throughout, plus three next-step fields. It saves to `ba-audit-m17`, which Save progress covers. The audit step template gained optional `step_title`, `priorities_title`, `priorities_intro`, `full_audit_link`, and `complete_label` fields; Module 3’s audit page is unchanged.
- **Course framing:** “Why Advocacy Gets Its Own Chapter” → “Module”; “every chapter,” “a dedicated chapter,” “the shortest in the chapter” → module. 17.1 drops “and in Appendix E” from “They are referenced in full in Module 2 and in Appendix E,” since the site has no Appendix E and the self-assessment doesn’t reprint the codes.
- **Structure:** a paragraph split mid-thought in 17.1 rejoined (“seriously. Yet these same clinicians”); “may not be affirming; you are doing” → comma. The Know Your State questions and the six one-habit options are bulleted lists; the public-comment example box has **Paragraph 1–4** labels; bold lead-ins on the micro, meso, macro, professional-voice, documentation, and boundary lists; “Macro-Level” promoted to a lesson heading.
- **Facts corrected (Cort’s standing instruction):** 17.4 said the 2022 USTS found “94% of respondents reported that recent debates about anti-transgender legislation had negatively affected their mental health.” The Early Insights report doesn’t contain that figure. The sentence now reports what it does say: 47% had considered moving to another state because of anti-transgender legislation, and 5% had moved (James et al., 2024).
- **References verified:** Price et al. (2023) couldn’t be found (its DOI belongs to an unrelated autism article); its citation in 17.4 now points to Lee et al. (2024), the verified study of anti-transgender legislation and mental health from Module 6. Moe, Perera-Diltz, & Rodriguez (2014) couldn’t be found (Parsons & Zhang, 2014, has no such chapter); entry and its three citations removed (17.3 policymakers need clinical expertise; 17.4 clinician letters carry more weight; 17.4 coordinated statements). Gorski (2019): the doc’s entry was a different Gorski article; now the activist-burnout article in *Ethnic and Racial Studies, 42*(5). NCTE (2024) entry → James, Herman, Durso, & Heng-Lehtinen (2024). 17.1 attributed the ACA Advocacy Competencies to Ratts et al. (2016), which is the Multicultural and Social Justice Counseling Competencies; citation now Toporek & Daniels (2018). Perez-Brumer (2015), Ratts (2016), Singh (2016), Singh, Appling, & Trepal (2020), and Baker (2021) checked against Crossref; italics restored throughout.
- **Flagged to Cort:** the three claims left uncited after removing Moe; Goodrich & Luke (2015), a group counseling book, cited in 17.1 for “the single most common barrier to clinician advocacy is the belief that it is someone else’s job,” which it doesn’t appear to address.

## Module 18 built: Taking Care of Yourself While Doing This Work (2026-12-06)

Built from Chapter 18 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m18_structure.py` and `tools/m18_edit.py`. The new export had no changes before Chapter 18.
- **Lessons (seven):** 18.1 the costs of being the only one; 18.2 structural self-care, the supervision gap, supervisee readiness; 18.3 conflicting beliefs, consultation culture; 18.4 training arc, supervising trans clinicians, consultation over hallway questions; 18.5 consultation structures, caseload management, boundary-setting; 18.6 bearing witness to political harm, using supervision and consultation; 18.7 the long game, permission to set limits, individual practices. Tanya is the opening; the Chapter Summary and the final box are the closing. A heading “## Taking Care of Yourself While Doing This Work” (the module title) was added over the three introductory paragraphs, which had none.
- **Course framing:** importer handled “this chapter/book”; also “the purpose of this entire book” → course; “among the readers of this course” → learners; “one book, one training” → “one course”; “appeared in the Introduction” → “appeared in Before We Begin” (where the principle is).
- **Callouts:** Supervisory Language, Advocating for Consultation Structures, and the two boundary-setting lines are `script` boxes (labels unglued; the explanation after the supervisory language is a regular paragraph). The closing “best version of this module’s advice” box is `takeaway`. The boundaries-you-can-set sentence is a bulleted list. “Appendix C” in the training table links to the practice audit page.
- **Facts corrected (Cort’s standing instruction):** 18.6 named “the Association for LGBTQ+ Issues in Counseling (ALGBTICAL)”; the ACA division has been the Society for Sexual, Affectional, Intersex, and Gender Expansive Identities (SAIGE) since April 2020 (formerly ALGBTIC). 18.3 cited AAMFT (2023); the current AAMFT code took effect January 1, 2015, so the citation and entry are 2015.
- **References verified:** Price et al. (2023) couldn’t be found (its DOI belongs to an ADHD article); Gonzalez et al. (2024) couldn’t be found (its DOI belongs to a coparenting meta-analysis, and no matching article exists). In 18.6 their citation is now “(Lee et al., 2024; Insalaco & Stamm, 2026)”: Lee et al. is the verified legislation study from Module 6, and Insalaco & Stamm (*International Journal of Transgender Health, 27*(6); online 2025) studies distress in clinicians providing gender-affirming care, which supports “effects that extend to the clinicians.” Smith et al. (2022) couldn’t be found; removed from 18.1. Burnes et al. (2010) author list now matches the verified Module 7 entry (Scofield, T. R., in place of “Hermann, V. W.”). Barnett & Molzon, Branson, Bressi & Vaden, Craig & Sprang, Figley, Hernández et al., Maslach & Leiter, Maslach et al., McCann & Pearlman, Purdie-Vaughns & Eibach, and Sue et al. (1992) checked against Crossref; italics restored throughout.
- **Sources replaced at Cort’s request (December 6, 2026):** three citations in 18.1 didn’t fit their claims. “They outsource that discomfort to you”: Shelton & Delgado-Romero (2011), on clients’ experiences of microaggressions → Kanter (1977), the founding study of tokenism. The expectation to serve as an informal educator: Purdie-Vaughns & Eibach (2008), on intersectional invisibility → Padilla (1994), on “cultural taxation” of ethnic minority faculty, and Rodríguez, Campbell, & Pololi (2015), on the “minority tax” in academic medicine. Shared-identity therapists’ heightened connection and distress: Branson (2019), a general vicarious-trauma review, and Hernández et al. (2007), on vicarious resilience → Tosone, Nuttman-Shwartz, & Stephens (2012), on shared trauma. All four checked against Crossref. Hernández et al. stays as the source for vicarious resilience in 18.7; Shelton & Delgado-Romero, Purdie-Vaughns & Eibach, and Branson entries removed.
- **Narration:** SAIGE added to `SAY_AS_WORD` (“Sage”).

### Module 17 sources added at Cort’s request (December 6, 2026)

- The three claims left uncited when Moe et al. (2014) was removed now have sources, each checked against Crossref or the publisher: 17.3 “the conversations happen anyway; they just happen without clinical evidence” → Oliver et al. (2014), a systematic review finding that contact with experts is a leading facilitator of policymakers’ use of evidence; 17.4 a licensed clinician’s letter versus a general constituent letter → Fitch, Goldschmidt, & Cooper (2017), the Congressional Management Foundation’s surveys of congressional staff showing individualized, informed constituent messages outweigh form messages; 17.4 a coordinated statement from many professionals → Nelson & Yackee (2012), showing that coalition comments in federal rulemaking shift policy more than lone comments.
- 17.1 “the single most common barrier to clinician advocacy is the belief that it is someone else’s job (Goodrich & Luke, 2015)” → “a common barrier … (Kozan & Blustein, 2018).” Goodrich & Luke is a group counseling book and didn’t address it. Kozan & Blustein’s interviews with practicing counseling psychologists found advocacy treated as outside their role among the barriers, with institutional barriers the most critical, so no source supports “the single most common.” The matching key point now reads “A common barrier.” Goodrich & Luke entry removed.

## Module 19 built: The Body as Canvas (2026-12-06)

Built from Chapter 19 of “Copy of Beyond Acceptance,” plus the Part Five introduction. Edits scripted in `tools/m19_structure.py` and `tools/m19_edit.py`. The new export had no changes before Part Five.
- **Part Five page** (`content/pages/part-5.md`): the Part Five introduction with course framing: “this book hasn’t yet said” → course (importer); “The four chapters” → modules; Chapter 19–22, 4, 5 → Module (importer); “This is the chapter no other book in this space contains” → “This is the module no other course in this space contains”; “The chapter provides a framework” → module.
- **Lessons (eight):** 19.1 beyond medical milestones and the daily negotiation; 19.2 clothing and presentation; 19.3 hair and transmasculine clients; 19.4 transfeminine clients, Danielle and Marcus; 19.5 why two vignettes through when knowledge becomes assumption; 19.6 adornment and embodiment without medical transition; 19.7 presentation labor, movement, the mirror, joy; 19.8 the clinical framework and what clinicians commonly miss. Skye is the opening; the Chapter Summary is the closing (“This chapter is the foundation” → module; “The chapters that follow” → modules).
- **Course framing:** “Chapters 4 and 5 of this book do the same” → “Modules 4 and 5 do the same”; “if those chapters represent” → modules; “the first chapter in Part Five” → module; “A reader who has absorbed this chapter” → “A learner who has absorbed this module”; “the clinical knowledge the book is asking her to develop” → course; “The knowledge in these chapters” → modules; “this book asks you to hold” → course (importer). Cross-references checked: Module 15’s three-question test, Module 9 intersectionality, Module 14’s safe anchor mapping and “when to pause,” and Module 5’s gender euphoria all exist.
- **Structure:** vignette boxes are `case`; the hair-styling dialogue is an “In session” script box. Danielle’s and Marcus’s stories (one table cell in the doc, divided by a rule) are separate case boxes under added `### Danielle` and `### Marcus` subheads, and the commentary after Danielle’s story (“The therapist has, without intending to…”) is a regular paragraph, since it isn’t part of the vignette. Added subheads “When Hair Loss Is Recognition” (19.3) and “Scalp Hair Loss” (19.4) to keep screens a readable length. Bold lead-ins on binding, tucking, packing, and padding. The mirror questions and assessment questions are bulleted lists. “What This Means in the Room” box split into its two paragraphs. “(APA, 2015)” spelled out on first use, since the module also cites the American Psychiatric Association.
- **Facts corrected (Cort’s standing instruction):** 19.4 said facial hair is “often the single most dysphoria-inducing feature for transfeminine clients: more distressing than voice, more distressing than bone structure, more distressing than any other feature that estrogen cannot change (Bradford et al., 2019).” Bradford et al. don’t compare features; they report that hair removal is the most commonly pursued gender-affirming medical intervention among transfeminine people. Now: “Facial hair is often one of the most dysphoria-inducing features for transfeminine clients, and one that estrogen cannot change. Hair removal is the most commonly pursued gender-affirming medical intervention among transfeminine people (Bradford et al., 2021).”
- **References verified:** Peitzmeier et al. (2017): the fifth author is Kimberlynn Acevedo, not S. Reisner; corrected. Bradford et al. was published online in 2019 and in print in 2021 (*Journal of Dermatological Treatment, 32*(6)); entry and citations now 2021, matching how print years are used elsewhere. 19.7’s restroom health consequences cited the 2022 USTS Early Insights report, which doesn’t report them; now cites the 2015 USTS (James et al., 2016) alongside Herman (2013), which reported dehydration and urinary tract and kidney infections. Austin et al. (2022), Herman (2013), and Jacobsen & Devor (2022) checked against Crossref or the publisher; the rest reuse verified entries from earlier modules.
- **Resolved at Cort’s request (December 6, 2026):** 19.1’s swimming and warm-weather losses cited the 2022 USTS Early Insights report, which doesn’t cover them; now cites Caudwell (2020), on transgender and nonbinary people’s experiences of public swimming pools, and Lightner et al. (2024), a systematic review identifying gyms, locker rooms, and swimming pools as barriers to physical activity (both checked against Crossref). 19.4 “Neither is typically covered by insurance” → “Insurance coverage for either is inconsistent: it varies by plan and state, and many clients pay out of pocket.”

## Module 20 built: Creative Expression and Identity Work (2026-12-06)

Built from Chapter 20 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m20_structure.py` and `tools/m20_edit.py`. The new export had no changes before Chapter 20.
- **Lessons (seven):** 20.1 creativity as clinical territory and the rehearsal function; 20.2 art-making and the body; 20.3 writing, poetry, and music; 20.4 drag and cosplay; 20.5 recognizing creative expression as clinical material; 20.6 cultural context; 20.7 avoidance versus processing, art therapy scope, treatment planning. The drag vignette is the opening; the Chapter Summary and its closing box are the closing (“The framework this chapter offers” → module). The reflection questions (one box in the doc) are the wrap-up’s reflection list.
- **Course framing:** “Part Five of this book challenges that assumption across four chapters” → “this course … four modules”; the importer handled “this chapter,” “this book,” and “Chapter 14” (Module 14’s somatic section exists).
- **Structure:** four clinician–client dialogues are “In session” script boxes (the escaped “\[long pause\]” cleaned up). The three “Caution:” boxes keep their titles (“Interpretation vs. exploration,” “Assumptions about drag and identity,” “The pathologization trap”); the first one’s two paragraphs, glued in the doc, are separated. Bold lead-ins on the drag, cosplay, framework, avoidance, and treatment-planning lists.
- **References verified:** Duggan (2022) had the wrong journal and DOI (*Journal of LGBT Youth*, 10.1080/19361653.2020.1844572, which doesn’t resolve). The article is “‘Worlds… [of] contingent possibilities’: Genderqueer and trans adolescents reading fan fiction,” *Television & New Media, 23*(7), 703–720, https://doi.org/10.1177/15274764211016305; entry corrected. Austin et al. (2022) was in the list but never cited; removed. Bailey (2011), Bailey (2014), McAdams (2001), McAdams & McLean (2013), and McInroy & Craig (2018) checked against Crossref; DOI added for Bailey (2011); the rest reuse verified entries.

## Module 21 built: Digital Identity and Online Spaces (2026-12-06)

Built from Chapter 21 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m21_structure.py` and `tools/m21_edit.py`. The new export had no changes before Chapter 21.
- **Lessons (seven):** 21.1 the internet as gender laboratory, names, pronouns, and avatars; 21.2 community, coming out online, the information pipeline; 21.3 the comparison trap and online risks; 21.4 the split self, parasocial relationships, platforms; 21.5 working with parents; 21.6 the five-question framework, integration, generational differences; 21.7 avoidance, your own digital literacy, returning to Kai. Kai is the opening; the chapter has no summary, so the closing is the final box (“This is the clinical task of this chapter” → module). A heading “## Digital Identity and Online Spaces” was added over the introductory paragraphs. Reflection questions have a standard intro (the doc has none).
- **Headings:** the chapter uses `##` sections and `###` subsections; the importer flattened both to `###`, so levels were restored.
- **Course framing:** “faster than any book can track” and “faster than a book can track” → course; the importer handled “this chapter” and “in this book.”
- **Structure:** seven dialogues (clinician, client, parent, Kai) are “In session” script boxes (the escaped “\[pause\]” cleaned up); Dara’s story is a case box; “A Note on Currency” box’s two paragraphs, glued in the doc, are separated.
- **Facts corrected (Cort’s standing instruction):** 21.1 said the Trevor Project’s 2022 survey “found that online spaces were a primary source of community and identity-relevant information, and that youth who had access to affirming online spaces reported lower rates of attempting suicide.” The report links lower suicide-attempt rates to access to LGBTQ-affirming spaces in general and lists online communities among sources of joy; it doesn’t call online spaces a primary source. Now: “found that those with access to LGBTQ-affirming spaces reported significantly lower rates of attempting suicide, and respondents named online communities and support among their sources of joy.” 21.5’s similar sentence now says youth with access to LGBTQ-affirming spaces reported lower suicide-attempt rates, “and for many young people, online spaces are where that affirmation is available (Austin et al., 2020).” 21.5 described Turban et al.’s data as “national CDC Youth Risk Behavior Survey data”; it’s from the 16 states that asked about gender identity, so “national” → “in 16 states.”
- **References verified:** “Advocates for Trans Equality (2024), Report on the experiences of Black respondents” was cited for the 92,000-respondent harassment findings, which are in the Early Insights report; citation now James et al. (2024), the verified entry. Hammack & Manago: the doc’s DOI (10.1037/amp0001180) belongs to a different article; the paper is “The psychology of sexual and gender diversity in the 21st century: Social technologies and stories of authenticity,” *American Psychologist, 80*(3), 375–388 (2025; online 2024), https://doi.org/10.1037/amp0001366; entry and citation corrected. Herrmann et al. (2024) pages 127–142 → 36–49. Austin et al. (2020) DOI corrected to 10.1080/15532739.2019.1700202. Craig & McInroy (2014), Craig et al. (2021), Fardouly & Vartanian (2016), Fox & Ralston (2016), McInroy & Craig (2015), and Turban et al. (2022) checked against Crossref.

## Module 22 built: Gaming and Interactive Media as Therapeutic Tools (2026-12-06)

Built from Chapter 22 of “Copy of Beyond Acceptance.” Edits scripted in `tools/m22_structure.py` and `tools/m22_edit.py`. The new export had no changes before Chapter 22. This completes all 22 modules.
- **Lessons (eight):** 22.1 gaming and the gender diverse community, why games matter; 22.2 character creation and the safe playground; 22.3 masculinity through play; 22.4 femininity through play; 22.5 narrative games and multiplayer spaces; 22.6 the framework for clinicians and quick reference; 22.7 practical exercises; 22.8 avoidance, what you need to know, the limits of representation. The Kai and David vignette is the opening; the Chapter Summary and the final box are the closing. Reflection intro is the doc’s italic line; question 8 “discussed in Chapter 5” → Module 5.
- **Course framing:** “a departure from the rest of the book” → course; “This isn’t a chapter about gamification” → module; “this entire book has been building” → course; the importer handled the rest.
- **Cross-references corrected:** narrative therapy and the modalities are in Module 14 (“Chapter 12” → Module 14, twice); “themes explored in depth in Chapter 8” (intersectionality and visibility) → Module 9. Module 5 (joy), Module 9, and Module 6 references were already right.
- **Structure:** added subheads to keep screens readable: “The Stories Behind the Numbers” (22.1), “Arthur Morgan,” “Kratos,” “Tyler Ronan and Abby Anderson” (22.3), “Ordinary Feminine Experience” (22.4). The four intake questions are a bulleted list; bold lead-ins on the relevance patterns, integration approaches, and avoidance questions; “euphoria Mapping” / “euphoria mapping.” capitalized and made a subhead and lead-in; “Objective:” bolded in each exercise.
- **Facts corrected (Cort’s standing instruction):** 22.3 said academic research “described this arc as one of the most nuanced explorations of masculine growth in any interactive medium (Conway, 2020; Morgan, 2021).” Conway analyzes the series’ toxic masculinity, and Morgan argues the 2018 game invites players to question hegemonic masculinity; neither ranks it. Now: “Academic analyses have examined how the series moves from celebrating that rage to questioning it (Conway, 2020; Morgan, 2020).” GLAAD (2024) figures checked against the report (17%, 23–28% under 35, genres, 36%/41%, 50%, 75%): all correct.
- **References verified:** “Parkin (2024), How video games became a safe space for trans teens, *The New York Times*” couldn’t be found; the Anna Anthropy, Nora Vind, and *Stardew Valley* stories are from Zachary Small’s *New York Times* article “Video Games Let Them Choose a Role. Their Transgender Identities Flourished” (December 2023; republished by the NYT International Weekly January 21, 2024). Citations → (Small, 2023); the day and URL couldn’t be confirmed. McKenna et al.: the doc listed the wrong coauthors and DOI; corrected to McKenna, Wang, Williams, McGregor, & Boskey, *Journal of LGBT Youth, 21*(1), 29–49 (2024; online 2022), https://doi.org/10.1080/19361653.2022.2144583. Whitehouse et al. (2023): wrong coauthors and journal; corrected to Whitehouse, Hitchens, & Matthews, *Entertainment Computing, 47*, Article 100584. Han & Ho: in print 2026, *Games and Culture, 21*(5), 1088–1110; citations 2026. Morgan’s thesis was awarded in 2020 (not 2021). Thorson’s post is dated November 6, 2020. Conway (2020), Lolansen et al. (2025), and McPhail (2025) checked against Crossref. Hendricks & Testa (2012) and Meyer (2003) were listed but never cited; removed.
- **Narration:** “GLAAD” → “Glad,” “XIV” → “fourteen,” and “II” → “two” added to `SAY_AS_WORD`.
- **Flagged to Cort:** the opening client is named Kai, the same name as Module 21’s sixteen-year-old (this Kai is twenty-four, with a therapist named David). Learners may assume they’re the same person.

### Character renames (Modules 21 and 22)

At Cort’s request, two case figures named Kai were renamed so the name isn’t reused across modules. Module 21’s sixteen-year-old client is now Ellis (lesson text, the opening case, case return, practice and check items; `m21_structure.py` renames it in `common()`). Module 22’s twenty-four-year-old client is now Wren (module.yml opening and case return). The Kai in Modules 9, 14 and 16 is unchanged.

## Appendices B and D (site pages)

Built by `tools/appendix_structure.py` from raw imports in `source/appx/` (doc lines 10436–10855 and 11115–11177). Rendered as `appendix-b.html` and `appendix-d.html`, linked from the home page, Module 3 lesson 1 (after the form design note) and Module 14 lesson 11 (after the quick-reference table; the link is in `m14_edit.py`).

Structure:
- Appendix B: field labels shown as boxed field mock-ups; checkbox options as lists; blanks drawn as a line with hidden “(blank to fill in)” text for screen readers; disclosure grid header row fixed; the front desk script set as a script callout; lead sentences of the three EHR principles and the two form-language principles bolded.
- Appendix D: the four-column table is split into one section per modality (Key Adaptation, Watch For, Strength), because the export ran each cell’s items together and long lists in table cells don’t read well on a phone or with a screen reader. Item text is unchanged apart from the split. Mid-Session Quick Check questions and the three integration principles bolded.

Course framing and cross-references:
- B: “(see Module 19)” for online spaces → Module 21.
- D: “see Module 12” → Module 14; “the clinical depth in the chapter” → “in Module 14”; “photocopied” → “printed”.

EHR facts corrected against vendor documentation (December 2026):
- SimplePractice: the book said pronouns need a custom field, the built-in gender field is a limited option set, and there’s a separate “Billing Name” field. SimplePractice has a free-text Gender Identity field (gender identity and pronouns, 140 characters, available on the Client Portal demographics form), a “What name do they go by?” field that replaces the legal first name in reminders and emails, and superbills/claims keep the legal name. Paragraph and limitation note rewritten to match.
- TherapyNotes: “Nickname” was renamed Preferred Name in 2019; since release 5.8 (December 2022) the preferred name shows first everywhere and appears in reminders and the portal, and there’s a Pronouns field shown on the chart, plus Birth Sex, Gender Identity, and Sexual Orientation fields. Paragraph rewritten; the limitation now says some auto-generated documents may use the legal name (reminders no longer do).
- Jane: pronouns have a built-in field (shown on profile, chart, appointment panel), not custom fields; financial documents keep the legal name.
- Epic/enterprise: “SOGI fields as part of Meaningful Use requirements” replaced. SOGI fields came in through federal certification; the HTI-5 final rule (2026) removed sexual orientation, gender identity, name to use, and pronouns from required certification data elements. Advocacy sentence now asks for the fields to stay active. “As of the time of writing” → “as of December 2026”.

## Final assessment

`content/final-assessment.yml`, Claude-written: 44 questions, two per module, drawn from each module’s takeaways and lessons, checked against every module’s lesson checks, practice scenarios, and knowledge-check questions so none is repeated. Correct options were rebalanced so they aren’t usually the longest choice (5 of 44 are). Pass mark 80%, matching the module knowledge checks.

## Practice audit: telehealth version (December 6, 2026)

At Cort’s request, Appendix C now has two versions: `practice-audit.html` (physical office, unchanged) and `practice-audit-telehealth.html`. The telehealth page is built from `practice-audit.yml` plus `content/practice-audit-telehealth.yml`:
- Domain 1 (Physical Environment and Waiting Area) is replaced by a Claude-written domain, Virtual Environment and Telehealth Platform, with seven items so the 68-item scoring bands still apply. Needs Cort’s review.
- Domain 4, item 3: “including what name to use when calling the client in a shared waiting room” → “including which name appears in the virtual waiting room, session links, and calendar invitations.”
- Domain 8, item 1: “(posted in the office, on the website, or included in intake materials)” → “(on the website, in the client portal, or included in intake materials).”
- Subtitle gains “, Telehealth Version.”
Each version saves separately (`ba-audit-full` and `ba-audit-full-tele`). A switcher at the top links the two and tells hybrid practices to complete the office version and add the telehealth Domain 1.

## Module 3 audit step: telehealth version (December 7, 2026)

The Module 3 practice audit step now opens with “Where do you see clients?” (Physical office / Telehealth only). The telehealth version comes from `audit.telehealth` in Module 3’s module.yml (editable in Pages CMS under the module’s Practice audit, “Telehealth version”):
- Domain 3, Physical Space, is replaced by Virtual Space, four Claude-written items: chosen name in the virtual waiting room and on screen; your display name with pronouns and a background with an inclusion indicator; a privacy check at the start of each session; links and reminders sent only to a contact method the client has confirmed is safe. Needs Cort’s review.
- Front Desk item 3, “Staff know not to call legal names across the waiting room,” → “Staff know which name appears in the virtual waiting room, session links, and calendar invitations.”
- The full-audit card links each version to its matching Appendix C page.
Answers save separately (`ba-audit-m3` and `ba-audit-m3-tele`); the chosen version is kept in `ba-audit-version`. All `ba-` keys already travel with Save progress and transfer codes.

## Afterword (December 7, 2026)

Built by `tools/afterword_structure.py` from doc lines 9898–9977 (raw copy in `source/appx/afterword.md`) into `content/pages/afterword.md`, rendered as `afterword.html` (kicker “Afterword · From Cort Craven,” title “The Ongoing Work”). Linked from the final assessment page, the home page’s final assessment card, and the Next link on Module 22’s wrap-up (which now points to the final assessment).

Course framing:
- “You have read this book.” → “You have finished this course.”
- “You opened the cover, and you stayed.” → “You started, and you stayed.”
- “this book has made you ready. No book does that.” → “this course … No course does that.”
- “after you close this cover” → “after you finish this course”; “a flaw in the book” → “in the course”; “what is in these pages” → “these modules”.
- “In the Author’s Note, I told you … the population this book is about” → “In Before We Begin, … this course is about.”
- “I wrote this book so that” / “I also wrote this book because” → “I built this course …”; “Not because you have read one book” → “completed one course”; “a framework from this book” → “this course”; “The book is finished.” → “The course is finished.”
- “(a history I traced in the opening chapters of this book)” → “(a history traced in Module 1)”.

Structure: “———” dividers became section rules; the last line, “Your clients are brave. Be worthy of their courage.”, is a pull quote; one 112-word paragraph split at a sentence break.

Flag for Cort: the doc italicizes “*before they walk through your door, not because you owe them perfection but because they deserve*”, starting and ending mid-phrase, which looks like an artifact of the doc repair. The site shows that sentence without italics. If you meant emphasis on a word, tell me which.

## Open content flags resolved (December 7, 2026)

Lesson files are the master copy now; the old `mNN_structure.py` / `mNN_edit.py` scripts don’t include these edits.

- **Module 1 (1.2), intersex prevalence.** “estimated at roughly 1.7% of the population, comparable to the frequency of red hair (Blackless et al., 2000)” → “Estimates range from about 0.02% to 1.7% of the population, depending on which conditions are counted (Blackless et al., 2000; Sax, 2002). The higher figure, comparable to the frequency of red hair, includes conditions that many clinicians don’t classify as intersex.” Sax (2002), *Journal of Sex Research* 39(3), 174–178, added (Crossref).
- **Module 2 (2.1), NASW 1.05.** “The 2017 revision explicitly names gender identity and gender expression” → “Since its 2008 revision, the code has explicitly named gender identity and expression.” NASW’s history page credits the 2008 revision with adding gender identity; the 2017 revision dealt mainly with technology.
- **Module 2 (2.3), early Standards of Care.** The gatekeeping-era SOC was cited as Coleman et al. (2022), the SOC-8. Now Walker et al. (1985), the published first edition (*Archives of Sexual Behavior* 14(1), 79–90; authors from the HBIGDA founding committee, since Crossref lists none). Coleman (2022) stays for its other citations.
- **Module 7 (7.6), Persons.** The nonexistent Persons, Hong, & Guthrie (2018) chapter → Persons (2008), *The case formulation approach to cognitive-behavior therapy* (Guilford). Sentence now describes what the book does: an individualized formulation built from all of a client’s problems.
- **Module 8 (8.7), collective grief.** Added Kelly, Lubitow, Town, & Mercier (2020), “Collective trauma in queer communities,” *Sexuality & Culture* 24(5), 1522–1543, beside Singh (2018).
- **Module 11 (11.2), AMA.** The American Medical Association was named with no citation; now cites its June 15, 2021 press release opposing restrictions. Added: in February 2026 the AMA said surgery for minors should generally be deferred to adulthood while reaffirming support for gender-affirming care (Gaffney, 2026, *STAT*).
- **Module 12 (12.3), dysphoria and dissociation during sex.** The three claims left uncited after Bauer et al. was removed now cite Martin & Coolhart (2022), *Sexual and Relationship Therapy* 37(1), 82–99, and (for dissociation) Sigurdsson & Cardeña (2024), *Journal of Trauma & Dissociation* 25(5), 561–581.
- **Module 13 (13.1).** White Hughto et al. (2015), “Transgender stigma and health,” was listed but uncited; now cited for systemic harm beside James (2016) and Wirtz (2020). The USTS statistics flagged earlier had already been corrected.
- **Module 14 (14.6), post-surgical body integration.** Bränström & Pachankis (2020) (corrected in August 2020; it doesn’t address body integration) → Owen-Smith et al. (2018), *Journal of Sexual Medicine* 15(4), 591–600, on surgery and body-gender congruence and body image satisfaction. Bränström and the uncited Bockting et al. (2013) removed from the list.
- **Already resolved, confirmed:** Modules 6–10 citation fixes (synced), Module 13 USTS figures, Module 15 specialists claim (Stryker et al., 2022) and Shelton citation, Module 16 uncited entries, Module 17 Goodrich & Luke, Module 22 Kai.
- **Still Cort’s call:** 14.2’s closing Clinical Note repeats the “double benefit” point (wording, not accuracy); the Afterword italics.

## Appendix E: Advocacy Self-Assessment (December 7, 2026)

Built by `tools/appendix_e_structure.py` from doc line 11178 to the end (raw copy in `source/appx/e.md`) into `content/advocacy-assessment.yml`, rendered as `advocacy-assessment.html` with `templates/advocacy_assessment.html`. All 37 items, the scale, intros, callouts, and reflection prompts are Cort’s wording.

Course framing and cross-references:
- “(see Ch. 3)”, “(see Ch. 4)”, “(see Ch. 6)” → Module 3, 4, 6. “(see Ch. 14)” (diagnosis, documentation) → Module 16.
- Clinical Note: “a companion to Chapter 17” → “Module 17”; “the chapter provides” → “the module provides”. A “Go to Module 17” link added after it.
- “Chapter 17 makes the case” (Section 3 intro) → “Module 17”; “Chapter 18 addresses this dynamic” (tokenization note) → “Module 18”.

Structure: the four-column checkbox tables became one question per item, rated Not Yet / Developing / Consistent, with a separate Priority checkbox. The Name / Date / Practice / License Type lines became optional fields for the printed copy. Pattern questions 1–3 get text boxes; the four next-step lines, the accountability question, and the reassessment date get fields. A results table and a list of the learner’s priorities were added (Claude-written labels), and the page notes when more than five priorities are marked, following the doc’s own “more than four or five” advice. Saved as `ba-advocacy`.

Linked from the home page’s Tools and references band (now five items; the last spans both columns) and from a card on Module 17’s self-assessment step (`audit.full_link` in module.yml; Claude-written description).

## Wording calls and link check (December 7, 2026)

- **14.2:** cut the sentence after the behavioral activation table that repeated the “double benefit” point from the Clinical Note above it (“But for your client, these activities carry a double benefit: mood elevation from pleasurable engagement and identity consolidation from gender affirmation.”). Cut only.
- **Afterword:** the stray italics in “before they walk through your door, not because you owe them perfection but because they deserve” are now on *before* alone (Cort asked Claude to settle it).
- **Reference lists now link their URLs and DOIs** (`link_urls()` in build.py).
- **Link check** (`tools/checks/links.py`; outside links checked by the manual “Check links” GitHub workflow, with DOIs checked against the DOI registry because publishers block automated requests). Internal links: 0 broken. Fixed:
  - ACA Code of Ethics (Modules 2, 10, 15, 16, 17, 18): the old PDF addresses now 404 → https://www.counseling.org/resources/ethics.
  - ACA Advocacy Competencies (Module 17): → https://www.counseling.org/resources/competencies.
  - Herrmann et al. (2024), Module 21: the DOI didn’t exist (…2023.2260569) → 10.1080/26895269.2023.2252410 (Europe PMC).
  - HRC fatal violence reports: Module 6’s 2024 report and Module 9’s 2023 report now link to their year pages; Module 9’s title corrected from “gender-diverse” to “gender-expansive,” Module 6’s gains “in 2024.”
  - Left as is: weather.com (Quick exit) and Maddy Thorson’s Medium post refuse automated requests but load in a browser; the Congressional Management Foundation report page answers automated requests with 404 but is current in search results.

## Detransition accuracy, Module 16 lesson 9 (December 8, 2026)

Cort asked for this after noting that a client of his detransitioned because their gender turned out to be more fluid. “Detransition is rare” was supported only by surgical regret figures (Bustos et al., 2021, about 1%) and the 2022 USTS satisfaction figure. Turban et al. (2021, *LGBT Health*, 8(4), 273–280; checked against Crossref and PubMed) found that 13.1% of 2015 USTS respondents who had pursued gender affirmation had detransitioned at some point; 82.5% of them named an external factor and 15.9% an internal one, including uncertainty or change in gender identity.

- The lesson’s opening sentence now says regret is rare (Cort’s supporting sentences unchanged), followed by Claude-written sentences on detransition and the Turban findings, then Cort’s text resumes at “Many of those who detransition…”.
- Key point “Detransition is rare; surgical regret runs about 1%. / External pressure drives much of it.” → “Regret is rare; surgical regret runs about 1%. / Detransition is more common, and external pressure drives most of it.”
- Takeaway in module.yml updated to match. Turban et al. (2021) added to the reference list.
- The pre-course quiz’s detransition question was rewritten the same day to separate regret from detransition and to include shifts toward a more fluid or nonbinary identity.

## December 11, 2026: site hidden from search engines

At Cort's request, until his license is granted (about a month). `HIDE_FROM_SEARCH = True` in build.py puts `noindex, follow` on every page, drops canonical links, empties sitemap.xml, and removes the Sitemap line from robots.txt. robots.txt still allows crawling so search engines can read the noindex tags. To reopen: set `HIDE_FROM_SEARCH = False`, push, then submit the sitemap in Google Search Console.

## Learner support and a crisis-line correction (December 13, 2026)

- **13.8, time-sensitive claim corrected (Cort approved the wording):** “the 988 Suicide & Crisis Lifeline, which has capacity to serve LGBTQ+ callers” → “the 988 Suicide & Crisis Lifeline (its specialized LGBTQ+ youth option ended in July 2025)”, and the Trans Lifeline entry now gives its hours (“weekdays 1 to 9 PM Eastern”). Sources: SAMHSA ended the 988 “Press 3” LGBTQ+ youth option on July 17, 2025 (NPR, NBC News, KFF reporting); Trans Lifeline’s hotline page lists Monday to Friday, 10 AM to 6 PM Pacific, and no nonconsensual active rescue (checked December 13, 2026).
- **Before We Begin:** new Claude-written section “Taking care of yourself” in `content/pages/before-you-begin-guide.md` (988, Trans Lifeline, The Trevor Project, and a pointer to Module 18). Trevor Project details from its Get Help page (24/7; 1-866-488-7386; text START to 678-678). Recheck all three before relying on them; hours and options change.
- **Content notes** (`content_note:` in module.yml, shown on the overview with a link to that section) for Modules 6, 8, 13, and 16; `updated:` bumped to 2026-12-13 for those modules. `START` added to `SAY_AS_WORD` so narration doesn’t spell it out.

## ACA Code of Ethics: 2014 → 2027 (December 14, 2026)

Cort supplied the 2027 ACA Code of Ethics PDF (“As approved by the ACA Board of Directors”) and asked for the course to follow it. Note: as of this date ACA’s ethics page (counseling.org/resources/ethics) still lists the 2014 code as current and has no public link to the 2027 code; confirm the publication URL and adoption date when ACA posts it, and update the reference entry if needed. Every cited standard was checked against the PDF.

- **Citations and references:** every (ACA, 2014) → (ACA, 2027) in Modules 2, 10, 15, 16, 17, 18; the reference entry in those six modules is now “American Counseling Association. (2027). *2027 ACA code of ethics.* https://www.counseling.org/resources/ethics”. The 2014 variant pair was removed from `content/reference-choices.yml` (no variants remain). `updated:` bumped to 2026-12-14 for the six modules.
- **Renumbered standards:** A.11.a/A.11.b → A.10.a/A.10.b (2.1 heading and key point); A.7.a → A.6.a (17.1 and the Module 17 quiz question); the 16.10 code box said “Standard H.1.b” for law–ethics conflicts, which was already wrong under 2014 (I.1.c); now J.1.c. The A.1.a quote is unchanged in 2027.
- **2.1 C.5 quote box** replaced with the 2027 text (adds “Counselors promote fairness and equity for all…”, drops the list of who is protected).
- **Cort approved these wording changes (December 14, 2026):**
  - 2.1 C.5 paraphrase: dropped “against prospective or current clients.”
  - 2.1 C.2.a: competence basis now matches 2027 (“education, training, supervised and professional experiences, and professional credentials”); added “Read alongside Standard A.10.a, which expects counselors to acquire the knowledge and skills a specific practice requires,” because the 2014 C.2.a sentence on multicultural competence that supported the duty to expand competence is gone.
  - 17.1: “The ACA identifies advocacy as a core professional value and requires counselors to address barriers…” → “The ACA lists promoting social justice as a core professional value, and Standard A.6.a directs counselors, when appropriate in their professional judgment, to advocate at individual, group, institutional, and societal levels to address barriers (ACA, 2027).”
  - 16.10: added two sentences after the ACA law–ethics paraphrase: the code permits following the law when the conflict can’t be resolved; 2027 adds attorney consultation and drops the 2014 condition “acting in the best interest of the client.”
  - Module 2 quiz explanation: “The 2014 ACA Code” → “The 2027 ACA Code.”
- **Not changed, for Cort to decide:** the 17.1 “Cross-Licensure Principle” callout (“Your ethical code does not merely permit advocacy. It requires it.”) reads more strongly than 2027 A.6.a’s “when deemed appropriate in their professional judgment.” Possible new citations not yet added: C.7.c (harmful practices) in 16.8, A.3/A.10.b documentation of values efforts in Module 2, H.5.d website accessibility in Module 3, A.1.b and H.9.b–c AI consent in Module 21. The Google Doc (archive for built modules) still cites 2014.
