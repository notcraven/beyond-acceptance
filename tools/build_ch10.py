import re, json, difflib, sys
sys.path.insert(0, '.')
from ch10_rewrite import R
lines = open('doc-now.md').read().split('\n')
A = [i for i,l in enumerate(lines) if l.strip()=='# CHAPTER 10'][0]
B = [i for i,l in enumerate(lines) if l.strip()=='# CHAPTER 11'][0]
def cells(l):
    s = l.strip()
    if s.startswith('|') and s.endswith('|'):
        return [c.strip().replace('\\','').replace('*','') for c in s[1:-1].split(' | ')]
    return [s.replace('\\','').replace('*','')]
doc = "\n".join(c for l in lines for c in cells(l))
chap = [c for l in lines[A:B] for c in cells(l) if c]
# a line break inside a box shows up as a sentence end running straight into the next capital
SPLIT = re.compile(r"(?<![\s]U\.)(?<=[a-z.!?:”’)])(?=[A-Z0-9“])")
segs = lambda s: SPLIT.split(s)
tok = lambda s: re.findall(r"\w+|\s+|[^\w\s]", s)
allnew = [n for _, n in R]
cites = lambda s: sorted(re.findall(r"\([A-Z][^()]*?\d{4}[a-z]?\)|[A-Z][a-zA-Z’]+(?: and [A-Z][a-zA-Z]+| et al\.)? \(\d{4}\)", s))
nums = lambda s: sorted(re.findall(r"\d+", s))
reqs = []
for anchor, new in R:
    hits = [p for p in chap if p.startswith(anchor)] or [p[p.index(anchor):] for p in chap if anchor in p]
    assert len(hits) == 1, (anchor, len(hits))
    old = hits[0]
    assert doc.count(old) == 1, ("para not unique", anchor)
    if cites(old) != cites(new) or nums(old) != nums(new):
        print("FACT CHECK", anchor, cites(old), cites(new), nums(old), nums(new))
    so, sn = segs(old), segs(new) if new else [""] * len(segs(old))
    assert len(so) == len(sn), ("segment count", anchor, len(so), len(sn), so, sn)
    for old, new in zip(so, sn):
        if old == new: continue
        a, b = tok(old), tok(new)
        ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
        hunks = []
        for _, i1, i2, j1, j2 in ops:
            if hunks and i1 - hunks[-1][1] <= 12: hunks[-1] = [hunks[-1][0], i2, hunks[-1][2], j2]
            else: hunks.append([i1, i2, j1, j2])
        def ok(i1, i2):
            f = "".join(a[i1:i2])
            return len(f.strip()) >= 3 and doc.count(f) == 1 and not any(f in n for n in allnew)
        for h in hunks:
            i1, i2, j1, j2 = h
            while not ok(i1, i2):
                if i1 > 0: i1 -= 1; j1 -= 1
                if not ok(i1, i2) and i2 < len(a): i2 += 1; j2 += 1
                if i1 == 0 and i2 == len(a): break
            h[:] = [i1, i2, j1, j2]
        merged = []
        for h in sorted(hunks):
            if merged and h[0] <= merged[-1][1]:
                m = merged[-1]; merged[-1] = [m[0], max(m[1], h[1]), m[2], max(m[3], h[3])]
            else: merged.append(h)
        for i1, i2, j1, j2 in merged:
            f, r = "".join(a[i1:i2]), "".join(b[j1:j2])
            assert doc.count(f) == 1, f
            reqs.append({"replaceAllText": {"containsText": {"text": f, "matchCase": True}, "replaceText": r}})
# glued simulation: each pending suggestion leaves new text sitting right before the old text
g = doc
for k, q in enumerate(reqs):
    f, r = q["replaceAllText"]["containsText"]["text"], q["replaceAllText"]["replaceText"]
    assert g.count(f) == 1, ("glued clash", k, f[:60], g.count(f))
    g = g.replace(f, r + f)
json.dump(reqs, open('ch10_requests.json', 'w'), ensure_ascii=False)
print(len(reqs), "suggestions from", len(R), "paragraphs")
newtxt = " ".join(allnew)
print("dashes in new text:", newtxt.count("—"), newtxt.count("–"))
