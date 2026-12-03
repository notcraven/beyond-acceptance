"""Convert a slice of the Google Docs plain-text export into clean lesson Markdown.

Book framing ("this book", "Chapter 4") is converted to course framing
("this course", "Module 4"). Lines that still mention a book, chapter, reader, or
page are printed for a manual pass, since some are legitimate (a DSM chapter).

Long paragraphs are split at sentence boundaries (tools/split_paragraphs.py) and the screen
breakdown is printed so you can add subheads where a screen runs long. Each screen
still needs a `!!! keypoints` block under its first heading.

Usage:
    python tools/import_chapter.py SOURCE.md START END OUT.md

START and END are 1-based inclusive line numbers in the export. Output still needs
a human read: callout labels and stray subheads are detected by pattern, and the
export flattens some formatting.
"""
import re
import sys

CALLOUT_LABELS = [
    ("Why This Distinction Causes Harm When It Goes Unnamed", "caution"),
    ("Why This Matters Clinically", "important"),
    ("What this sounds like in practice:", "script"),
    ("Making room for euphoria:", "script"),
    ("Clinical Implication", "important"),
    ("Clinical Takeaway", "takeaway"),
    ("Clinical Note", "note"),
    ("Scripted Example", "script"),
    ("A Caution on Tokenization", "caution"),
    ("A Note on Completeness", "note"),
    ("A Caution", "caution"),
    ("Caution", "caution"),
]


def unescape(s):
    return (s.replace("\\[", "[").replace("\\]", "]").replace("\\<", "<")
             .replace("\\>", ">").replace("\\_", "_").replace("\\-", "-").replace("\\.", "."))


def kind_for(label):
    l = label.lower()
    if any(w in l for w in ("code of ethics", "guideline", "standards of care")):
        return "code"
    if l.startswith(("a note", "clinical note")):
        return "note"
    if re.search(r"\b(caution|trap|not|harm)\b", l):
        return "caution"
    if any(w in l for w in ("takeaway", "bottom line")):
        return "takeaway"
    if "sounds like" in l or "scripted" in l or "making room" in l:
        return "script"
    if l.startswith(("a note", "clinical note")):
        return "note"
    return "important"


def convert_cell(cell):
    """Turn a one-cell table (the export's callout boxes) into an admonition.

    The export glues a box's label to its first sentence ("The Bottom LineYou are..."),
    so the label is the text before the first lowercase-to-uppercase join or italic marker.
    """
    text = cell.strip().strip("|").strip()
    text = unescape(text)
    label, kind = None, "quote"
    for lab, k in CALLOUT_LABELS:
        if text.lstrip("\\*").startswith(lab):
            label, kind, text = lab.rstrip(":"), k, text.lstrip("\\*")[len(lab):]
            break
    else:
        m = re.match(r"^([^*\\]{3,90}?[a-z0-9”)\]])(?:\\\*|([A-Z“][a-z]))", text)
        if m and not text.startswith("\\*"):
            label = m.group(1).strip()
            text = text[len(m.group(1)):]
            kind = kind_for(label)
    text = text.replace("\\*\\*", "*\n\n*").replace("\\*", "*").strip()
    text = text.lstrip("*").strip() if label and text.startswith("**") else text
    body = "\n".join(("    " + ln) if ln.strip() else "" for ln in text.split("\n"))
    return f'!!! {kind} "{label or ""}"\n{body}\n'


def course_language(text):
    """The material is published only as a course. Convert book framing to course framing."""
    text = re.sub(r"\bChapters (\d+)", r"Modules \1", text)
    text = re.sub(r"\bChapter (\d+)", r"Module \1", text)
    text = re.sub(r"\(Ch\. (\d+)\)", r"(Module \1)", text)
    for a, b in [("this chapter", "this module"), ("This chapter", "This module"),
                 ("this book", "this course"), ("This book", "This course"),
                 ("the entire book", "the entire course"), ("reading this course", "taking this course")]:
        text = text.replace(a, b)
    return text


def is_subhead(line, prev_blank, next_blank):
    s = line.strip()
    return (prev_blank and next_blank and 3 < len(s) < 90 and not s.startswith(("#", "|", "-", "*", "!"))
            and not re.search(r"[.?!:”\"]$", s) and s[0].isupper())


def convert(lines):
    out, i = [], 0
    while i < len(lines):
        ln = lines[i].rstrip()
        # one-cell callout tables
        if ln.strip() == "|  |" and i + 2 < len(lines) and lines[i + 1].strip() == "| :-: |":
            out.append(convert_cell(lines[i + 2]))
            i += 3
            continue
        # two-column tables exported with an empty header row
        if ln.strip() == "|  |  |" and i + 2 < len(lines) and lines[i + 1].strip().startswith("| :-:"):
            header = lines[i + 2].rstrip()
            out.append(unescape(header))
            out.append("| --- | --- |")
            i += 3
            while i < len(lines) and lines[i].startswith("|"):
                out.append(unescape(lines[i].rstrip()))
                i += 1
            out.append("")
            continue
        if ln.startswith("# "):
            out.append("#" + ln)
        elif ln.startswith("## "):
            out.append("#" + ln)
        else:
            out.append(unescape(ln))
        i += 1
    # collapse whitespace-only lines, promote bare subheads
    cleaned = []
    for ln in out:
        if not ln.strip():
            if cleaned and cleaned[-1] == "":
                continue
            cleaned.append("")
        else:
            cleaned.append(ln)
    final = []
    for j, ln in enumerate(cleaned):
        prev_blank = j == 0 or cleaned[j - 1] == ""
        next_blank = j + 1 >= len(cleaned) or cleaned[j + 1] == ""
        if is_subhead(ln, prev_blank, next_blank) and not ln.startswith("    "):
            final.append("### " + ln.strip())
        else:
            final.append(ln)
    return "\n".join(final).strip() + "\n"


if __name__ == "__main__":
    src, start, end, dest = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    lines = open(src, encoding="utf-8").read().split("\n")[start - 1:end]
    sys.path.insert(0, __import__("os").path.dirname(__file__))
    from split_paragraphs import chunk
    from screens import split_screens
    result = chunk(course_language(convert(lines)))
    open(dest, "w", encoding="utf-8").write(result)
    for n, ln in enumerate(result.split("\n"), 1):
        if re.search(r"\b(book|chapter|reader|page)s?\b", ln, re.I):
            print(f"review line {n}: {ln.strip()[:100]}")
    for k, s in enumerate(split_screens(result), 1):
        heads = re.findall(r"(?m)^#{2,3} (.+)$", s)
        print(f"screen {k}: {heads[0] if heads else '(intro)'} [{len(s.split())} words]")
