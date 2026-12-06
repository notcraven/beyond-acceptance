"""Carry edits made in the Google Doc into the site's content files.

The site's lesson files are reshaped versions of the doc (paragraphs split, key points
and subheads added, "Chapter" changed to "Module"), so a plain copy would wipe that
work. This tool diffs the previous doc export against the new one word by word, finds
each changed passage in the content files, and replaces only the changed words.

    python tools/sync_from_doc.py OLD_EXPORT.md NEW_EXPORT.md [--apply]

Without --apply it reports what it would change. Edits it cannot place safely (for
example, one that spans a paragraph the site split in two) are listed for a manual pass.
Keep the new export: it becomes OLD_EXPORT next time.
"""
import difflib
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from import_chapter import convert, course_language  # noqa: E402

ROOT = HERE.parent / "content"

# name: (start pattern, end pattern, files in reading order)
# Modules whose master copy is the site (edited in Pages CMS since December 5, 2026).
# The sync skips them so doc changes can't overwrite site edits. Add each new module here once it's built.
SITE_MASTER = tuple(f"modules/{n:02d}/" for n in range(1, 15)) + ("pages/", "practice-audit.yml", "glossary.json")

SECTIONS = {
    # The headshot story moved from the Author's Note to Lesson 1.6.
    "Author's Note": (r"^#+ ?Author’s Note", r"^# PART ONE", ["pages/before-you-begin.md", "modules/01/lesson-6.md"]),
    "Part One introduction": (r"^# PART ONE", r"^# CHAPTER 1$", ["pages/part-1.md"]),
    "Chapter 1": (r"^# CHAPTER 1$", r"^# CHAPTER 2$",
                  ["modules/01/module.yml"] + [f"modules/01/lesson-{i}.md" for i in range(1, 8)]
                  + ["modules/01/references.md"]),
    "Chapter 2": (r"^# CHAPTER 2$", r"^# CHAPTER 3$",
                  ["modules/02/module.yml"] + [f"modules/02/lesson-{i}.md" for i in range(1, 8)]
                  + ["modules/02/references.md"]),
    "Chapter 3": (r"^# CHAPTER 3$", r"^# PART TWO",
                  ["modules/03/module.yml"] + [f"modules/03/lesson-{i}.md" for i in range(1, 8)]),
    "Part Two introduction": (r"^# PART TWO", r"^# CHAPTER 4$", ["pages/part-2.md"]),
    "Chapter 4": (r"^# CHAPTER 4$", r"^# CHAPTER 5$",
                  ["modules/04/module.yml"] + [f"modules/04/lesson-{i}.md" for i in range(1, 8)]
                  + ["modules/04/references.md"]),
    "Chapter 5": (r"^# CHAPTER 5$", r"^# CHAPTER 6$",
                  ["modules/05/module.yml"] + [f"modules/05/lesson-{i}.md" for i in range(1, 8)]
                  + ["modules/05/references.md"]),
    "Chapter 6": (r"^# CHAPTER 6$", r"^# CHAPTER 7$",
                  ["modules/06/module.yml"] + [f"modules/06/lesson-{i}.md" for i in range(1, 9)]
                  + ["modules/06/references.md"]),
    "Chapter 7": (r"^# CHAPTER 7$", r"^# PART THREE",
                  ["modules/07/module.yml"] + [f"modules/07/lesson-{i}.md" for i in range(1, 8)]
                  + ["modules/07/references.md"]),
    "Part Three introduction": (r"^# PART THREE", r"^# CHAPTER 8$", ["pages/part-3.md"]),
    "Chapter 8": (r"^# CHAPTER 8$", r"^(# )?CHAPTER 9$",
                  ["modules/08/module.yml"] + [f"modules/08/lesson-{i}.md" for i in range(1, 9)]
                  + ["modules/08/references.md"]),
    "Chapter 9": (r"^(# )?CHAPTER 9$", r"^(# )?CHAPTER 10$",
                  ["modules/09/module.yml"] + [f"modules/09/lesson-{i}.md" for i in range(1, 10)]
                  + ["modules/09/references.md"]),
    "Chapter 10": (r"^(# )?CHAPTER 10$", r"^(# )?CHAPTER 11$",
                  ["modules/10/module.yml"] + [f"modules/10/lesson-{i}.md" for i in range(1, 10)]
                  + ["modules/10/references.md"]),
    "Appendix C": (r"^# Appendix C$", r"^# Appendix D$", ["practice-audit.yml"]),
}
MIN_BLOCK = {"module.yml": 6}
STRIP = "*_#|>\\"
TOKEN = re.compile(r"\S+")


def norm_case(tok):
    t = tok.strip(STRIP)
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return {"book": "course", "chapter": "module", "chapters": "modules"}.get(t.lower(), t)


def norm(tok):
    return norm_case(tok).lower()


def smart(s):
    s = re.sub(r'(^|[\s(\[—])"', "\\1“", s).replace('"', "”")
    s = re.sub(r"(^|[\s(\[—“])'", "\\1‘", s)
    return s.replace("'", "’")


