"""Build the Beyond Acceptance learning site into _site/.

    python build.py            # build
    python build.py --serve    # build, then serve at http://localhost:8000

Content lives in content/. Every link in the output is relative, so the site works
on GitHub Pages under any repository name and when opened from a folder.
"""
import json
import math
import random
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
import narration  # noqa: E402
from jinja2 import Environment, FileSystemLoader, select_autoescape

sys.path.insert(0, str(Path(__file__).parent / "tools"))
from screens import split_screens  # noqa: E402
import course_refs  # noqa: E402

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "_site"

env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                  autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)

MD_EXT = ["tables", "admonition", "attr_list", "md_in_html", "sane_lists",
          "toc", "smarty"]
# smarty curls any straight quotes typed in the editor; dashes and ellipses are left as written
MD_CFG = {"toc": {"permalink": False, "toc_depth": "2-3"},
          "smarty": {"smart_dashes": False, "smart_ellipses": False, "smart_angled_quotes": False}}


def label_cells(html):
    """In tables with three or more columns, give each cell after the first a data-label
    from its column header, so phones (where the header row is hidden) still say which
    column a value belongs to."""
    def one(m):
        t = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
        if len(heads) < 3:
            return t

        def row(r):
            i = iter(range(len(heads)))
            def cell(c):
                k = next(i, None)
                if not k:
                    return c.group(0)
                return c.group(0).replace("<td", f'<td data-label="{heads[k]}"', 1)
            return re.sub(r"<td[^>]*>", cell, r.group(0))
        return re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
    return re.sub(r"<table>.*?</table>", one, html, flags=re.S)


def md(text, chapter=None, root=""):
    html = markdown.markdown(text, extensions=MD_EXT, extension_configs=MD_CFG)
    return link_chapters(label_cells(html), chapter, root)


def md_inline(text):
    html = markdown.markdown(text)
    return re.sub(r"^<p>(.*)</p>$", r"\1", html.strip(), flags=re.S)


def md_inline_smart(text):
    """One paragraph of Markdown with the site's quote handling, without the <p> wrapper."""
    html = markdown.markdown(text, extensions=["smarty"], extension_configs={"smarty": MD_CFG["smarty"]})
    return re.sub(r"^<p>(.*)</p>$", r"\1", html.strip(), flags=re.S)


env.filters["md"] = lambda t: markdown.markdown(t or "")
env.filters["mdi"] = md_inline

LIVE = set()


def link_chapters(html, current=None, root=""):
    """Link 'Module 4' and 'Modules 4 and 5' to their module pages."""
    parts = re.split(r"(<[^>]+>)", html)
    depth_a = 0
    pat = re.compile(r"\b(Modules?)\s+(\d+(?:\s*(?:,|and|–|-)\s*\d+)*)")

    def num_link(n):
        n = int(n)
        if n == current or not 1 <= n <= 22:
            return str(n)
        return f'<a class="xref" href="{root}modules/{n:02d}/index.html">{n}</a>'

    def repl(m):
        nums = re.sub(r"\d+", lambda d: num_link(d.group()), m.group(2))
        return f"{m.group(1)} {nums}"

    for i, p in enumerate(parts):
        if p.startswith("<a ") or p == "<a>":
            depth_a += 1
        elif p == "</a>":
            depth_a -= 1
        elif not p.startswith("<") and depth_a == 0:
            parts[i] = pat.sub(repl, p)
    return "".join(parts)


