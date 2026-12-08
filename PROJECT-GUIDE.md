# Beyond Acceptance: project guide

Read this first in any new chat about the Beyond Acceptance course site. It covers where everything lives, the decisions already made, how a module gets built, and the traps that have already been hit once.

Last updated: December 6, 2026.

## What this is

A free, self-paced web course for therapists on affirming care for transgender and nonbinary clients, created by Cort Craven. The content comes from Cort's manuscript in Google Docs (22 chapters in five parts, plus appendices). It is published as a course only and will never be a book.

## Where everything lives

| What | Where |
| --- | --- |
| Live site (what the tester uses) | https://learn.creativemodecounseling.com/ (the old notcraven.github.io/beyond-acceptance/ address redirects here) |
| GitHub repo (source of truth for the site) | https://github.com/notcraven/beyond-acceptance, branch `main` |
| Manuscript (source of the text) | Google Doc "Copy of Beyond Acceptance", ID `1S5amnm_rDSewfEMjuN5orv6kCN1WZqU3IsuoPJK2gqY` (since December 5, 2026; the original, `1C9Ht0VYtvg7eba_qr0H1DyeLCIJV0VmFgErt8GYk57w`, broke and is no longer used) |
| Claude preview of the site | https://claude.ai/artifact/BvEUKLGMU68PsuHpdZsGNx (artifact slug `586a1bb2-374b-4dc1-8220-0df196d1e825`) |
| Doc sync baseline | Project doc `claude/sync-baseline-doc-export.md` (the doc as of the last sync) |
| Saved material for modules | Project doc `claude/saved-material-for-modules.md` |
| Edit log and open flags | `tools/EDITORIAL-NOTES.md` in the repo |
| Cuts to Before We Begin | `tools/cuts-before-we-begin.md` in the repo |

Every push to `main` deploys to the live site in about a minute through `.github/workflows/pages.yml`. GitHub Pages is set to deploy from GitHub Actions, with the custom domain `learn.creativemodecounseling.com` set in repo Settings → Pages. DNS is a CNAME record at Porkbun (host `learn`, answer `notcraven.github.io`).

The course links back to the practice site from a yellow strip at the top of the header and from the footer, which opens with the Creative Mode Counseling logo (`assets/img/creative-mode-240.webp` and `-480.webp`, made from Cort’s doorway logo, December 7, 2026). The home hero no longer has a “Created by” byline. The practice site (repo `notcraven/cort-site`) links to the course from its footer on every page and from a “My course” card in Books & Tools on resources.html.

## Status

