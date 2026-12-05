# Editing the course yourself

You edit the live course in **Pages CMS** at https://app.pagescms.org. Every save becomes a GitHub commit. The site rebuilds and goes live in about a minute, and narration for any changed paragraph is regenerated on its own.

For Modules 1 to 10, Before We Begin, the part introductions, the glossary, and the practice audit, **the site is the master copy now**. The Google Doc is an archive for those. Edits to them in the doc no longer reach the site. Chapters that haven't been built yet still come from the doc.

## First time

1. Go to https://app.pagescms.org and sign in with GitHub.
2. Install the Pages CMS GitHub app on the `notcraven/beyond-acceptance` repository when it asks.
3. Open the repository. The menu on the left lists **Modules** and **Other pages**.

## What's where

Each module has three entries:

- **Lessons**: one file per lesson (`lesson-1.md` is Lesson N.1, and so on). These open as text.
- **Overview, quizzes and wrap-up**: a form for the module title, objectives, opening case, each lesson's title, summary, and quick check, the practice scenarios, the knowledge check, the takeaways, the closing, and the reflection questions.
- **References**: the reference list, one entry per paragraph.

## Formatting in lesson files

Lesson files are Markdown. Edit the words freely; the symbols around them do the formatting.

| You see | What it does |
| --- | --- |
| `## Heading` / `### Subheading` | Section headings. Each `##` or `###` starts a new screen in the stepper (very short sections join the next one). |
| `**bold**` | Bold. Each screen has one bolded key sentence. |
| `*italic*` | Italics. |
| `- item` | A bullet. |
| A blank line | A new paragraph. |
| `!!! keypoints "Key points"` followed by lines indented 4 spaces | The Key points box. Keep the 4-space indent on every line inside a box. |
| `!!! note "Clinical Note"`, `!!! caution "Caution"`, `!!! script "In session"`, `!!! case "..."`, `!!! takeaway "..."` | The other callout boxes, same rule: the box's text is indented 4 spaces. |
| `\| a \| b \|` rows | Tables. Keep the `\|` dividers and the `---` row under the header. |

Typing straight quotes and apostrophes is fine; the build curls them.

## If something goes wrong

If a save breaks the build, the live site keeps showing the previous version, and GitHub opens an issue titled **"Site build failed"** in the repository (you'll get an email). The issue shows the last lines of the error. Fix the slip in the editor, save again, and close the issue. Every earlier version is in the file's history on GitHub, so nothing is lost.

The most common slip is a broken box: a line inside a `!!!` box that lost its 4-space indent.