def hero_svg():
    """Hero picture: four comic panels (talk, care, an open door, a star). Pop art style to match creativemodecounseling.com."""
    return '<svg viewBox="0 0 600 480" role="img" aria-labelledby="hero-svg-t" preserveAspectRatio="xMidYMid meet"><title id="hero-svg-t">Four comic panels: a speech bubble, a heart, an open door, and a star</title><defs><pattern id="hero-dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="6.0" cy="6.0" r="2.4" fill="#141414" opacity="0.22"/></pattern></defs><g transform="rotate(-2 155.0 125.0)"><rect x="28" y="28" width="270" height="210" fill="#141414"/><rect x="20" y="20" width="270" height="210" fill="#19B8C9" stroke="#141414" stroke-width="5"/><rect x="20" y="20" width="270" height="210" fill="url(#hero-dots)"/><path d="M103.0,65.0 H207.0 Q235.0,65.0 235.0,93.0 V132.0 Q235.0,160.0 207.0,160.0 H155.0 L107.0,195.0 L123.0,160.0 H103.0 Q75.0,160.0 75.0,132.0 V93.0 Q75.0,65.0 103.0,65.0 Z" transform="translate(6 6)" fill="#141414" stroke="#141414" stroke-width="5" stroke-linejoin="round"/><path d="M103.0,65.0 H207.0 Q235.0,65.0 235.0,93.0 V132.0 Q235.0,160.0 207.0,160.0 H155.0 L107.0,195.0 L123.0,160.0 H103.0 Q75.0,160.0 75.0,132.0 V93.0 Q75.0,65.0 103.0,65.0 Z" fill="#FFF8E7" stroke="#141414" stroke-width="5" stroke-linejoin="round"/><g fill="#141414"><circle cx="120.0" cy="113.0" r="9"/><circle cx="155.0" cy="113.0" r="9"/><circle cx="190.0" cy="113.0" r="9"/></g></g><g transform="rotate(1.5 445.0 125.0)"><rect x="318" y="28" width="270" height="210" fill="#141414"/><rect x="310" y="20" width="270" height="210" fill="#FF4FA3" stroke="#141414" stroke-width="5"/><rect x="310" y="20" width="270" height="210" fill="url(#hero-dots)"/><path d="M385.0 120.0 c0-52 60-66 60-16 c0-50 60-36 60 16 c0 52-60 82-60 94 c0-12-60-42-60-94z" fill="#FFF8E7" stroke="#141414" stroke-width="6" stroke-linejoin="round"/></g><g transform="rotate(1 155.0 355.0)"><rect x="28" y="258" width="270" height="210" fill="#141414"/><rect x="20" y="250" width="270" height="210" fill="#FFD83B" stroke="#141414" stroke-width="5"/><rect x="20" y="250" width="270" height="210" fill="url(#hero-dots)"/><rect x="105.0" y="280.0" width="100" height="150" fill="#FFF8E7" stroke="#141414" stroke-width="6"/><path d="M105.0 280.0 L175.0 295.0 V445.0 L105.0 430.0Z" fill="#19B8C9" stroke="#141414" stroke-width="6" stroke-linejoin="round"/><circle cx="160.0" cy="363.0" r="7" fill="#141414"/></g><g transform="rotate(-1.5 445.0 355.0)"><rect x="318" y="258" width="270" height="210" fill="#141414"/><rect x="310" y="250" width="270" height="210" fill="#7B4AE2" stroke="#141414" stroke-width="5"/><rect x="310" y="250" width="270" height="210" fill="url(#hero-dots)"/><polygon points="529.0,367.7 485.2,375.1 505.5,414.7 465.7,394.9 458.9,438.9 438.3,399.5 406.9,431.0 413.4,387.0 369.5,394.1 400.6,362.4 361.0,342.3 404.8,334.9 384.5,295.3 424.3,315.1 431.1,271.1 451.7,310.5 483.1,279.0 476.6,323.0 520.5,315.9 489.4,347.6" fill="#FFD83B" stroke="#141414" stroke-width="6" stroke-linejoin="round"/><polygon points="445.0,313.0 457.9,337.2 485.0,342.1 465.9,361.8 469.7,389.0 445.0,377.0 420.3,389.0 424.1,361.8 405.1,342.0 432.1,337.2" fill="#FFF8E7" stroke="#141414" stroke-width="5" stroke-linejoin="round"/></g></svg>'


def smart(s):
    """Curly quotes for hand-written YAML text."""
    s = re.sub(r'(^|[\s(\[—])"', "\\1\u201c", s)
    s = s.replace('"', "\u201d")
    s = re.sub(r"(^|[\s(\[—“])'", "\\1\u2018", s)
    return s.replace("'", "\u2019")


