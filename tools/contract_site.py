"""Contractions in Claude-written site text (key points, module.yml quiz/scenario/objective text) for given modules.
Cort's own text (opening, closing, reflection questions, lesson prose) is left for the doc sync."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from contractions import PAT, PAT_LET, contract, quoted, ok

def contract_text(t):
    out, pos = [], 0
    for m in PAT.finditer(t):
        rep = contract(m.group(1))
        if rep and not quoted(t, m.start()) and ok(t, m):
            out.append(t[pos:m.start()] + rep); pos = m.end()
    out.append(t[pos:])
    return PAT_LET.sub("Let’s", "".join(out))

changes = []
for n in sys.argv[1:]:
    d = Path(f"content/modules/{int(n):02d}")
    for p in sorted(d.glob("lesson-*.md")):
        lines = p.read_text().split("\n"); inkp = False
        for i, l in enumerate(lines):
            if l.startswith("!!! keypoints"):
                inkp = True; continue
            if inkp and l.startswith("    - "):
                new = contract_text(l)
                if new != l: changes.append((p, l.strip(), new.strip())); lines[i] = new
            elif inkp and not l.startswith("    "):
                inkp = False
        p.write_text("\n".join(lines))
    p = d / "module.yml"; lines = p.read_text().split("\n"); sect = None; sub = None
    for i, l in enumerate(lines):
        m = re.match(r"^([a-z_]+):", l)
        if m: sect = m.group(1); sub = None
        m2 = re.match(r"^  ([a-z_]+):", l)
        if m2: sub = m2.group(1)
        if sect in ("opening", "closing", "number", "part", "title", "subtitle", "time") or (sect == "reflection" and sub == "questions"):
            continue
        new = contract_text(l)
        if new != l: changes.append((p, l.strip(), new.strip())); lines[i] = new
    p.write_text("\n".join(lines))
for p, a, b in changes:
    print(p.parent.name, p.name, "|", a[:90], "=>", b[:90])
print(len(changes), "lines changed")
