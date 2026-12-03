# Beyond Acceptance

A free, self-paced course for therapists on affirming care for transgender and nonbinary clients, created by Cort Craven.

Each module includes learning objectives, short lessons with a quick check after each, practice scenarios, a ten-question knowledge check, and reflection questions with private notes. Progress and notes are stored only in the visitor's browser. The site collects nothing.

## Publish on GitHub Pages

1. Create a new public repository (for example `notcraven/beyond-acceptance`) and push this folder to the `main` branch.
2. In the repository, open **Settings → Pages** and set **Source** to **GitHub Actions**.
3. The workflow in `.github/workflows/pages.yml` builds and deploys on every push to `main`. The site appears at `https://<username>.github.io/<repository>/`.

All links are relative, so the repository name doesn't matter and a custom domain works without changes.

## Edit content

Everything you edit lives in `content/`. You can edit files directly on github.com; each commit redeploys the site.

| File | What it controls |
| --- | --- |
| `content/curriculum.yml` | Parts, module titles and subtitles, and which modules are live |
| `content/pages/before-you-begin.md` | The Before We Begin page |
| `content/pages/part-N.md` | Part introductions |
| `content/modules/NN/lesson-N.md` | Lesson text, one file per lesson |
| `content/modules/NN/module.yml` | Objectives, opening case, lesson titles and quick checks, practice scenarios, knowledge check, takeaways, reflection questions |
| `content/modules/NN/references.md` | Module references |
| `content/glossary.json` | Glossary entries |

### Callout boxes in lesson files

```
!!! takeaway "Clinical Takeaway"
    Indented text becomes the box content.
```

Box types: `important` (purple), `takeaway` (teal), `caution` (fuchsia), `note` (neutral), `script` (dialogue and example wording), `quote` (pull quote; use `""` for no title).

### Module links

Any mention of "Module 4" or "Modules 4 and 5" in lesson text or the glossary becomes a link to that module automatically. Modules not yet live show an "In development" page.

### Adding a module

1. Copy `content/modules/01/` to `content/modules/NN/`.
2. Import the source text (the tool also splits long paragraphs and prints the section breakdown) with `python tools/import_chapter.py SOURCE.md START END content/modules/NN/lesson-1.md` for each lesson's line range in the Google Docs text export, then read through the result. The tool converts book framing to course framing ("Chapter 4" to "Module 4", "this book" to "this course") and prints any line that still mentions a book, chapter, reader, or page. Callout labels and subheads are detected by pattern and need a human check.
3. Write the module's `module.yml`.
4. Set `live: true` for the module in `content/curriculum.yml`.

## Accessibility and chunking

Lessons are built for readers with ADHD and other disabilities that make long text hard to work through.

- **One section at a time.** Each lesson steps through screen-sized sections with Back/Next, a progress bar, and the next section's title on the Next button. Readers can switch to the whole lesson, and the site remembers their choice and position.
- **Key points.** Every section opens with two to four bullet points.
- **Bolded key sentences** and short paragraphs (about 60–90 words).
- **My progress** page: save progress (completed steps, quiz scores, notes, settings) to a file and restore it on another device or browser.
- **Reading settings** in the header: text size, line spacing, line width, and focus mode, which highlights the paragraph at the reading line.

### How sections are made

Every `##` or `###` heading in a lesson file starts a new section. A section under 120 words joins its neighbor: it rides forward when it introduces subsections below it, and otherwise folds back into the section before it. If a section runs past about 450 words, add a `###` subhead.

Add key points under each section's first heading:

```
## The Gatekeeping Era

!!! keypoints "Key points"
    - First point.
    - Second point.
```

`python tools/split_paragraphs.py --dry content/modules/NN/lesson-*.md` previews where long paragraphs would split; drop `--dry` to apply. It never changes wording.

## Syncing edits from the Google Doc

The lesson files are reshaped versions of the manuscript, so edits made in the Google Doc are carried over with a sync tool instead of a fresh import:

1. Export the doc as plain text (File → Download → Plain text, or ask Claude to pull it) and save it as `source/doc-export-new.md`.
2. Preview: `python tools/sync_from_doc.py source/doc-export.md source/doc-export-new.md`
3. Apply: add `--apply`, then read the "manual pass" list. Those are edits the tool couldn't place safely, usually because they land on a sentence the site split, bolded, or rewrote (course framing, corrected module numbers).
4. Replace `source/doc-export.md` with the new export so the next sync starts from it.

`source/` is listed in `.gitignore`, so the full manuscript never goes to GitHub. Add new sections to `SECTIONS` in the tool as modules go live.

## Build locally

```
pip install -r requirements.txt
python build.py --serve
```

Then open http://localhost:8000.

## Continuing education

Modules are structured with measurable objectives, time estimates, and a post-test so they could support a future CE application. The site does not award CE credit.