- **Live:** Before We Begin, Part One introduction, Module 1 (What You Need to Understand First), Module 2 (Your Ethical Obligations), Module 3 (Making Your Practice Affirming), Part Two introduction, Module 4 (Medical Literacy for Clinicians), Module 5 (Hormones and the Shift in Emotions), Module 6 (The Minority Stress Framework, eight lessons), Module 7 (When Gender Isn’t the Presenting Concern), Part Three introduction, Module 8 (Grief, Loss, and the Meaning of Time, eight lessons), Module 9 (Intersectionality in Practice, nine lessons), Module 10 (Family Systems and Relationship Work, nine lessons), Module 11 (Across the Lifespan, eight lessons), Module 12 (Sexuality, Intimacy, and the Body, eight lessons), Module 13 (Trauma-Informed Practice, ten lessons), Part Four introduction, Module 14 (Adapting What You Already Know, eleven lessons), Module 15 (When You Mess Up, seven lessons), Module 16 (The Diagnostic and Political Landscape, ten lessons), Module 17 (Advocacy as Professional Practice, six lessons, plus the advocacy self-assessment step), Module 18 (Taking Care of Yourself While Doing This Work, seven lessons), Part Five introduction, Module 19 (The Body as Canvas, eight lessons), Module 20 (Creative Expression and Identity Work, seven lessons), Module 21 (Digital Identity and Online Spaces, seven lessons), Module 22 (Gaming and Interactive Media as Therapeutic Tools, eight lessons), Glossary (60 terms from Appendix A), Practice audit (Appendix C, in two versions: `practice-audit.html` for physical offices and `practice-audit-telehealth.html` for telehealth-only practices), Intake Form Template (Appendix B, `appendix-b.html`), Modality Quick-Reference Table (Appendix D, `appendix-d.html`), Final Assessment (`final-assessment.html`), My progress page.
- **In development:** none. All 22 modules, the Afterword (`afterword.html`, from `content/pages/afterword.md`, written by `tools/afterword_structure.py`), and Appendices A–D are live; Appendix E, the 37-item Advocacy Self-Assessment, is `advocacy-assessment.html` (from `content/advocacy-assessment.yml`, written by `tools/appendix_e_structure.py`; its own template and a `data-adv` block in site.js; saved as `ba-advocacy`). Module 17’s self-assessment step is the chapter’s shorter 22-item checklist and links to it through `audit.full_link` (heading, text, label, href). The end of the course runs Module 22 wrap-up → final assessment → Afterword.
- **Appendices B and D:** reading pages built from `content/pages/appendix-b.md` and `appendix-d.md`, which `tools/appendix_structure.py` writes from raw imports in `source/appx/` (doc lines 10436–10855 and 11115–11177 as of the December 6, 2026 export). Rendered with `page.html` from a loop in `build.py`. Appendix B uses `{: .intake-field }` for field mock-ups and a `.blank` span (with hidden text) for fill-in lines. Appendix D’s table is split into one section per modality. The EHR notes in Appendix B were checked against vendor documentation in December 2026; recheck them when the doc changes. Linked from the home page, Module 3 lesson 1, and Module 14 lesson 11 (that link lives in `m14_edit.py`).
- **Final assessment:** `content/final-assessment.yml` (44 Claude-written questions, two per module, none repeated from lesson checks, practice scenarios, or knowledge checks; each carries `module:` for its section heading and review link). `templates/final.html` reuses the knowledge-check form (`data-quiz`, key `final`, pass 80) with two additions in `site.js`: `data-pass-msg` for the pass message, and `data-save-answers`, which keeps unsubmitted answers in `ba-answers-final` until submit. The best score is `ba-quiz-final`, and passing sets `final` in `ba-progress-v1`, so Save progress and transfer codes already carry it. `[data-final-status]` shows the result on the home page (after the curriculum) and My progress. When adding questions, keep the correct option from being the longest one most of the time.
- **Site is the master copy for built modules (December 5, 2026).** Cort edits Modules 1 to 22, Before We Begin, the part introductions, the glossary, and the practice audit directly in **Pages CMS** (https://app.pagescms.org, signed in with GitHub). Every save is a commit to `main`, which deploys and regenerates narration. The Google Doc is an archive for those. `SITE_MASTER` in `tools/sync_from_doc.py` makes the sync skip them (`--include-site-master` overrides it, for when Cort asks for doc edits to a built chapter to be pushed. First check `git log` for Pages CMS commits to those files; if there are any, ask before overwriting them. Sync only the chapters he names, using a merged export: the old baseline with just those chapters swapped in. Part Three's introduction sits between Chapters 7 and 8, so swap whole contiguous ranges to avoid duplicating it). Cort's how-to is `EDITING.md` in the repo. Claude no longer does humanizer passes.
- **Next up:** Cort revises each unbuilt chapter's voice by hand in the doc, then Claude builds its module from the doc using the recipe below, then adds the module to `SITE_MASTER` and reruns `python tools/make_pages_cms.py` so it appears in the editor. See `tools/EDITORIAL-NOTES.md` for anything still open.
- **Practice audit:** Module 3 has an extra step, “Your practice audit” (the chapter's 27-item checklist, from `audit:` in its module.yml), and links to the full 68-item Appendix C tool. Both use `templates/_audit.html` and the audit code in `site.js`, and save to `ba-audit-m3` and `ba-audit-full` in localStorage, which Save progress already covers. The telehealth version of Appendix C is built from the same YAML plus `content/practice-audit-telehealth.yml` (a replacement Domain 1 and a `replace:` list of item text changes, each checked at build) and saves to `ba-audit-full-tele`; keep its Domain 1 at seven items so the 68-item scoring bands still apply. Module 3’s audit step has the same two versions: an optional `telehealth:` block inside `audit:` (`domain` to replace, its `title` and `items`, and `item_changes` entries of `domain`, `item`, `text`) adds a “Where do you see clients?” toggle, renders each version as its own audit (`ba-audit-m3`, `ba-audit-m3-tele`), and remembers the choice in `ba-audit-version`. Any module can add an `audit:` block the same way. Module 17 uses it for the advocacy self-assessment (`ba-audit-m17`). Optional fields: `step_title` (stepper label, default “Practice audit”), `priorities_title` and `priorities_intro` (the three next-step fields), `full_audit_link: false` (hides the Appendix C link), and `complete_label` (button text).

## Decisions already made

- **Full text, free to read.** The whole course goes online, all rights reserved (see open decisions).
- **Course framing everywhere.** No references to a book, author, chapter, reader, or "this page." Use "this course," "module," "learner." The Author's Note is now the page **Before We Begin**, kicker "From Cort Craven." The footer says "Created by Cort Craven."
- **Before We Begin is four paragraphs, about 380 words (December 7, 2026).** The second paragraph, added at Cort’s request in his words, is about building the course partly out of spite after his department chair’s “You can’t expect everyone to want to work with that population.” Cort asked for 2–3 paragraphs and approved a condensed version built from his own sentences, with the “nonpartisan but not neutral” passage restored at his request. It keeps the opening identity line, the advertised-versus-actual competence gap, what the course is, and three of the four asks (defenses down, consultation over a colleague’s experience, competence as practice) plus the joy note. Module 18.4 and the Afterword refer back to it and still match. The earlier 1,233-word version and the first round of cuts are in `tools/cuts-before-we-begin.md`.
- **The headshot story** now lives in Lesson 1.6 as its own section, "What affirming care looks like," using the full doc wording.
- **Accessibility first** (Cort has 15+ years in accessibility, and asked specifically for ADHD-friendly design):
  - Lessons step through one screen-sized section at a time (Back/Next, progress bar, next section's title on the button), with a "Whole lesson" option.
  - Every section opens with a `!!! keypoints` block of two to four bullets, and has one bolded key sentence.
  - Paragraphs over about 90 words are split at sentence boundaries; wording never changes.
  - Reading settings: text size, line spacing, line width, and focus mode.
  - Self-hosted fonts (Atkinson Hyperlegible Next for body and UI, Bangers for display headings); no third-party requests. Bangers stays out of long reading text.
  - Zero axe violations in light and dark mode is the bar for every change.
- **Tester feedback, December 3, 2026** led to four features:
  - **Quick exit:** a button at the top right of every page (pinned to the top corner on phones), plus Esc pressed twice. It replaces the current page with weather.com so Back doesn't return to the course. The footer explains that it doesn't clear history or saved progress.
  - **Listen:** a control on every lesson and module overview (`templates/_listen.html`; overviews and every `page.html` page, meaning Before We Begin, the part introductions, Appendices B and D, the Afterword, and the accessibility statement, read the regions marked `data-listen-read`; December 7, 2026) that reads the visible section aloud with the device's built-in voice (Web Speech API), sentence by sentence, highlighting the paragraph being read. Speed is saved as `ba-listen-rate`. Moving to another section stops it. **Keep playing (December 7, 2026):** a checkbox in the Listen controls on lesson pages (`ba-listen-auto`, a device setting left out of transfer codes). When a section’s queue ends, the player moves the stepper on (the `ba:section` event; the stepper exposes `data-cur` on the lesson) and keeps reading; at the last section it follows the pager to the next lesson, leaving a `ba-autoplay` timestamp in sessionStorage so the next page starts from section 1 by itself. It stops before practice, audit, or check steps. If the browser blocks autoplay on arrival (common on iPhone and with the screen locked), the status line asks the learner to press Listen. The Media Session API supplies lock-screen titles and play, pause, and next-track handlers for headphone and car controls. Recorded narration was discussed and not chosen.
  - **Time ranges:** lesson times are a range from 220 to 130 words a minute (`reading_range` in build.py); module times in module.yml are ranges, and the overview says times are estimates.
  - **Back to the opening case:** each wrap-up revisits the module's opening case (`case_return:` in module.yml, with an intro and three questions). Answers save with the reflection notes.
- **Narration (December 3, 2026):** Listen plays recorded audio in Kokoro's “Heart” voice (open source, Apache-2.0, free). At build time `tools/narration.py` tags every readable block with `data-tts="<id>"` (a hash of the voice and text); the audio is `assets/audio/<id>.mp3`. The GitHub workflow **Generate narration** runs after any content change, creates audio for new or edited paragraphs (about real time on a runner), prunes audio no page uses, commits it as narration-bot, and triggers a redeploy. It restarts itself if there's more than five hours of work. Paragraphs without audio yet are read by the device voice. The iPhone silent-mode note only shows when a page still has unrecorded paragraphs. Pronunciation fixes go in `SAY` in tools/narration.py; years are spelled out the way people say them (`say_year`: 1994 → nineteen ninety-four, 2005 → two thousand five, 2016 → twenty sixteen), and DSM and ICD names are read letter by letter. **Abbreviations (December 6, 2026):** every all-caps abbreviation is read letter by letter (APA → “A-P-eigh”, EMDR → “E-M-D-R”, LPCs → “L-P-C’s”), because Kokoro otherwise says some as words (“Appa,” “Emdrr”). A non-initial A is written “eigh” and a plural s gets an apostrophe, or Kokoro mispronounces them. Abbreviations people say as words go in `SAY_AS_WORD` (ACT, AIDS, JAMA, SAGE, ZIP, PFLAG → P-flag, SAMHSA → Samsa, WPATH → W-path, SAIGE → Sage, BIPOC → bye-pock, GLAAD → Glad, XIV → fourteen, II → two). To check a pronunciation without generating audio: `from kokoro_onnx.tokenizer import Tokenizer; Tokenizer().phonemize(text, 'en-us')`. All-caps words used for emphasis are spelled out too, so add them to `SAY_AS_WORD` (AND was added for Module 14’s “and” statements, along with the DBT acronyms people say as words: DEAR MAN, GIVE, FAST, TIPP, and SUDS). Before pushing a new module, list its all-caps tokens and check each one.
- **Google voices later (decided December 3, 2026):** Cort prefers Google's Chirp 3 HD voices but chose to stay with Kokoro until the course is built, then consider switching. The plan then: Cort creates a Google Cloud project with the Text-to-Speech API, adds the key as a GitHub secret, and picks a voice; the workflow switches to Google, keeping Heart as the fallback. The full course is about 1.1 to 1.2 million characters, roughly $0 to $5 at Google's pricing. Suggest a $1 budget alert.
- **Home page button follows progress (December 4, 2026).** New learners see “Start Module 1.” Returning learners see “Continue Module N” linked to their next unfinished step, with a line under the buttons naming it (“Pick up at Lesson 4.3: …”). After finishing every module in progress, it offers “Start Module N” for the next untouched one; with everything done, it links to My progress. The logic is the `data-resume` block in `site.js`; step and module titles come from `BA_TITLES` and `BA_MODS` in `assets/js/curriculum.js`, written by build.py.
- **Partial progress (December 4, 2026, after Cort's own progress seemed not to save).** Opening any module step records it as started (`ba-started-v1`); the sidebar shows a half-filled dot and the lesson card an “In progress” label. `ba-last` holds the learner's exact place (step and section), and the home button and module overview “Continue” link go straight there. Reaching a lesson's last section (or scrolling to the end in Whole lesson view) marks the lesson complete; the button still undoes it. If the browser blocks storage, module pages show a note saying progress won't be kept.
- **Move to another device (December 4, 2026).** My progress has a “Show transfer code” button: a QR code (and a copyable link) that carries progress to another browser with no server. The data rides in the URL fragment (`progress.html#t=…`), which browsers never send to the server; it is JSON, compressed with `deflate-raw` when the browser supports it, base64url, and prefixed `1` (compressed) or `0` (plain). Reflection notes are left out unless the learner ticks “Include my reflection notes.” Reading settings (`ba-reading`, `ba-view`, `ba-listen-rate`) never travel, and finished lessons' section positions are dropped to keep the code small. Codes over 1,500 characters show the link and file options instead of a QR code. Arriving with a code shows a preview; bringing it in replaces progress but keeps the receiving browser's settings, and its notes when none were sent. The QR encoder is `assets/js/qrcode.js` (Kazuhiko Arase, MIT, v1.4.4), loaded only on progress.html. Test codes decode with OpenCV's `QRCodeDetector` (see the session's checks).
- **Pull before you push.** narration-bot commits to `main`, so run `git pull --rebase` in the clone before pushing.
- **On phones the header scrolls away** instead of staying pinned; only Quick exit stays fixed.
- **No accounts yet.** Progress lives in each browser's localStorage (keys start with `ba-`). The My progress page saves everything to a JSON file and restores it on another device. Optional Google sign-in (likely Firebase) is deferred until the modules are done; it matters most if CE credit is pursued.
- **CE credit: maybe later.** Modules are built CE-ready (measurable objectives, time estimates, 80% post-test), and the footer says the site does not award CE.
- **Visual style: Creative Mode pop art, dark by default.** Matches Cort's therapy site (creativemodecounseling.com, repo `notcraven/cort-site`): Bangers headlines (italic h2s, the hero title tilted), thick comic outlines, hard offset shadows, halftone dot fills, sticker-style labels on key points and callouts. Brand colors: ink #141414, cream #FFF8E7, teal #19B8C9, purple #7B4AE2, yellow #FFD83B, pink #FF4FA3. On the dark ground, outlines are cream and offset shadows are colored. The theme toggle is an icon-only sun/moon button at the end of the header nav, styled like the one on creativemodecounseling.com (`data-theme-toggle`, with a visually hidden label, `aria-label` and `title`; stored in `ba-reading` as `theme`); Light is the cream therapy-site look. The Reading settings panel keeps size, spacing, width and focus, and its Reset leaves the theme alone. Parts are color-coded teal, purple, pink, yellow, teal. Rule that keeps contrast passing: colored *fills* always use the bright brand colors with #141414 text; colored *text* uses the theme's text-safe tones (`--teal`, `--purple`, `--fuchsia`, `--pct`).

- **Search and 404 (December 7, 2026).** `search.html` (nav link “Search”) runs entirely in the browser: `tools/search_index.py`, called at the end of build.py, reads the finished pages in `_site/` and writes `assets/js/search-index.json` (about 780 entries, 1.8 MB, roughly 570 KB compressed; loaded only when someone searches). Entries are lesson sections (linked as `lesson-K.html#sN`, which opens that screen), module overview, practice, audit, and wrap-up pages, glossary terms, and each h2 section of Before We Begin, the part introductions, the Afterword, Appendices B–D. Knowledge checks are left out so search can’t give away answers, and reference lists are skipped. `assets/js/search.js` matches every query word (ignoring case, accents, and curly quotes), ranks title hits first, and highlights matches; `?q=` works as a link. `404.html` is GitHub Pages’ not-found page; it renders with `root="/"` because it can be served at any path, so its links only work on the custom domain.

- **Accessibility statement and feedback (December 7, 2026).** `accessibility.html` comes from `content/pages/accessibility.md` (Claude-written in Cort’s voice; update “last reviewed” when it changes). The footer on every page has “Send feedback or report a problem,” a mailto link to cort@creativemodecounseling.com prefilled with the page address (build.py passes `page_url` to every template; `site.js` swaps in the exact address, including the lesson section, when clicked), and a link to the statement. Feedback goes by email only, so the footer’s “nothing is collected” promise still holds. Copyright permission requests also go to that address.

- **SEO and link previews (December 7, 2026).** Every page gets its own meta description (`describe()` in build.py: lesson summaries from module.yml for lessons, `STEP_DESC` for practice/check/wrap-up/audit, the module subtitle for overviews, `PAGE_DESCRIPTIONS` for everything else; pass `description=` to `render()` to override), a canonical URL, Open Graph and Twitter card tags, and the shared preview image `assets/img/og-image.png` (1200×630, from `tools/make_og_image.py`). The home page carries Course structured data (JSON-LD in `home.html`’s `head_extra` block). The build writes `sitemap.xml` (every indexable page) and `robots.txt`; `search.html`, `404.html`, and stub pages are `noindex`. When adding a standalone page, add a line to `PAGE_DESCRIPTIONS`. Narration post-processing reorders tag attributes on lesson pages, so parse meta tags without assuming attribute order.

- **Link check (December 7, 2026).** `python tools/checks/links.py` checks every internal link and #fragment in `_site/` (run it with the other checks). Outside links can’t be reached from Claude’s shell, so the manual GitHub workflow **Check links** (`.github/workflows/link-check.yml`; trigger with `gh api -X POST repos/notcraven/beyond-acceptance/actions/workflows/link-check.yml/dispatches -f ref=main`, then read the job log) builds the site and runs it with `--external`. DOIs are checked against the DOI registry because publishers block bots. Expected leftovers: weather.com and the Medium post (403 to bots) and the Congressional Management Foundation page (404 to bots, fine in a browser). Reference-list URLs are clickable (`link_urls()` in build.py).

## Repo layout

```
build.py                    builds _site/ from content/ and templates/
content/curriculum.yml      parts, module titles, which modules are live
content/pages/              before-you-begin.md, part-1.md to part-5.md
content/modules/NN/         lesson-1.md ... lesson-7.md (Modules 6, 8, 11, and 12 have eight, Modules 9 and 10 have nine, Module 13 has ten, Module 14 has eleven), module.yml, references.md
content/glossary.json       glossary entries
content/practice-audit.yml  Appendix C, the full practice audit (Cort's wording)
content/final-assessment.yml  end-of-course assessment (Claude-written)
content/pages/appendix-b.md, appendix-d.md  Appendices B and D (from tools/appendix_structure.py)
templates/                  Jinja templates
assets/css/site.css         all styles
assets/js/site.js           progress, quizzes, stepper, reading settings, save/restore, glossary search
tools/import_chapter.py     doc export slice → lesson Markdown (converts callouts, course framing, splits paragraphs)
tools/split_paragraphs.py   split long paragraphs without changing words
tools/screens.py            how lessons are divided into screens
tools/sync_from_doc.py      carry Google Doc edits into the reshaped content files
tools/narration.py          tags readable blocks for audio; voice and pronunciation fixes
tools/make_audio.py         generates missing narration with Kokoro (run by the Generate narration workflow)
assets/audio/               narration mp3s, one per paragraph, named by content hash
tools/add_keypoints.py      one-time script used for Modules 1 and 2 (example of the key point format)
tools/checks/               Playwright and axe checks
source/                     doc export baseline (gitignored; never pushed)
```

## Getting set up in a new chat

1. Attach the repo `notcraven/beyond-acceptance` with push access and clone it.
2. `pip install -r requirements.txt` (markdown, PyYAML, Jinja2), then `python build.py`.
3. Restore the sync baseline: read the project doc `claude/sync-baseline-doc-export.md` and save it as `source/doc-export.md`.
4. To get the current manuscript: the Google Docs `read_doc` tool fails (the doc is too large). Use the Drive `read_file_content` tool; its result is saved to a file as JSON with the text in `fileContent`. Extract it with Python.

## Building a module (the recipe used for Modules 1 and 2)

1. **Find the chapter** in the export. Chapter headings look like `# CHAPTER 3`, but some are formatted differently (Chapter 16, and Chapters 9 and 10 until Cort fixed them on December 4, 2026), so search case-insensitively for "chapter N". Chapter 9 still has a DRAFT line under its title; keep it off the site.
2. **Plan about seven lessons** at natural section breaks. Keep the opening vignette, closing paragraph, reflection questions, and references out of the lessons; they go in `module.yml` and `references.md`.
3. **Import each lesson:** `python tools/import_chapter.py source/doc-export.md START END content/modules/NN/lesson-K.md`. START and END are 1-based and both inclusive, so END is the line before the next section's heading. It converts callout tables to admonitions, swaps in course framing, splits paragraphs, and prints lines that still mention a book/chapter/reader/page plus the screen breakdown.
4. **Hand pass on each lesson:**
   - Fix the first heading levels (lessons use `##` and `###`; never start a lesson at `###`).
   - Check callout labels (`important`, `takeaway`, `caution`, `note`, `script`, `quote`, `code` for ethics-code excerpts).
   - Fix cross-references (see the map below).
   - Turn lists written as sentences into bullets, add `###` subheads where a screen runs past about 450 words, and bold lead-ins where the text has parallel labeled items.
   - Add a `!!! keypoints "Key points"` block under every screen's first heading and bold one key sentence per screen.
   - Rejoin any paragraph split that breaks a deliberate pair ("The point is not X. The point is Y.").
5. **Write `module.yml`** (copy Module 2's as a template): six measurable objectives, the opening case, each lesson's title, summary, and one quick check (three options, feedback on each), five practice scenarios (three options each, one `best`), a ten-question knowledge check with explanations (`pass: 80`), six takeaways, the closing, and the reflection questions. Answer order is shuffled at build time.
5b. **Add `case_return:`** to `module.yml`: one short intro that recalls the opening case, and three questions that apply the module to it.
6. **Quote any YAML value containing ": "** or it silently becomes a key/value pair. The build now stops with a clear error for objectives, takeaways, and reflection questions.
7. Set `live: true` in `content/curriculum.yml`, add its pages to the check scripts, add the module number to `SITE_MASTER` in `tools/sync_from_doc.py`, and run `python tools/make_pages_cms.py` so the module appears in Pages CMS.
8. **Build, check, publish:** `python build.py`, run `tools/checks/` (zero axe violations), commit, push to `main`, confirm the Actions run succeeds, then republish the Claude preview with `publish_files` (patch mode) on the artifact slug above.
9. Log everything that differs from the doc in `tools/EDITORIAL-NOTES.md`.
10. **Verify every reference (Cort, December 6, 2026: always).** Check each entry against Crossref (`https://api.crossref.org/works/<DOI>` through WebFetch, one at a time, since parallel calls hit a rate limit) or the publisher/PubMed page: authors and their order, year, title, journal, volume, issue, pages, DOI. Then confirm each in-text citation matches an entry and that the cited claim fits the source. Fix what's wrong in `references.md` and the lesson citations, and log every change. A source that can't be found is removed, never replaced with a guess; flag the claim it supported to Cort. The shell can't reach Crossref. Then run `python tools/check_citations.py NN` to catch citations with no entry and entries never cited.

## Writing rules for anything Claude writes

These apply to objectives, key points, quiz items, scenarios, feedback, UI text, and messages to Cort. Cort's own text is never reworded without asking.

- Lean clinical prose; precise, concrete language.
- No em dashes in Claude-written text. (Cort's manuscript has its own dashes; keep them.)
- No "not X but Y" or "this isn't X, this is Y" constructions.
- Curly quotes and apostrophes throughout.
- Cort's preferred deliverable format for documents is docx, and deliverables should be paste-ready.

**Voice (Cort, December 4, 2026):** Cort now revises his own chapters, but the same voice applies to anything Claude writes: approachable and conversational, never textbook-y. Use contractions throughout (“let us” → “let’s,” “do not” → “don’t,” “will not” → “won’t,” “should not” → “shouldn’t,” “does not” → “doesn’t,” “it is” → “it’s,” and so on). Keep the full form where it carries emphasis (“Everything was not fine”) or appears in a quoted ethics code, a citation, or a reference entry. Contractions apply to Claude-written course text too: key points, quiz items, scenarios, and feedback.
- Challenge when appropriate; ask clarifying questions before expensive work.

## Cross-reference map

Many manuscript cross-references use an earlier chapter order. Check every "Chapter N" by hand; not all are wrong.

| Old number | Correct module |
| --- | --- |
| 7 | 8 Grief, Loss, and the Meaning of Time |
| 8 | 9 Intersectionality in Practice |
| 9 | 10 Family Systems and Relationship Work |
| 12 | 14 Adapting What You Already Know |
| 13 | 15 When You Mess Up |
| 14 | 16 The Diagnostic and Political Landscape |
| 15 (advocacy) | 17 Advocacy as Professional Practice |
| 16 (self-care) | 18 Taking Care of Yourself |
| 17 | 19 The Body as Canvas |
| 18 | 20 Creative Expression and Identity Work |
| 19 | 21 Digital Identity and Online Spaces |
| 20 | 22 Gaming and Interactive Media |

December 4, 2026 (accepted by Cort the same day): Claude added tracked suggestions in the Google Doc for the known wrong references (Chapter 1’s grief and family upheaval pointers, Chapter 5 and 11’s “Chapter 9” → 10, the glossary’s chosen family “See Chapter 9” → 10, and “Chapter 16” → 18 for self-care in Chapters 16, 17, and the advocacy appendix), plus the ACA A.11 citation and the Morrison reference (2016, corrected authors). **General rule: while any suggestions are pending, the Drive export shows old and new text glued together, so don’t run a doc sync or build a module from it.**

## Syncing edits from the Google Doc

Cort keeps editing the manuscript in Google Docs. Never re-import a live module; that would wipe the chunking, key points, and fixes.

1. Export the current doc (Drive `read_file_content`) and save the text as `source/doc-export-new.md`.
2. `python tools/sync_from_doc.py source/doc-export.md source/doc-export-new.md` previews; add `--apply` to write.
3. Handle the "manual pass" list by hand. Expect items where an edit lands on a bolded sentence, a split paragraph, or text Claude changed on purpose (course framing, module numbers, the ACA citation).
4. Verify by comparing the site text (minus key points and added subheads) against the new doc.
5. Replace `source/doc-export.md` with the new export, and update the project doc `claude/sync-baseline-doc-export.md` the same way.

Watch for: the tool reports new reference entries as placed but doesn’t insert them, and it can strip the italic closer from an entry it edits, so check every `references.md` it touches by hand; the doc uses straight apostrophes in new edits (the tool curls them); when Cort removes italics, the tool can leave a stray `*` behind; the doc still contains passages the site cut on purpose (they show as "not on the site").

## Open flags and decisions

- **License (decided December 7, 2026): all rights reserved.** The course is part of Cort’s practice, and no one else may use or adapt it. The footer carries the copyright notice and terms (read, take the checks and assessment, print the audit and intake template for your own practice; anything else needs written permission), and `LICENSE` in the repo says the same. Open question: the repo is public, so the full text and source are visible and forkable on GitHub; making it private needs GitHub Pro for Pages, and private repos have limited Actions minutes, which the narration workflow uses heavily.
- **Nonbinary pull quote** appears twice in the doc (end of the spectrum section and end of the nonbinary section); the site shows it once, at the end of Lesson 1.4.
- **Content flags resolved December 7, 2026** (intersex prevalence range, NASW 2008 revision, early SOC citation, and citation gaps in Modules 7, 8, 11, 12, 13, 14); see the EDITORIAL-NOTES section of that date. Still open for Cort: the repeated “double benefit” note in 14.2 and the Afterword italics.
- **Saved material:** the rest of the cut "Who Is Talking to You" section (accessibility background, autism and directness, hormone therapy, "why transgender therapists matter") is available for reuse; see `claude/saved-material-for-modules.md`.

## Gotchas already hit

- **The original Google Doc broke (December 5, 2026).** A regex replace left “(\1)” where parentheticals and lists had been. Cort made “Copy of Beyond Acceptance” and works there now; use its ID for every export. The sync baseline was replaced with the copy’s export when Module 11 was built.
- **Editing the Google Doc:** `read_doc` fails (too large), so edits use `replaceAllText` with `writeMode: SUGGEST` and find text that matches exactly once. Send at most about 20 requests per call: a 109-request batch reported “service unavailable” but was applied anyway. After any error, re-export and check before retrying, because `replaceAllText` also matches text inside pending suggested deletions and will duplicate a suggestion. Clinical Note and Caution labels are separated from their text by a line break in the doc, so never include a label in find text. For humanizer passes, build requests with `tools/build_chN.py` (it splits callout boxes at their internal line breaks and simulates pending suggestions), then run `python tools/verify.py chN_rewrite chN_requests.json` to confirm every rewritten paragraph comes out exactly before sending anything; repeated passages elsewhere in the doc can misalign a request.

- **Pages CMS saves and the build:** lessons and references open as Markdown source; each module.yml opens as a form (generated by `tools/make_pages_cms.py`; don't hand-edit `.pages.yml`). An unquoted list item containing ": " is now rejoined by build.py instead of failing. Lesson Markdown runs through the `smarty` extension, so straight quotes typed in the editor are curled. If a build fails on GitHub, the deploy workflow opens a "Site build failed" issue with the error, and the live site keeps the previous version. Before changing content files, `git pull` first: Cort may have edited them in the CMS.
- The local test server (`python -m http.server -d _site`) dies on every build because the build deletes `_site`. Restart it after each build.
- The Claude preview sandbox blocks downloads, so "Save progress" and "Download notes" only work on the GitHub Pages site.
- Changing GitHub repository settings (like enabling Pages) is not something Claude can do; Cort does that in Settings.
- `tools/split_paragraphs.py` was renamed from `chunk.py` because Python ships a standard-library module called `chunk`.
- The section splitter ignores `!!! keypoints` blocks when counting words; anything that changes that will shift screen breaks.
- Contrast is checked with `tools/checks/contrast.py`, `contrast_pixels.py`, and `contrast_states.py` (see the checks README). Plain axe skips text over the halftone dots and the bold highlight band, focus rings, and field borders.
- **Text size scales everything except headings.** h1 to h4, the sidebar module title, and the header wordmark (`.brand`) set `--ts:1` so they stay fixed. Write every new font size as `calc(17px * var(--ts))` (or wrap a clamp the same way); `--ts` is 1, 1.12, or 1.25 from Reading settings. A bare px size won't grow with the setting.
- Focus mode originally dimmed text below WCAG contrast; it now dims paragraphs to 0.8 opacity, desaturates callouts without fading them (their sticker labels would fail contrast), and highlights the active paragraph. Keep it that way.
- `tools/checks/accessibility.py` audits dark, light, and focus modes; run all four combinations after any style change.
- **Part colors as fills:** Part Two's purple #7B4AE2 fails behind #141414 text (3.44:1). Chips with dark text use `--pcf` (fill-safe part color; light purple #B59CFF in Part Two). Use `--pcf` for any new filled element that carries text.
- **Dialogue boxes (from Module 9):** clinician and client exchanges use `!!! script "In session"` with one speaker per paragraph and bold labels (`**Client:**`, `**Clinician:**`). The importer glues them into one `quote` paragraph; `tools/m9_edit.py` has the `dialogue()` helper that splits them. Dialogue keeps Cort's dashes.
- **Callout kinds added in Module 4:** `case` (in-lesson case vignettes, body font; use this instead of `quote` for anything longer than a sentence or two) and `letter` (sample documents; keep line breaks with two trailing spaces). Tables with three or more columns get per-cell labels on phones automatically (`label_cells` in build.py). The `case` style italicizes every paragraph, so boxes that mix a scenario with clinician guidance (Chapter 6’s “In session” boxes) use `!!! note "In session"` with only the scenario lines in italics.
- **Tables with line breaks inside cells:** the plain Drive export drops those breaks and fuses words (“isauthentic”). Reading the doc with `includeComments: true` returns a different layout (no blank lines, so don't use it for imports) that keeps the breaks as spaces; take table text from there. Module 10's tables were rebuilt this way in `tools/m10_structure.py`.
- **Long italic summary boxes** go in a `takeaway` box. The `quote ""` style renders in Bangers, which is only for short pull quotes of a sentence or two.
- **Bold subheads under a section** (numbered steps, age groups, event types) become `####` so they stay on their parent's screen; `screens.py` only splits at `##` and `###`.
- **contrast.py writes to /home/claude/contrast/**; create that folder first. Five focus/hover flags from `contrast_states.py` (Stop and Next buttons in Module 1, the first unbuilt module card on the home page) predate Module 4.
- **Never copy the manuscript export into the repo.** The repo is public and `git add -A` picks up anything in it. On December 6, 2026 a copy of the full export was committed to the root by mistake (commit 2c95924) and removed in the next commit; Cort chose to leave it in history (it includes the cut “Who Is Talking to You” section). Claude’s safety check blocks cancelling workflow runs and force-pushes, so a history rewrite would have to be run by Cort. Keep exports in `source/` (gitignored) or /tmp.
- **Time-sensitive claims:** check “as of this writing” statements against current news when building a module (Module 16’s pending Supreme Court case had been decided). Cort’s standing instruction: correct what’s inaccurate and log it.
- **Garbled doc text (December 6, 2026):** Chapter 15 had spliced sentences (“Thificient… indefinitels book”) and a clinician whose pronouns switched mid-chapter. Read every imported lesson in full before structuring it, and ask Cort before reconstructing.
- Progress lives in localStorage, which is tied to the site address. Moving from the github.io address to learn.creativemodecounseling.com started everyone fresh; Save progress / Restore progress carries it over. All keys start with `ba-`.