def tokens(text):
    out = []
    for m in TOKEN.finditer(text):
        raw = m.group()
        n = norm(raw)
        if not n or n in {"-", "!!!", "|", "---", "***"} or re.fullmatch(r"\d+\.", raw):
            continue
        lead = len(raw) - len(raw.lstrip("*_"))
        trail = len(raw) - len(raw.rstrip("*_"))
        out.append((n, m.start() + lead, m.end() - trail, raw, norm_case(raw)))
    return out


def section(lines, start, end):
    s = next(i for i, l in enumerate(lines) if re.match(start, l.strip()))
    e = next(i for i, l in enumerate(lines) if i > s and re.match(end, l.strip()))
    return lines[s + 1:e]


def dedupe_contract(lines):
    """The earlier export held 'The Contract Between Us' twice; keep the first copy."""
    marks = [i for i, l in enumerate(lines) if "The Contract Between Us" in l]
    if len(marks) < 2:
        return lines
    nxt = next((i for i in range(marks[1] + 1, len(lines)) if lines[i].startswith(("#", "One more thing", "———"))), len(lines))
    return lines[:marks[1]] + lines[nxt:]


def prep(lines):
    return course_language(convert(lines))


def sync(old_path, new_path, apply):
    old_all = Path(old_path).read_text(encoding="utf-8").split("\n")
    new_all = Path(new_path).read_text(encoding="utf-8").split("\n")
    report, manual = [], []
    for name, (start, end, files) in SECTIONS.items():
        if any(f.startswith(SITE_MASTER) for f in files) and "--include-site-master" not in sys.argv:
            continue  # these modules are edited on the site now; the doc is only an archive for them
        o_lines, n_lines = section(old_all, start, end), section(new_all, start, end)
        if name == "Author's Note":
            o_lines = dedupe_contract(o_lines)
        if o_lines == n_lines:
            continue
        old_t, new_t = tokens(prep(o_lines)), tokens(prep(n_lines))
        new_text = prep(n_lines)
        ops = [op for op in difflib.SequenceMatcher(None, [t[4] for t in old_t], [t[4] for t in new_t],
                                                     autojunk=False).get_opcodes() if op[0] != "equal"]
        # map old tokens to positions in each content file
        texts, where = {}, {}
        for f in files:
            p = ROOT / f
            if not p.exists():
                continue
            texts[f] = p.read_text(encoding="utf-8")
            ours = tokens(texts[f])
            sm = difflib.SequenceMatcher(None, [t[0] for t in old_t], [t[0] for t in ours], autojunk=False)
            minb = MIN_BLOCK.get(Path(f).name, 3)
            for a, b, size in sm.get_matching_blocks():
                if size < minb:
                    continue
                for k in range(size):
                    where.setdefault(a + k, (f, ours[b + k]))
        edits = {f: [] for f in texts}
        for tag, i1, i2, j1, j2 in ops:
            new_words = smart(new_text[new_t[j1][1]:new_t[j2 - 1][2]]) if j2 > j1 else ""
            old_words = " ".join(t[3] for t in old_t[i1:i2])
            label = f"{name}: “{old_words[:70]}” → “{new_words[:70]}”"
            if tag == "insert":
                anchor = where.get(i1 - 1)
                if not anchor:
                    manual.append(label + " (insert; no anchor)")
                    continue
                f, tok = anchor
                edits[f].append((tok[2], tok[2], " " + new_words, label))
                continue
            span = [where.get(i) for i in range(i1, i2)]
            if any(s is None for s in span) or len({s[0] for s in span}) > 1:
                if all(s is None for s in span):
                    manual.append(label + " (passage not on the site)")
                else:
                    manual.append(label + " (only partly found)")
                continue
            f = span[0][0]
            a, b = span[0][1][1], span[-1][1][2]
            gap = texts[f][a:b]
            if "\n" in gap:
                # passage crosses a paragraph or line break the site added
                if tag == "replace" and (i2 - i1) == (j2 - j1):
                    for (ff, tok), nt in zip(span, new_t[j1:j2]):
                        if tok[4] != nt[4]:
                            edits[f].append((tok[1], tok[2], smart(new_text[nt[1]:nt[2]]), label))
                    continue
                manual.append(label + f" (crosses a break in {f})")
                continue
            edits[f].append((a, b, new_words, label))
        for f, es in edits.items():
            t = texts[f]
            for a, b, rep, label in sorted(es, key=lambda e: -e[0]):
                t = t[:a] + rep + t[b:]
            t = re.sub(r"(?<=\S)  +(?=\S)", " ", t)
            t = re.sub(r"(?<=\w) +([,.;:)])", r"\1", t)
            report += [f"{f}: {e[3]}" for e in es]
            if apply and es:
                (ROOT / f).write_text(t, encoding="utf-8")
    return report, manual


if __name__ == "__main__":
    old, new = sys.argv[1], sys.argv[2]
    report, manual = sync(old, new, "--apply" in sys.argv)
    print(f"{len(report)} edits placed" + ("" if "--apply" in sys.argv else " (dry run)"))
    for r in report:
        print("  ", r)
    print(f"{len(manual)} need a manual pass")
    for m in manual:
        print("  ", m)