def smarten(obj):
    if isinstance(obj, str):
        return smart(obj)
    if isinstance(obj, list):
        return [smarten(x) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k == "slug" else smarten(v)) for k, v in obj.items()}
    return obj


def write(rel, html):
    dest = OUT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


NARRATION = {}                     # audio id -> text to speak (see tools/narration.py)
LISTEN_REGIONS = {"lesson.html": "[data-screen]", "module_index.html": "[data-listen-read]", "page.html": "[data-listen-read]",
                  "capstone.html": "[data-listen-read]"}


NUMBER_WORDS = {n: w for n, w in enumerate("zero one two three four five six seven eight nine ten".split())}
SITE_URL = "https://gender.creativemodecounseling.com/"
SITEMAP = []   # pages search engines should index, collected as they render
# Keep the whole site out of search engines until Cort's license is granted (Dec 2026).
# Set to False to open it up: pages lose noindex, regain canonical links, and the sitemap returns.
HIDE_FROM_SEARCH = True
# Footer link "About the author" to creativemodecounseling.com/about.html. That page describes Cort as an LLPC,
# so it stays off until the license is issued (expected February 2027). Set to True then.
SHOW_AUTHOR_LINK = False
env.globals["show_author_link"] = SHOW_AUTHOR_LINK

PAGE_DESCRIPTIONS = {
    "index.html": "A self-paced course for therapists on affirming care for transgender and nonbinary clients: 22 modules with practice scenarios, knowledge checks, recorded narration, and practice tools.",
    "pre-course-quiz.html": "Fifteen common beliefs about transgender and nonbinary clients, with instant feedback on each answer and a link to the module that covers it. Not scored.",
    "before-you-begin.html": "Why this course exists and what it asks of you, from Cort Craven, the clinician who created Beyond Acceptance.",
    "afterword.html": "Closing words on keeping your competence current and the work that goes on outside the session.",
    "accessibility.html": "How Beyond Acceptance is built and tested for accessibility, its known limitations, and how to report a barrier.",
    "glossary.html": "Sixty terms for affirming care with transgender and nonbinary clients, with definitions, clinical context, and links to the modules that cover each one.",
    "appendix-b.html": "A field-by-field affirming intake form template for therapists, with the reasoning behind each field and how to set it up in SimplePractice, TherapyNotes, Jane, and enterprise EHRs.",
    "appendix-d.html": "Ten therapy modalities, from CBT and DBT to EMDR and narrative therapy, with key adaptations for transgender and nonbinary clients, what to watch for, and a mid-session check.",
    "practice-audit.html": "A 68-item self-assessment of how affirming your practice is for transgender and nonbinary clients, with automatic scoring and a printable action plan. Physical office version.",
    "practice-audit-telehealth.html": "A 68-item self-assessment of how affirming your practice is for transgender and nonbinary clients, with automatic scoring and a printable action plan. Telehealth version.",
    "advocacy-assessment.html": "A 37-item advocacy self-assessment for clinicians working with transgender and nonbinary clients, across micro, meso, macro, and sustainability, with an action plan.",
    "final-assessment.html": "The Beyond Acceptance final assessment: 44 questions across all 22 modules on affirming care for transgender and nonbinary clients.",
    "progress.html": "Your progress through Beyond Acceptance, saved in this browser, with options to save it to a file or move it to another device.",
    "references.html": "Every source cited across the 22 modules of Beyond Acceptance in one alphabetical list, with links to the modules that cite each one.",
    "capstone.html": "A capstone case for Beyond Acceptance: one adult transgender client followed from referral to discharge in seven stages, with questions and sample responses linked to the modules.",
    "search.html": "Search every lesson, the glossary, and the appendices of Beyond Acceptance.",
}
STEP_DESC = {
    "practice.html": "Practice scenarios for Module {n}: {t}. Choose a response and see why it works or doesn’t.",
    "check.html": "Knowledge check for Module {n}: {t}. Ten questions with explanations; 80% to pass.",
    "wrap-up.html": "Takeaways, reflection questions, and a return to the opening case for Module {n}: {t}.",
    "audit.html": "The self-assessment step for Module {n}: {t}.",
}


