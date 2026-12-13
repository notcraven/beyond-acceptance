"""Write .pages.yml, the configuration for the Pages CMS editor (app.pagescms.org).

Run after a module goes live:  python tools/make_pages_cms.py
Lessons, references, and the other pages open as Markdown source, so key points,
callout boxes, and tables survive untouched. Each module's overview, quick checks,
practice, quiz, and wrap-up text opens as a form.
"""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
cur = yaml.safe_load((ROOT / "content/curriculum.yml").read_text(encoding="utf-8"))

opts_check = {"name": "options", "label": "Answer options", "type": "object",
              "list": {"collapsible": {"collapsed": True, "summary": "{text}"}},
              "fields": [{"name": "text", "label": "Option", "type": "text"},
                         {"name": "feedback", "label": "Feedback shown after choosing it", "type": "text"},
                         {"name": "correct", "label": "This is the right answer", "type": "boolean"}]}
opts_practice = {"name": "options", "label": "Response options", "type": "object",
                 "list": {"collapsible": {"collapsed": True, "summary": "{text}"}},
                 "fields": [{"name": "text", "label": "Option", "type": "text"},
                            {"name": "feedback", "label": "Feedback", "type": "text"},
                            {"name": "best", "label": "Strongest response", "type": "boolean"}]}
opts_quiz = {"name": "options", "label": "Answer options", "type": "object",
             "list": {"collapsible": {"collapsed": True, "summary": "{text}"}},
             "fields": [{"name": "text", "label": "Option", "type": "text"},
                        {"name": "correct", "label": "This is the right answer", "type": "boolean"}]}


def module_fields(has_audit):
    f = [
        {"name": "title", "label": "Module title", "type": "string"},
        {"name": "subtitle", "label": "Subtitle", "type": "string"},
        {"name": "time", "label": "Time estimate", "type": "string"},
        {"name": "updated", "label": "Last updated", "type": "date", "options": {"format": "yyyy-MM-dd"},
         "description": "Shown on the module overview. Change it when you change this module's content."},
        {"name": "content_note", "label": "Content note (optional)", "type": "text",
         "description": "One sentence on difficult material, shown on the overview with a link to support resources."},
        {"name": "objectives", "label": "Learning objectives", "type": "text", "list": True},
        {"name": "opening", "label": "Opening case", "type": "text",
         "description": "Leave a blank line between paragraphs."},
        {"name": "lessons", "label": "Lessons (titles, summaries, quick checks)", "type": "object",
         "list": {"collapsible": {"collapsed": True, "summary": "{title}"}},
         "description": "The lesson text itself is under Lessons in this module's menu.",
         "fields": [
             {"name": "slug", "label": "File name", "type": "string", "readonly": True},
             {"name": "title", "label": "Lesson title", "type": "string"},
             {"name": "summary", "label": "Summary", "type": "text"},
             {"name": "check", "label": "Quick check", "type": "object",
              "fields": [{"name": "prompt", "label": "Question", "type": "text"}, opts_check]}]},
        {"name": "practice", "label": "Practice scenarios", "type": "object", "fields": [
            {"name": "intro", "label": "Intro", "type": "text"},
            {"name": "scenarios", "label": "Scenarios", "type": "object",
             "list": {"collapsible": {"collapsed": True, "summary": "{title}"}},
             "fields": [{"name": "title", "label": "Title", "type": "string"},
                        {"name": "setup", "label": "Setup", "type": "text"}, opts_practice]}]},
        {"name": "quiz", "label": "Knowledge check", "type": "object", "fields": [
            {"name": "pass", "label": "Passing score (%)", "type": "number"},
            {"name": "intro", "label": "Intro", "type": "text"},
            {"name": "questions", "label": "Questions", "type": "object",
             "list": {"collapsible": {"collapsed": True, "summary": "{prompt}"}},
             "fields": [{"name": "prompt", "label": "Question", "type": "text"}, opts_quiz,
                        {"name": "explanation", "label": "Explanation", "type": "text"}]}]},
        {"name": "case_return", "label": "Back to the opening case", "type": "object", "fields": [
            {"name": "intro", "label": "Intro", "type": "text"},
            {"name": "questions", "label": "Questions", "type": "text", "list": True}]},
        {"name": "takeaways", "label": "Key takeaways", "type": "text", "list": True},
        {"name": "closing", "label": "Closing", "type": "text",
         "description": "Leave a blank line between paragraphs."},
        {"name": "reflection", "label": "Reflection questions", "type": "object", "fields": [
            {"name": "intro", "label": "Intro", "type": "text"},
            {"name": "questions", "label": "Questions", "type": "text", "list": True}]},
    ]
    if has_audit:
        f.append({"name": "audit", "label": "Practice audit", "type": "object", "fields": [
            {"name": "title", "label": "Title", "type": "string"},
            {"name": "step_title", "label": "Step name (default: Practice audit)", "type": "string"},
            {"name": "intro", "label": "Intro", "type": "text"},
            {"name": "priorities_title", "label": "Priorities heading (default: Your top three priorities)", "type": "string"},
            {"name": "priorities_intro", "label": "Priorities intro", "type": "text"},
            {"name": "full_audit_link", "label": "Link to the full practice audit", "type": "boolean"},
            {"name": "complete_label", "label": "Complete button text", "type": "string"},
            {"name": "domains", "label": "Domains", "type": "object",
             "list": {"collapsible": {"collapsed": True, "summary": "{title}"}},
             "fields": [{"name": "title", "label": "Domain", "type": "string"},
                        {"name": "items", "label": "Items", "type": "text", "list": True}]},
            {"name": "full_link", "label": "Link to a full tool (optional)", "type": "object", "fields": [
                {"name": "title", "label": "Heading", "type": "string"},
                {"name": "text", "label": "Description", "type": "text"},
                {"name": "label", "label": "Link text", "type": "string"},
                {"name": "href", "label": "Link address", "type": "string"}]},
            {"name": "telehealth", "label": "Telehealth version (optional)", "type": "object", "fields": [
                {"name": "domain", "label": "Domain number to replace", "type": "number"},
                {"name": "title", "label": "Replacement domain title", "type": "string"},
                {"name": "items", "label": "Replacement items", "type": "text", "list": True},
                {"name": "item_changes", "label": "Other items reworded for telehealth", "type": "object", "list": True,
                 "fields": [{"name": "domain", "label": "Domain number", "type": "number"},
                            {"name": "item", "label": "Item number", "type": "number"},
                            {"name": "text", "label": "Telehealth wording", "type": "text"}]}]}]})
    return f


