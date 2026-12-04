# Check a humanizer pass before sending it: apply every request to the export (doc-now.md) and confirm each rewritten paragraph comes out exactly as written.
# Usage: python verify.py chN_rewrite chN_requests.json
import json, sys, re
sys.path.insert(0,'.')
mod, reqf = sys.argv[1], sys.argv[2]
R = __import__(mod).R
lines = open('doc-now.md').read().split('\n')
def cells(l):
    s = l.strip()
    if s.startswith('|') and s.endswith('|'):
        return [c.strip().replace('\\','').replace('*','') for c in s[1:-1].split(' | ')]
    return [s.replace('\\','').replace('*','')]
doc = "\n".join(c for l in lines for c in cells(l))
for q in json.load(open(reqf)):
    f, r = q["replaceAllText"]["containsText"]["text"], q["replaceAllText"]["replaceText"]
    assert doc.count(f) == 1, f
    doc = doc.replace(f, r)
bad = [a for a, n in R if n and n not in doc]
print("paragraphs not reproduced:", len(bad)); [print("  ", a) for a in bad]