def describe(rel, ctx):
    if ctx.get("description"):
        return ctx["description"]
    if rel in PAGE_DESCRIPTIONS:
        return PAGE_DESCRIPTIONS[rel]
    m = ctx.get("m")
    name = rel.rsplit("/", 1)[-1]
    if m is not None:
        n, t = m["number"], m["title"]
        les = ctx.get("les")
        if les is not None and les.get("summary"):
            return f"Lesson {n}.{les['slug'].split('-')[-1]}: {les['summary']} Part of Module {n}, {t}."
        if name in STEP_DESC:
            return STEP_DESC[name].format(n=n, t=t)
        if name == "index.html":
            return f"Module {n} of Beyond Acceptance: {t}. {m.get('subtitle', '')}".strip()
    if rel.startswith("parts/") and ctx.get("title"):
        return f"{ctx['title']}: an introduction to this part of Beyond Acceptance, a course for therapists on affirming care for transgender and nonbinary clients."
    return None


def link_urls(html):
    """Make the bare URLs and DOIs in reference lists clickable (opening in the same tab)."""
    def rep(m):
        url = m.group(1)
        tail = ""
        while url and url[-1] in ".,;)":
            tail = url[-1] + tail
            url = url[:-1]
        return f'<a href="{url}">{url}</a>{tail}'
    return re.sub(r'(?<!href=")(?<!">)(https?://[^\s<"]+)', rep, html)


def render(template, rel, **ctx):
    depth = rel.count("/")
    root = "../" * depth
    ctx.setdefault("root", root)
    ctx.setdefault("page_url", SITE_URL + ("" if rel == "index.html" else rel))
    ctx["description"] = describe(rel, ctx)
    ctx.setdefault("noindex", HIDE_FROM_SEARCH or rel in ("404.html", "search.html") or template == "stub.html")
    if not ctx["noindex"]:
        SITEMAP.append(ctx["page_url"])
    html = env.get_template(template).render(**ctx)
    if template in LISTEN_REGIONS:
        html, needed = narration.annotate(html, LISTEN_REGIONS[template])
        NARRATION.update(needed)
    write(rel, html)


def course_time(cur):
    """Total course time from every live module's time line plus the capstone's, as "about X to Y hours".
    Each time line starts with the module's overall range ("About 75 to 130 minutes (...)"), so the first
    two numbers are used; a three-part breakdown in parentheses (Module 3's audit) is ignored."""
    lo = hi = 0
    for part in cur["parts"]:
        for m in part["modules"]:
            p = CONTENT / "modules" / f"{m['number']:02d}" / "module.yml"
            if not (m.get("live") and p.exists()):
                continue
            t = str(yaml.safe_load(p.read_text(encoding="utf-8")).get("time", ""))
            nums = [int(x) for x in re.findall(r"\d+", t)[:2]]
            if len(nums) != 2 or "minute" not in t:
                raise SystemExit(f"module {m['number']}: time: should start like 'About 60 to 90 minutes', not {t!r}")
            lo, hi = lo + nums[0], hi + nums[1]
    cap = CONTENT / "capstone.yml"
    if cap.exists():
        t = str(yaml.safe_load(cap.read_text(encoding="utf-8")).get("time", ""))
        nums = [int(x) for x in re.findall(r"\d+", t)[:2]]
        if len(nums) != 2:
            raise SystemExit(f"capstone.yml: time: should look like 'About 45 to 75 minutes', not {t!r}")
        lo, hi = lo + nums[0], hi + nums[1]
    return f"about {lo // 60} to {math.ceil(hi / 60)} hours"


def module_date(v, slug):
    """module.yml's `updated:` as a date. YAML reads an unquoted 2026-12-07 as a date; a quoted one is a string."""
    import datetime
    if v is None or v == "":
        print(f"Module {slug}: no updated: date in module.yml, so the overview shows none")
        return None
    if isinstance(v, datetime.datetime):
        return v.date()
    if isinstance(v, datetime.date):
        return v
    try:
        return datetime.date.fromisoformat(str(v).strip())
    except ValueError:
        raise SystemExit(f"module {slug}: updated: should be a date like 2026-12-07, not {v!r}")