modules = []
for part in cur["parts"]:
    for m in part["modules"]:
        if not m.get("live"):
            continue
        n = f"{m['number']:02d}"
        d = f"content/modules/{n}"
        data = yaml.safe_load((ROOT / d / "module.yml").read_text(encoding="utf-8"))
        modules.append({
            "name": f"module-{n}", "label": f"Module {m['number']}: {m['title']}", "type": "group",
            "items": [
                {"name": f"m{n}-lessons", "label": "Lessons", "type": "collection", "path": d,
                 "format": "code", "subfolders": False, "exclude": ["references.md", "module.yml"]},
                {"name": f"m{n}-module", "label": "Overview, quizzes and wrap-up", "type": "file",
                 "path": f"{d}/module.yml", "format": "yaml", "fields": module_fields("audit" in data)},
                {"name": f"m{n}-references", "label": "References", "type": "file",
                 "path": f"{d}/references.md", "format": "code"},
            ]})

config = {
    "content": [
        {"name": "modules", "label": "Modules", "type": "group", "items": modules},
        {"name": "pages", "label": "Other pages", "type": "group", "items": [
            {"name": "intro-pages", "label": "Before We Begin, part introductions, and Appendices B and D", "type": "collection",
             "path": "content/pages", "format": "code"},
            {"name": "glossary", "label": "Glossary", "type": "file", "path": "content/glossary.json", "format": "code"},
            {"name": "practice-audit", "label": "Practice audit (Appendix C)", "type": "file",
             "path": "content/practice-audit.yml", "format": "code"},
            {"name": "practice-audit-telehealth", "label": "Practice audit, telehealth changes", "type": "file",
             "path": "content/practice-audit-telehealth.yml", "format": "code"},
            {"name": "advocacy-assessment", "label": "Advocacy self-assessment (Appendix E)", "type": "file",
             "path": "content/advocacy-assessment.yml", "format": "code"},
            {"name": "final-assessment", "label": "Final assessment", "type": "file",
             "path": "content/final-assessment.yml", "format": "code"},
        ]},
    ],
    "settings": {"content": {"merge": True}},
}

header = ("# Pages CMS editor configuration (app.pagescms.org). Generated by tools/make_pages_cms.py;\n"
          "# rerun that script instead of editing this file by hand.\n")
(ROOT / ".pages.yml").write_text(header + yaml.safe_dump(config, sort_keys=False, allow_unicode=True, width=1000),
                                 encoding="utf-8")
print(f"wrote .pages.yml with {len(modules)} modules")
