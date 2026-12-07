"""Afterword → content/pages/afterword.md, with course framing.

Raw text: doc lines 9898–9977 (December 7, 2026 export), saved to source/appx/afterword.md
(gitignored). Every change is logged in tools/EDITORIAL-NOTES.md.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
t = (ROOT / "source/appx/afterword.md").read_text(encoding="utf-8")


def R(old, new):
    global t
    if t.count(old) != 1:
        raise SystemExit(f"expected once: {old[:70]!r} ({t.count(old)})")
    t = t.replace(old, new)


R("# Afterword\n", "")
R("*The Ongoing Work*\n", "")
t = re.sub(r"(?m)^———\s*$", "* * *", t)

# The splitter skips a paragraph that follows a "* * *" rule, so split this one by hand.
R("apply to the next session on your calendar. You know what hormones", "apply to the next session on your calendar.\n\nYou know what hormones")

# Course framing
R("You have read this book.", "You have finished this course.")
R("You opened the cover, and you stayed.", "You started, and you stayed.")
R("this book has made you ready. No book does that.", "this course has made you ready. No course does that.")
R("will continue to develop after you close this cover.", "will continue to develop after you finish this course.")
R("This is not a flaw in the book.", "This is not a flaw in the course.")
R("what is in these pages.", "what is in these modules.")
R("In the Author’s Note, I told you that I am both a clinician and a member of the population this book is about.",
  "In Before We Begin, I told you that I am both a clinician and a member of the population this course is about.")
R("I wrote this book so that", "I built this course so that")
R("Not because you have read one book,", "Not because you have completed one course,")
R("I also wrote this book because", "I also built this course because")
R("(a history I traced in the opening chapters of this book)", "(a history traced in Module 1)")
R("reach for a framework from this book,", "reach for a framework from this course,")
R("The book is finished. The work is not.", "The course is finished. The work is not.")

# The doc's italics here run from mid-sentence to mid-sentence, likely an import artifact; flagged to Cort.
R("*before they walk through your door, not because you owe them perfection but because they deserve* a clinician",
  "*before* they walk through your door, not because you owe them perfection but because they deserve a clinician")  # emphasis on “before” settled December 7, 2026, at Cort’s request

# Closing lines: the last one is a short pull quote.
R("\n*Your clients are brave. Be worthy of their courage.*", '\n!!! quote ""\n    Your clients are brave. Be worthy of their courage.')

for word in ("book", "chapter", "reader", "cover"):
    for m in re.finditer(rf"\b{word}s?\b", t, re.I):
        print("check:", t[max(0, m.start() - 50):m.end() + 30].replace("\n", " "))

import sys
sys.path.insert(0, str(ROOT / "tools"))
from split_paragraphs import chunk  # paragraphs over 90 words split at sentence breaks
t = chunk(re.sub(r"\n{3,}", "\n\n", t)).strip() + "\n"
(ROOT / "content/pages/afterword.md").write_text(t, encoding="utf-8")
print("wrote content/pages/afterword.md")
