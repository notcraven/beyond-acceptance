# Notes for Claude

Read `PROJECT-GUIDE.md` before changing anything. It covers where everything lives, decisions already made, the module recipe, writing rules, the cross-reference map, the doc sync workflow, and known gotchas.

The essentials:

- Never re-import a live module from the Google Doc; use `tools/sync_from_doc.py`.
- Never reword Cort's manuscript text without asking. Cuts and structural changes are logged in `tools/EDITORIAL-NOTES.md`.
- Claude-written text: no em dashes, no "not X but Y" constructions, curly quotes.
- Every change must pass `tools/checks/accessibility.py` with zero violations before it is pushed. Pushing to `main` deploys to the live site.