def reading_minutes(text):
    """Minutes for one screen, at an unhurried 150 words a minute."""
    return max(1, round(len(text.split()) / 150))


def reading_range(text):
    """A lesson's reading time as a range: a quick reader (220 wpm) to a careful one or listening (130 wpm)."""
    n = len(text.split())
    lo, hi = max(1, round(n / 220)), max(2, round(n / 130))
    return f"{lo} to {hi}" if hi > lo else str(lo)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copy(ROOT / "assets/img/favicon.ico", OUT / "favicon.ico")
    (OUT / ".nojekyll").write_text("")

    cur = yaml.safe_load((CONTENT / "curriculum.yml").read_text(encoding="utf-8"))
    site = cur["site"]
    env.globals["site"] = site
    modules = {}
    for part in cur["parts"]:
        for m in part["modules"]:
            m["part"] = part
            m["slug"] = f"{m['number']:02d}"
            modules[m["number"]] = m
            if m.get("live"):
                LIVE.add(m["number"])
    env.globals["parts"] = cur["parts"]

    # Home, author's note, part intros, glossary
    note = (CONTENT / "pages/before-you-begin.md").read_text(encoding="utf-8")
    # Cort's letter, then a Claude-written section on how the course works (kept in its own file)
    note += "\n\n" + (CONTENT / "pages/before-you-begin-guide.md").read_text(encoding="utf-8")
    note = note.replace("{course_time}", course_time(cur))
    render("page.html", "before-you-begin.html", title="Before We Begin", kicker="From Cort Craven",
           body=md(note, root=""), page_id="about",
           next_link={"href": "pre-course-quiz.html", "label": "Pre-Course Quiz"})
    render("page.html", "accessibility.html", title="Accessibility Statement", kicker="About this site",
           body=md((CONTENT / "pages/accessibility.md").read_text(encoding="utf-8"), root=""), page_id="accessibility")
    render("page.html", "afterword.html", title="The Ongoing Work", kicker="Afterword · From Cort Craven",
           body=md((CONTENT / "pages/afterword.md").read_text(encoding="utf-8"), root=""), page_id="afterword")
    for part in cur["parts"]:
        p = CONTENT / f"pages/part-{part['number']}.md"
        part["has_intro"] = p.exists()
        if p.exists():
            render("page.html", f"parts/part-{part['number']}.html", title=f"Part {part['number']}: {part['title']}",
                   kicker=f"Modules {part['modules'][0]['number']}–{part['modules'][-1]['number']}",
                   body=md(p.read_text(encoding="utf-8"), root="../"), page_id="modules",
                   next_link={"href": f"../modules/{part['modules'][0]['slug']}/index.html",
                              "label": f"Module {part['modules'][0]['number']}: {part['modules'][0]['title']}"})
    gl = json.loads((CONTENT / "glossary.json").read_text(encoding="utf-8"))
    for e in gl["entries"]:
        e["letter"] = e["term"][0].upper()
        e["id"] = re.sub(r"[^a-z0-9]+", "-", e["term"].lower()).strip("-")
        for k in ("definition", "context"):
            if e.get(k):
                e[k + "_html"] = link_chapters(md_inline(e[k]), None, "")
        if e.get("see"):
            e["see_id"] = re.sub(r"[^a-z0-9]+", "-", e["see"].lower()).strip("-")
    letters = sorted({e["term"][0].upper() for e in gl["entries"]})
    render("glossary.html", "glossary.html", gl=gl, letters=letters, page_id="glossary",
           intro_html=[md_inline(x) for x in gl["intro"]], note_html=md_inline(gl["note"]))

    # Appendices B and D, reading pages built from content/pages/ by tools/appendix_structure.py
    for letter, title in (("b", "Intake Form Template"), ("d", "Modality Quick-Reference Table")):
        render("page.html", f"appendix-{letter}.html", title=title, kicker=f"Appendix {letter.upper()} · Practice tool",
               body=md((CONTENT / f"pages/appendix-{letter}.md").read_text(encoding="utf-8"), root=""),
               page_id=f"appendix-{letter}")

    # End-of-course assessment: two new questions per module, options shuffled like the module quizzes
    final = smarten(yaml.safe_load((CONTENT / "final-assessment.yml").read_text(encoding="utf-8")))
    for q in final["questions"]:
        assert sum(1 for o in q["options"] if o.get("correct")) == 1, q["prompt"]
        random.Random("ba:" + q["prompt"]).shuffle(q["options"])
    render("final.html", "final-assessment.html", a=final, page_id="final",
           titles={m["number"]: m["title"] for p in cur["parts"] for m in p["modules"]})

    # Pre-course quiz: 15 common misconceptions with instant feedback, not scored
    pre = smarten(yaml.safe_load((CONTENT / "pre-course-quiz.yml").read_text(encoding="utf-8")))
    for q in pre["questions"]:
        assert sum(1 for o in q["options"] if o.get("correct")) == 1, q["prompt"]
        assert all(o.get("feedback") for o in q["options"]), q["prompt"]
        random.Random("ba:pre:" + q["prompt"]).shuffle(q["options"])
    render("precourse.html", "pre-course-quiz.html", a=pre, page_id="precourse",
           titles={m["number"]: m["title"] for p in cur["parts"] for m in p["modules"]})

    # Appendix E: advocacy self-assessment (content written by tools/appendix_e_structure.py)
    adv = smarten(yaml.safe_load((CONTENT / "advocacy-assessment.yml").read_text(encoding="utf-8")))
    render("advocacy_assessment.html", "advocacy-assessment.html", a=adv, page_id="advocacy",
           total=sum(len(x["items"]) for x in adv["sections"]))

    # Practice audit (Appendix C), an interactive tool page
    audit_full = smarten(yaml.safe_load((CONTENT / "practice-audit.yml").read_text(encoding="utf-8")))
    render("practice_audit.html", "practice-audit.html", a=audit_full, page_id="audit", version="office",
           total=sum(len(d["items"]) for d in audit_full["domains"]))
    # Telehealth-only version: same audit with Domain 1 swapped and a few items reworded
    import copy
    tele = copy.deepcopy(audit_full)
    tv = smarten(yaml.safe_load((CONTENT / "practice-audit-telehealth.yml").read_text(encoding="utf-8")))
    tele["subtitle"] = tv["subtitle"]
    tele["domains"][0] = tv["domain_1"]
    for dn, inum, old, new in tv["replace"]:
        item = tele["domains"][dn - 1]["items"][inum - 1]
        assert old in item, (dn, inum, old)
        tele["domains"][dn - 1]["items"][inum - 1] = item.replace(old, new)
    assert sum(len(d["items"]) for d in tele["domains"]) == sum(len(d["items"]) for d in audit_full["domains"])
    render("practice_audit.html", "practice-audit-telehealth.html", a=tele, page_id="audit", version="tele",
           total=sum(len(d["items"]) for d in tele["domains"]))

    # Modules
    for n, m in modules.items():
        mdir = CONTENT / "modules" / m["slug"]
        base = f"modules/{m['slug']}/"
        if not (m.get("live") and (mdir / "module.yml").exists()):
            render("stub.html", base + "index.html", m=m, page_id="modules")
            continue
        data = smarten(yaml.safe_load((mdir / "module.yml").read_text(encoding="utf-8")))
        # An unquoted list item containing ": " parses as a one-key mapping; rejoin it into the sentence it was.
        def as_text(item, where):
            if isinstance(item, dict) and len(item) == 1:
                (k, v), = item.items()
                return f"{k}: {v}"
            if not isinstance(item, str):
                raise SystemExit(f"module {m['slug']}: an item in {where} isn't plain text: {item}")
            return item
        for key in ("objectives", "takeaways"):
            data[key] = [as_text(x, key) for x in data[key]]
        for sect in ("reflection", "case_return"):
            if data.get(sect):
                data[sect]["questions"] = [as_text(x, sect) for x in data[sect]["questions"]]
        # Stable shuffle so the right answer doesn't sit in a predictable position.
        groups = [q for q in data["quiz"]["questions"]] + [les["check"] for les in data["lessons"] if les.get("check")]
        groups += [{"prompt": s["setup"], "options": s["options"]} for s in data["practice"]["scenarios"]]
        for q in groups:
            random.Random("ba:" + q["prompt"]).shuffle(q["options"])
        steps = [{"slug": "index", "title": "Overview", "kind": "overview"}]
        for i, les in enumerate(data["lessons"], 1):
            text = (mdir / f"{les['slug']}.md").read_text(encoding="utf-8")
            les["minutes"] = reading_range(text)
            les["screens"] = []
            for k, chunk in enumerate(split_screens(text), 1):
                heads = re.findall(r"(?m)^#{2,3} (.+)$", chunk)
                les["screens"].append({
                    "n": k,
                    "title": md_inline(heads[0]) if heads else les["title"],
                    "minutes": reading_minutes(chunk),
                    "html": md(chunk, chapter=n, root="../../"),
                })
            les["n"] = i
            steps.append({"slug": les["slug"], "title": les["title"], "kind": "lesson", "n": i})
        if data.get("audit"):
            steps.append({"slug": "audit", "title": data["audit"].get("step_title", "Practice audit"), "kind": "audit"})
        steps += [{"slug": "practice", "title": "Practice scenarios", "kind": "practice"},
                  {"slug": "check", "title": "Knowledge check", "kind": "check"},
                  {"slug": "wrap-up", "title": "Reflect and wrap up", "kind": "wrap"}]
        for i, s in enumerate(steps):
            s["prev"] = steps[i - 1] if i else None
            s["next"] = steps[i + 1] if i + 1 < len(steps) else None
        refs = (mdir / "references.md").read_text(encoding="utf-8") if (mdir / "references.md").exists() else ""
        course_refs.collect(n, refs)
        ctx = dict(m=m, data=data, steps=steps, page_id="modules", mkey=m["slug"])
        updated = module_date(data.get("updated"), m["slug"])
        render("module_index.html", base + "index.html", step=steps[0], updated=updated,
               updated_text=updated and f"{updated:%B} {updated.day}, {updated.year}", **ctx)
        for les, s in zip(data["lessons"], steps[1:]):
            render("lesson.html", base + f"{les['slug']}.html", step=s, les=les, **ctx)
        sp = {s["slug"]: s for s in steps}
        if "audit" in sp:
            au = data["audit"]
            variants = [{"key": "office", "label": "Physical office", "aid": f"m{m['number']}",
                         "domains": au["domains"], "full_href": "../../practice-audit.html"}]
            if au.get("telehealth"):
                import copy
                th = au["telehealth"]
                tdoms = copy.deepcopy(au["domains"])
                tdoms[th["domain"] - 1] = {"title": th["title"], "items": th["items"]}
                for ch in th.get("item_changes") or []:
                    tdoms[ch["domain"] - 1]["items"][ch["item"] - 1] = ch["text"]
                variants.append({"key": "tele", "label": "Telehealth only", "aid": f"m{m['number']}-tele",
                                 "domains": tdoms, "full_href": "../../practice-audit-telehealth.html"})
            render("audit_step.html", base + "audit.html", step=sp["audit"], full=audit_full, variants=variants, **ctx)
        render("practice.html", base + "practice.html", step=sp["practice"], **ctx)
        render("check.html", base + "check.html", step=sp["check"], **ctx)
        render("wrapup.html", base + "wrap-up.html", step=sp["wrap-up"],
               refs_html=link_urls(md(refs)), closing_html=link_chapters(markdown.markdown(data["closing"]), n, "../../"), **ctx)
        m["steps"] = [f"{m['slug']}/{s['slug']}" for s in steps if s["kind"] != "overview"]
        m["step_titles"] = {f"{m['slug']}/{s['slug']}": (f"Lesson {n}.{s['n']}: {s['title']}" if s["kind"] == "lesson" else s["title"])
                            for s in steps if s["kind"] != "overview"}
    # Course-wide reference list, gathered from every module's references.md above
    refs_all, warns = course_refs.build(CONTENT / "reference-choices.yml", modules)
    for w in warns:
        print("References:", w)
    titles = {m["number"]: m["title"] for m in modules.values()}
    for r in refs_all:
        r["html"] = link_urls(md_inline_smart(r["text"]))
        r["cited_html"] = course_refs.cited_in(r["modules"], titles)
    intro = (CONTENT / "pages/references-intro.md").read_text(encoding="utf-8").replace("{count}", f"{len(refs_all):,}")
    body = md(intro) + env.get_template("_course_refs.html").render(
        refs=refs_all, letters=sorted({r["letter"] for r in refs_all}))
    render("page.html", "references.html", title="Course References", kicker="Reference", body=body,
           page_id="references")
    # Capstone case: one client from referral to discharge, between Module 22 and the final assessment
    cap = smarten(yaml.safe_load((CONTENT / "capstone.yml").read_text(encoding="utf-8")))
    cap["intro_html"] = md(cap["intro"].replace("{stages}", NUMBER_WORDS.get(len(cap["stages"]), str(len(cap["stages"])))))
    cap["client_html"] = md(cap["client"])
    for st in cap["stages"]:
        st["known_html"] = md(st["known"])
        st["response_html"] = md(st["response"])
        assert st.get("modules"), f"capstone stage {st['title']!r} names no modules"
        st["draws_html"] = course_refs.cited_in(st["modules"], titles, lead="Draws on")
    cap["sources_html"] = [link_urls(md_inline_smart(x)) for x in cap.get("sources") or []]
    render("capstone.html", "capstone.html", c=cap, page_id="capstone")
    # Home renders after the modules so its tool cards can show counts gathered from them
    render("home.html", "index.html", hero=hero_svg(), page_id="home", ref_count=len(refs_all),
           cap_stages=NUMBER_WORDS.get(len(cap["stages"]), str(len(cap["stages"]))))
    render("progress.html", "progress.html", page_id="progress",
           live_modules=[m for m in modules.values() if m.get("steps")])
    # step keys for home-page progress bars
    write("assets/js/curriculum.js", "window.BA_STEPS=" + json.dumps(
        {m["slug"]: m.get("steps", []) for m in modules.values() if m.get("steps")}) + ";"
          + "window.BA_TITLES=" + json.dumps(
        {k: smart(v) for m in modules.values() for k, v in m.get("step_titles", {}).items()}, ensure_ascii=False) + ";"
          + "window.BA_MODS=" + json.dumps(
        {m["slug"]: m["title"] for m in modules.values() if m.get("steps")}, ensure_ascii=False) + ";")
    # narration: what needs audio, and which audio exists
    write("narration-needed.json", json.dumps(NARRATION, ensure_ascii=False, indent=0))
    have = sorted(p.stem for p in (ROOT / "assets" / "audio").glob("*.mp3"))
    write("assets/js/audio-index.js", "window.BA_AUDIO=" + json.dumps(have) + ";")
    # Search engines: sitemap and robots.txt
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in SITEMAP) + "</urlset>\n")
    # While hidden, robots.txt still allows crawling so search engines can read each page's noindex tag
    # (a Disallow would stop them seeing it, and already-listed pages could stay listed).
    write("robots.txt", "User-agent: *\nAllow: /\n" + ("" if HIDE_FROM_SEARCH else f"\nSitemap: {SITE_URL}sitemap.xml\n"))

    # Site search (search.html reads the index built from the finished pages) and the 404 page
    render("search.html", "search.html", page_id="search")
    render("404.html", "404.html", page_id="404", root="/")
    import importlib.util
    spec = importlib.util.spec_from_file_location("search_index", ROOT / "tools/search_index.py")
    si = importlib.util.module_from_spec(spec); spec.loader.exec_module(si)
    n_entries, size = si.build(OUT, {m["number"]: m["title"] for p in cur["parts"] for m in p["modules"]})
    print(f"Search index: {n_entries} entries, {size // 1024} KB")
    covered = sum(1 for k in NARRATION if k in set(have))
    print(f"Narration: {covered} of {len(NARRATION)} blocks have audio")
    print(f"Built {sum(1 for _ in OUT.rglob('*.html'))} pages into {OUT}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Serving at http://localhost:8000")
        http.server.ThreadingHTTPServer(("", 8000), handler).serve_forever()
