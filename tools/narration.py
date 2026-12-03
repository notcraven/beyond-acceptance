"""Narration: tag every readable block on listenable pages, and name its audio file.

build.py calls annotate() on lesson pages and module overviews. Each readable block
(heading, paragraph, list item, table cell, callout title, lesson card text) gets
data-tts="<id>", where <id> is a hash of the voice and the exact text to speak.
The audio for that block lives at assets/audio/<id>.mp3. Editing a paragraph changes
its id, so only edited paragraphs need new audio.

tools/make_audio.py reads the list of needed ids and generates any that are missing.
"""
import hashlib
import re

from bs4 import BeautifulSoup

VOICE = "af_heart"          # Kokoro v1.0 voice Cort chose, December 3, 2026
SPEED = 1.0
BLOCKS = ["h1", "h2", "h3", "h4", "p", "li", "th", "td"]
BLOCK_CLASSES = {"admonition-title", "lc-t", "lc-s"}
SKIP_CLASSES = {"lesson-end", "meta", "lc-min", "lc-n"}

# How certain strings should sound. Changing this list regenerates the affected audio.
SAY = [
    (r"LGBTQIA2S\+", "LGBTQIA2S plus"),
    (r"LGBTQIA\+", "LGBTQIA plus"),
    (r"LGBTQ\+", "LGBTQ plus"),
    (r"\bN/A\b", "N A"),
    (r"\be\.g\.,?", "for example,"),
    (r"\bi\.e\.,?", "that is,"),
    (r"(?<=[A-Za-z])/(?=[A-Za-z])", ", "),
    (r"\s*·\s*", ", "),
]


def speakable(text):
    text = re.sub(r"\s+", " ", text).strip()
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return re.sub(r"\s+", " ", text).strip()


def audio_id(spoken):
    return hashlib.sha1(f"{VOICE}|{SPEED}|{spoken}".encode("utf-8")).hexdigest()[:16]


def _is_block(el):
    if el.name in BLOCKS:
        if el.name == "li" and el.parent is not None and "lesson-cards" in (el.parent.get("class") or []):
            return False
        return True
    return bool(BLOCK_CLASSES & set(el.get("class") or []))


def _skipped(el):
    for a in [el, *el.parents]:
        if a.name in ("nav", "script", "style") or a.has_attr("hidden"):
            return True
        if SKIP_CLASSES & set(a.get("class") or []):
            return True
    return False


def annotate(html, region_selector):
    """Tag blocks inside every region matching region_selector. Returns (html, {id: spoken_text})."""
    soup = BeautifulSoup(html, "html.parser")
    needed = {}
    for region in soup.select(region_selector):
        for el in region.find_all(True):
            if not _is_block(el) or _skipped(el):
                continue
            if any(_is_block(a) for a in el.parents if a is not region and region in a.parents):
                continue                       # an outer block already reads this text
            spoken = speakable(el.get_text(" "))
            if not spoken:
                continue
            aid = audio_id(spoken)
            el["data-tts"] = aid
            needed[aid] = spoken
    return str(soup), needed
