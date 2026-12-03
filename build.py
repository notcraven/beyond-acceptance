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
from jinja2 import Environment, FileSystemLoader, select_autoescape

sys.path.insert(0, str(Path(__file__).parent / "tools"))
from screens import split_screens  # noqa: E402

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "_site"

env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                  autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)

MD_EXT = ["tables", "admonition", "attr_list", "md_in_html", "sane_lists",
          "toc"]
MD_CFG = {"toc": {"permalink": False, "toc_depth": "2-3"}}


def md(text, chapter=None, root=""):
    html = markdown.markdown(text, extensions=MD_EXT, extension_configs=MD_CFG)
    return link_chapters(html, chapter, root)


def md_inline(text):
    html = markdown.markdown(text)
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


def paths_svg(seed=7):
    """Hero picture: many routes, different starts and lengths. No single narrative."""
    rnd = random.Random(seed)
    W, H = 640, 420
    cols = ["var(--teal)", "var(--purple)", "var(--fuchsia)"]
    out = []
    for i in range(17):
        y0 = 30 + i * 22 + rnd.uniform(-6, 6)
        x0 = rnd.uniform(0, 210)
        x1 = rnd.uniform(380, W)
        y1 = rnd.uniform(40, H - 40)
        c1 = (x0 + rnd.uniform(90, 200), y0 + rnd.uniform(-80, 80))
        c2 = (x1 - rnd.uniform(90, 200), y1 + rnd.uniform(-80, 80))
        col = cols[i % 3]
        w = rnd.choice([2, 3, 3, 4, 6])
        op = rnd.choice([0.55, 0.7, 0.85, 1])
        d = f"M{x0:.0f} {y0:.0f} C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {x1:.0f} {y1:.0f}"
        out.append(f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none" opacity="{op}"/>')
        out.append(f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="{w + 2}" fill="{col}" opacity="{op}"/>')
        if i % 4 != 1:
            out.append(f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="{w + 4}" fill="var(--hero)" stroke="{col}" stroke-width="{w}"/>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="hero-svg-t" preserveAspectRatio="xMidYMid meet">'
            f'<title id="hero-svg-t">Many paths of different lengths, starting and ending in different places</title>'
            + "".join(out) + "</svg>")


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


def render(template, rel, **ctx):
    depth = rel.count("/")
    root = "../" * depth
    ctx.setdefault("root", root)
    write(rel, env.get_template(template).render(**ctx))


def reading_minutes(text):
    return max(1, round(len(text.split()) / 220))


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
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
    render("home.html", "index.html", hero=paths_svg(), page_id="home")
    note = (CONTENT / "pages/before-you-begin.md").read_text(encoding="utf-8")
    render("page.html", "before-you-begin.html", title="Before We Begin", kicker="From Cort Craven",
           body=md(note, root=""), page_id="about")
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

    # Modules
    for n, m in modules.items():
        mdir = CONTENT / "modules" / m["slug"]
        base = f"modules/{m['slug']}/"
        if not (m.get("live") and (mdir / "module.yml").exists()):
            render("stub.html", base + "index.html", m=m, page_id="modules")
            continue
        data = smarten(yaml.safe_load((mdir / "module.yml").read_text(encoding="utf-8")))
        for key in ("objectives", "takeaways"):
            for item in data[key]:
                if not isinstance(item, str):
                    raise SystemExit(f"module {m['slug']}: an item in '{key}' contains ': ' and needs quotes: {item}")
        for item in data["reflection"]["questions"]:
            if not isinstance(item, str):
                raise SystemExit(f"module {m['slug']}: a reflection question contains ': ' and needs quotes: {item}")
        # Stable shuffle so the right answer doesn't sit in a predictable position.
        groups = [q for q in data["quiz"]["questions"]] + [les["check"] for les in data["lessons"] if les.get("check")]
        groups += [{"prompt": s["setup"], "options": s["options"]} for s in data["practice"]["scenarios"]]
        for q in groups:
            random.Random("ba:" + q["prompt"]).shuffle(q["options"])
        steps = [{"slug": "index", "title": "Overview", "kind": "overview"}]
        for i, les in enumerate(data["lessons"], 1):
            text = (mdir / f"{les['slug']}.md").read_text(encoding="utf-8")
            les["minutes"] = reading_minutes(text)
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
        steps += [{"slug": "practice", "title": "Practice scenarios", "kind": "practice"},
                  {"slug": "check", "title": "Knowledge check", "kind": "check"},
                  {"slug": "wrap-up", "title": "Reflect and wrap up", "kind": "wrap"}]
        for i, s in enumerate(steps):
            s["prev"] = steps[i - 1] if i else None
            s["next"] = steps[i + 1] if i + 1 < len(steps) else None
        refs = (mdir / "references.md").read_text(encoding="utf-8") if (mdir / "references.md").exists() else ""
        ctx = dict(m=m, data=data, steps=steps, page_id="modules", mkey=m["slug"])
        render("module_index.html", base + "index.html", step=steps[0], **ctx)
        for les, s in zip(data["lessons"], steps[1:]):
            render("lesson.html", base + f"{les['slug']}.html", step=s, les=les, **ctx)
        sp = {s["slug"]: s for s in steps}
        render("practice.html", base + "practice.html", step=sp["practice"], **ctx)
        render("check.html", base + "check.html", step=sp["check"], **ctx)
        render("wrapup.html", base + "wrap-up.html", step=sp["wrap-up"],
               refs_html=md(refs), closing_html=link_chapters(markdown.markdown(data["closing"]), n, "../../"), **ctx)
        m["steps"] = [f"{m['slug']}/{s['slug']}" for s in steps if s["kind"] != "overview"]
    render("progress.html", "progress.html", page_id="progress",
           live_modules=[m for m in modules.values() if m.get("steps")])
    # step keys for home-page progress bars
    write("assets/js/curriculum.js", "window.BA_STEPS=" + json.dumps(
        {m["slug"]: m.get("steps", []) for m in modules.values() if m.get("steps")}) + ";")
    print(f"Built {sum(1 for _ in OUT.rglob('*.html'))} pages into {OUT}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Serving at http://localhost:8000")
        http.server.ThreadingHTTPServer(("", 8000), handler).serve_forever()
