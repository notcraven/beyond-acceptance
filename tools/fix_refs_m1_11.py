"""Reference corrections for Modules 1–11 after verification against Crossref and publisher records (2026-12-06).
See tools/EDITORIAL-NOTES.md for the list. Run once."""
import re
from pathlib import Path
M = Path("content/modules")

def split_entries(t):
    # split entries glued after a DOI/URL: "...doi.org/xxx Name, A." -> two entries
    t = re.sub(r"(https?://\S+?) (?=[A-Z][A-Za-zÀ-ÿ’'\-]+(?: [A-Za-z]+)?, [A-Z]\.)", r"\1\n\n", t)
    t = re.sub(r"\.(https?://)", r". \1", t)
    entries = [e.strip() for e in t.split("\n\n") if e.strip()]
    out, seen = [], {}
    for e in entries:
        k = re.sub(r"\W+", "", re.sub(r"\*", "", e).lower())
        if k in seen:
            # keep the copy with italics
            if "*" in e and "*" not in out[seen[k]]: out[seen[k]] = e
            continue
        seen[k] = len(out); out.append(e)
    return out

def italicize(e):
    if "*" in e: return e
    m = re.search(r"\. ([A-Z][^.]*?), (\d+)(\(|,)", e)
    if m: e = e[:m.start(1)] + "*" + m.group(1) + ", " + m.group(2) + "*" + e[m.end(2):]
    return e

REPL = {
 "Drescher, J. (2010)": ("https://doi.org/10.1080/19359701003609942", "https://doi.org/10.1080/19359701003589637"),
}
NEW = {
 "Barlow, D. H.": "Barlow, D. H., Farchione, T. J., Sauer-Zavala, S., Murray Latin, H., Ellard, K. K., Bullis, J. R., Bentley, K. H., Boettcher, H. T., & Cassiello-Robbins, C. (2018). *Unified protocol for transdiagnostic treatment of emotional disorders: Therapist guide* (2nd ed.). Oxford University Press.",
 "Burnes, T. R.": "Burnes, T. R., Singh, A. A., Harper, A. J., Harper, B., Maxon-Kann, W., Pickering, D. L., Moundas, S., Scofield, T. R., Roan, A., & Hosea, J. (2010). American Counseling Association competencies for counseling with transgender clients. *Journal of LGBT Issues in Counseling, 4*(3–4), 135–159. https://doi.org/10.1080/15538605.2010.524839",
 "Sue, D. W.": "Sue, D. W., Sue, D., Neville, H. A., & Smith, L. (2019). *Counseling the culturally diverse: Theory and practice* (8th ed.). Wiley.",
 "Price, M. N.": "Lee, W. Y., Hobbs, J. N., Hobaica, S., DeChants, J. P., Price, M. N., & Nath, R. (2024). State-level anti-transgender laws increase past-year suicide attempts among transgender and non-binary young people in the USA. *Nature Human Behaviour, 8*(11), 2096–2106. https://doi.org/10.1038/s41562-024-01979-5",
 "Hayek, S. E.": "El Hayek, S., Kassir, G., Cherro, M., Mourad, M., Soueidy, M., Zrour, C., & Khoury, B. (2023). Mental health of LGBTQ individuals who are Arab or of an Arab descent: A systematic review. *Journal of Homosexuality, 70*(11), 2439–2461. https://doi.org/10.1080/00918369.2022.2060624",
 "Strang, J. F., Powers": "Strang, J. F., Powers, M. D., Knauss, M., Sibarium, E., Leibowitz, S. F., Kenworthy, L., Sadikova, E., Wyss, S., Willing, L., Caplan, R., Pervez, N., Nowak, J., Gohari, D., Gomez-Lobo, V., Call, D., & Anthony, L. G. (2018). “They thought it was an obsession”: Trajectories and perspectives of autistic transgender and gender-diverse adolescents. *Journal of Autism and Developmental Disorders, 48*(12), 4039–4055. https://doi.org/10.1007/s10803-018-3723-6",
 "Walters, K. L.": "Walters, K. L., Evans-Campbell, T., Simoni, J. M., Ronquillo, T., & Bhuyan, R. (2006). “My spirit in my heart”: Identity experiences and challenges among American Indian Two-Spirit women. *Journal of Lesbian Studies, 10*(1–2), 125–149. https://doi.org/10.1300/J155v10n01_07",
}
TEXT = {  # in-text citation updates: (module, old, new)
 "06": [("(Price et al., 2024)", "(Lee et al., 2024)"), ("Price et al. (2024)", "Lee et al. (2024)")],
 "07": [("(Barlow et al., 2017)", "(Barlow et al., 2018)"), ("Sue and Sue (2019)", "Sue et al. (2019)")],
 "09": [("(Hayek et al., 2022)", "(El Hayek et al., 2023)")],
}
import unicodedata
def key(s):
    sur, _, rest = re.sub(r"[*“”‘’\"]", "", s).partition(",")
    n = lambda x: unicodedata.normalize("NFD", x).encode("ascii", "ignore").decode().lower()
    return (n(sur), n(rest))

changed = []
for d in sorted(p for p in M.iterdir() if p.is_dir() and p.name <= "11"):
    f = d / "references.md"
    if not f.exists(): continue
    old = f.read_text()
    es = split_entries(old)
    out = []
    for e in es:
        for start, new in NEW.items():
            if e.startswith(start): e = new
        for start, (a, b) in REPL.items():
            if e.startswith(start): e = e.replace(a, b)
        e = re.sub(r"23\*\((?:S1|Suppl 1|Suppl\. 1|sup1)\)", "23*(Suppl. 1)", e)
        out.append(italicize(e))
    out.sort(key=key)
    new = "\n\n".join(out) + "\n"
    if new != old: f.write_text(new); changed.append(str(f))
    for old_t, new_t in TEXT.get(d.name, []):
        n = 0
        for g in list(d.glob("lesson-*.md")) + [d / "module.yml"]:
            t = g.read_text()
            if old_t in t: g.write_text(t.replace(old_t, new_t)); n += t.count(old_t)
        assert n >= 1, (d.name, old_t)
print("\n".join(changed))
