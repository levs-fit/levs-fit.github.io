#!/usr/bin/env python3
"""Show the "v" of LEvS-fit as a Greek nu, like in the logo.

The pages keep the Latin spelling "LEvS-fit" in their text, so search engines and
copy-paste find "levs-fit". After each render this script wraps that "v" in
<span class="nu"><span class="nu-v">v</span></span>; styles.scss draws a nu and hides the v visually.
Only visible text is changed: <title>, attributes, <head>, <script>, <style>,
<pre> and <code> (for example the BibTeX) keep the plain Latin spelling.
Runs automatically after `quarto render` (post-render in _quarto.yml).
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "_site")
# Whole blocks left untouched (their content can contain "<" that is not a tag).
PROTECT = re.compile(
    r"(<(head|script|style|pre|code|textarea|title)\b[^>]*>.*?</\2\s*>|<!--.*?-->)",
    re.S | re.I,
)
TAG = re.compile(r"(<[^>]+>)")
WORD = re.compile(r"\bLEvS(?=-fit|\b)")


def wrap_text(chunk):
    # Change only the text between tags, never attributes.
    return "".join(
        part if part.startswith("<") else WORD.sub('LE<span class="nu"><span class="nu-v">v</span></span>S', part)
        for part in TAG.split(chunk)
    )


def process(html):
    out, pos = [], 0
    for m in PROTECT.finditer(html):
        out.append(wrap_text(html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(wrap_text(html[pos:]))
    return "".join(out)


count = 0
for dirpath, _, files in os.walk(SITE):
    for name in files:
        if name.endswith(".html") and not name.startswith("google"):
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as f:
                html = f.read()
            new = process(html)
            if new != html:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
                count += 1
print(f"nu glyph: updated {count} pages")
