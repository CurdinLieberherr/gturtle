"""
Build the gturtle website from the Markdown lessons.

    lessons/en/*.md  ->  English page
    lessons/km/*.md  ->  Khmer page

English is the instructor's language: every lesson must exist in lessons/en/.
The Khmer page uses the file with the same name from lessons/km/, or the English
one if there is no translation yet.

DEFAULT_LANG decides which page visitors see at the main address:
    DEFAULT_LANG = "km"  ->  Khmer at  .../gturtle/      English at  .../gturtle/en/
    DEFAULT_LANG = "en"  ->  English at .../gturtle/      Khmer at    .../gturtle/km/

Run locally:   pip3 install markdown   then   python3 build.py
Then open _site/index.html in your browser.

Rules inside a lesson file
--------------------------
  # Title                        first line = lesson title (also used in the menu)
  ```python ... ```              a code box
  code box + ![caption](img)     code on the left, picture on the right (caption optional)
                                 the picture can also be a video: images/name.mp4
  ```solution ... ```            like a python code box, but hidden until the student
                                 clicks "Show solution" (use it for exercises)
  code box + ```output ... ```   code on the left, console result on the right
  ![caption](img) on its own     full-width picture with caption
  | table |                      a table (like the calculations in lesson 5)

The file names decide the order (00-, 01-, 02-, ...). The part after the number
is the link name, e.g. 02-repeat.md -> #repeat. Use the same file names in en/ and km/.
If a Khmer file is missing, the English one is used.
"""
import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "_site"

# Language shown when someone opens the website (main address)
DEFAULT_LANG = "km"

LANGS = {
    "en": dict(
        title="Introduction to Programming with gturtle",
        sub="Learn to code by drawing with a turtle in TigerJython.",
        lessons="Lessons", copy="Copy", copied="Copied!", result="Result",
        solution="Show solution",
        open="Open WebTigerJython", top="Back to top",
    ),
    "km": dict(
        title="ការណែនាំអំពីការសរសេរកម្មវិធីជាមួយ gturtle",
        sub="រៀនសរសេរកូដ ដោយគូររូបជាមួយអណ្តើក នៅក្នុង TigerJython។",
        lessons="មេរៀន", copy="ចម្លង", copied="បានចម្លង!", result="លទ្ធផល",
        solution="បង្ហាញចម្លើយ",
        open="បើក WebTigerJython", top="ត្រឡប់ទៅខាងលើ",
    ),
}

# ---------------------------------------------------------------- code colours
KEYWORDS = {"from", "import", "repeat", "while", "if", "elif", "else", "def", "True",
            "False", "and", "or", "not", "break", "print", "return", "for", "in"}
TOKEN = re.compile(r'(#[^\n]*)|("[^"\n]*"|\'[^\'\n]*\')|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)|(.)', re.S)


def highlight(src):
    """Colour Python code like TigerJython: keywords, numbers, strings, comments."""
    out = []
    for comment, string, number, word, other in TOKEN.findall(src):
        if comment:
            out.append(f'<span class="c">{html.escape(comment)}</span>')
        elif string:
            out.append(f'<span class="s">{html.escape(string)}</span>')
        elif number:
            out.append(f'<span class="n">{number}</span>')
        elif word:
            out.append(f'<span class="k">{word}</span>' if word in KEYWORDS else word)
        else:
            out.append(html.escape(other))
    return "".join(out)


def code_box(code, ui):
    return (f'<div class="code"><button class="copy" type="button" data-copied="{ui["copied"]}">'
            f'{ui["copy"]}</button><pre><code>{highlight(code.rstrip())}</code></pre></div>')


# ------------------------------------------- "code left, result right" examples
EXAMPLE = re.compile(
    r'^```(?P<kind>python|solution)[ \t]*\n(?P<code>.*?)\n```[ \t]*\n'  # a code block ...
    r'(?:[ \t]*\n)?'                                          # (optional blank line)
    r'(?:!\[(?P<cap>[^\]]*)\]\((?P<img>[^)\s]+)\)[ \t]*$'     # ... followed by a picture
    r'|```output[ \t]*\n(?P<out>.*?)\n```[ \t]*$)?',          # ... or by an output block
    re.S | re.M)


VIDEO = (".mp4", ".webm", ".mov")


def media(src, alt):
    """A picture, or a video that plays by itself in a loop (like a moving picture)."""
    if src.lower().endswith(VIDEO):
        return (f'<video src="{src}" autoplay loop muted playsinline preload="metadata" '
                f'aria-label="{html.escape(alt)}"></video>')
    return f'<img src="{src}" alt="{html.escape(alt)}" loading="lazy">'


