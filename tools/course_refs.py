"""Course-wide reference list (references.html), built from every module's references.md.

build.py calls collect() as each module renders and page() once all modules are done.
Duplicates are merged by DOI when an entry has one, otherwise by its text with Markdown
formatting, accents, and quote styles ignored. When the same work is written two ways,
content/reference-choices.yml says which version to show (see that file).
"""
import re
import unicodedata
from collections import Counter

import yaml

ENTRIES = []          # (module number, entry text) in render order


def collect(n, refs_md):
    for e in re.split(r"\n\s*\n", refs_md.strip()):
        e = e.strip()
        if e:
            ENTRIES.append((n, e))


def plain(s):
    """Entry text with italics markers, accents, and curly quotes removed, spaces collapsed."""
    s = re.sub(r"[*_]", "", s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.translate(str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'"}))
    return re.sub(r"\s+", " ", s).strip()


def doi(s):
    m = re.search(r"(?:doi\.org/|doi:\s*)(10\.\S+?)[.,;)]*(?:\s|$)", s, re.I)
    return m.group(1).lower() if m else None


def key(e):
    return doi(e) or plain(e).lower()


def sort_key(e):
    return re.sub(r"[^a-z0-9 ]", "", plain(e).lower())


def build(choices_path, modules):
    """Return (sorted list of {text, letter, modules}, warnings)."""
    choices = yaml.safe_load(choices_path.read_text(encoding="utf-8")) if choices_path.exists() else {}
    choices = (choices or {}).get("same_work") or []
    warnings = []
    # Map every listed variant's key to the chosen version's key, so the two group together.
    alias, keep_text = {}, {}
    seen_plain = {plain(e) for _, e in ENTRIES}
    for c in choices:
        k = key(c["keep"])
        keep_text[k] = c["keep"]
        for v in [c["keep"], *(c.get("drop") or [])]:
            if plain(v) not in seen_plain:
                warnings.append(f"reference-choices.yml lists an entry no module has any more: {v[:80]}")
            alias[key(v)] = k
    groups = {}
    for n, e in ENTRIES:
        k = alias.get(key(e), key(e))
        g = groups.setdefault(k, {"texts": Counter(), "modules": []})
        g["texts"][e] += 1
        if n not in g["modules"]:
            g["modules"].append(n)
    out = []
    for k, g in groups.items():
        if k in keep_text:
            text = keep_text[k]
        else:
            if len(g["texts"]) > 1:
                warnings.append(f"same work written {len(g['texts'])} ways, not in reference-choices.yml: {plain(next(iter(g['texts'])))[:80]}")
            text = g["texts"].most_common(1)[0][0]
        sk = sort_key(text)
        out.append({"text": text, "sort": sk, "letter": sk[:1].upper() if sk[:1].isalpha() else "#",
                    "modules": sorted(g["modules"])})
    out.sort(key=lambda r: r["sort"])
    return out, warnings


def cited_in(mods, titles, root="", lead="Cited in"):
    """'Cited in Module 4: Title and Module 9: Title.' with each full module name linked."""
    links = [f'<a href="{root}modules/{n:02d}/index.html">Module {n}: {titles[n]}</a>' for n in mods]
    if len(links) == 1:
        s = links[0]
    elif len(links) == 2:
        s = f"{links[0]} and {links[1]}"
    else:
        s = ", ".join(links[:-1]) + f", and {links[-1]}"
    return f"{lead} {s}."