def lesson_to_html(text, ui, prefix):
    stash = []  # HTML we build ourselves, kept away from the Markdown converter

    def make_example(m):
        right = ""
        if m["img"]:
            cap = f'<figcaption>{html.escape(m["cap"])}</figcaption>' if m["cap"] else ""
            right = (f'<figure class="result"><div class="label">{ui["result"]}</div>'
                     f'{media(prefix + m["img"], m["cap"] or ui["result"])}{cap}</figure>')
        elif m["out"] is not None:
            right = (f'<figure class="result text"><div class="label">{ui["result"]}</div>'
                     f'<div class="console">{html.escape(m["out"])}</div></figure>')
        cls = "example" if right else "example single"
        left = code_box(m["code"], ui)
        if m["kind"] == "solution":
            left = (f'<details class="solution"><summary>{ui["solution"]}</summary>{left}</details>')
        stash.append(f'<div class="{cls}">{left}{right}</div>')
        return f"\n\nSTASH{len(stash) - 1}END\n\n"

    text = EXAMPLE.sub(make_example, text)
    body = markdown.markdown(text, extensions=["tables"])

    # put the examples back
    body = re.sub(r"<p>STASH(\d+)END</p>", lambda m: stash[int(m[1])], body)

    # a picture on its own -> full-width figure with caption
    body = re.sub(
        r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>',
        lambda m: (f'<figure class="wide">{media(prefix + m[2], html.unescape(m[1]))}'
                   f'<figcaption>{m[1]}</figcaption></figure>'),
        body)

    # tables: same style as before, coloured code, bold result column
    body = body.replace("<table>", '<table class="calc">')
    body = re.sub(r"<td><code>(.*?)</code></td>",
                  lambda m: f"<td><code>{highlight(html.unescape(m[1]))}</code></td>", body)
    body = re.sub(r"(</code></td>\s*)<td>", r'\1<td class="r">', body)
    return body


# ------------------------------------------------------------------ the pages
def read_lessons(lang):
    """Yield (link-name, title, markdown) for each lesson, in file-name order."""
    for en_file in sorted((ROOT / "lessons" / "en").glob("*.md")):
        path = ROOT / "lessons" / lang / en_file.name
        if not path.exists():
            path = en_file  # no translation yet -> use English
        text = path.read_text(encoding="utf-8").lstrip("﻿")
        first, _, rest = text.partition("\n")
        slug = re.sub(r"^\d+[-_ ]*", "", en_file.stem) or en_file.stem
        yield slug, first.lstrip("#").strip(), rest


def page_folder(lang):
    """Where a language lives: "" for the default language, otherwise "en/" or "km/"."""
    return "" if lang == DEFAULT_LANG else f"{lang}/"


def page_root(lang):
    """Path from a language's page back to the main folder (for images, CSS, ...)."""
    return "" if lang == DEFAULT_LANG else "../"


def link_to(target, current):
    """Link from the page in `current` language to the page in `target` language."""
    if target == current:
        return "./"
    return (page_root(current) + page_folder(target)) or "./"


def build_page(lang):
    ui = LANGS[lang]
    prefix = page_root(lang)
    nav, sections = [], []
    for slug, title, text in read_lessons(lang):
        nav.append(f'<li><a href="#{slug}">{html.escape(title)}</a></li>')
        sections.append(f'<section id="{slug}"><h2>{html.escape(title)}</h2>'
                        f'{lesson_to_html(text, ui, prefix)}</section>')
    en_href, km_href = link_to("en", lang), link_to("km", lang)
    on = lambda l: "on" if l == lang else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ui["title"]}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body class="lang-{lang}">
<header class="top">
  <div class="brand"><span class="logo">⚽</span> Computer Class - Salt Academy Cambodia</div>
  <nav class="langs"><a class="{on('en')}" href="{en_href}" data-lang="en">English</a><a class="{on('km')}" href="{km_href}" data-lang="km">ភាសាខ្មែរ</a></nav>
</header>
<div class="layout">
<aside class="side"><div class="side-inner"><div class="side-title">{ui["lessons"]}</div><ol>{"".join(nav)}</ol>
<a class="tj" href="https://webtigerjython.ethz.ch" target="_blank" rel="noopener">{ui["open"]} ↗</a></div></aside>
<main>
<div class="hero"><h1>{ui["title"]}</h1><p>{ui["sub"]}</p></div>
{"".join(sections)}
<footer><a href="#">{ui["top"]} ↑</a></footer>
</main>
</div>
<script src="{prefix}script.js"></script>
</body>
</html>
"""


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    for lang in LANGS:
        folder = OUT / page_folder(lang)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(build_page(lang), encoding="utf-8")
    for folder in ("images", "fonts"):
        shutil.copytree(ROOT / folder, OUT / folder)
    for file in ("style.css", "script.js"):
        shutil.copy(ROOT / file, OUT / file)
    (OUT / ".nojekyll").touch()
    print(f"Built {OUT}")


if __name__ == "__main__":
    main()
