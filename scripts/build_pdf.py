#!/usr/bin/env python3
"""Typeset both full texts as PDF with markdown-it-py, headless Chrome and pypdf."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import html
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import unquote

from markdown_it import MarkdownIt
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/djchrisssssss/taiwan-national-strategy"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
FONTS = {"en": '"Times New Roman", "Songti TC", serif', "zh-TW": '"Times New Roman", "Songti TC", serif'}
CSS = """
@page { size: A4; margin: 22mm 20mm 20mm; @bottom-center { content: counter(page); font: 9pt "Times New Roman"; } }
body { font: 10.5pt/1.6 FONT; color: #111; overflow-wrap: break-word; }
h1 { font-size: 19pt; line-height: 1.35; break-before: page; }
h1:first-of-type { break-before: auto; margin-top: 30mm; font-size: 23pt; }
h2 { font-size: 14.5pt; margin-top: 1.6em; } h3 { font-size: 12.5pt; } h4 { font-size: 11pt; }
h1, h2, h3, h4 { break-after: avoid; }
p, li { orphans: 2; widows: 2; } hr { display: none; }
a { color: #123a6b; text-decoration: none; }
blockquote { margin: 1em 0; padding: .1em 1em; border-left: 2pt solid #888; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; line-height: 1.4; margin: 1em 0; }
thead { display: table-header-group; } tr { break-inside: avoid; }
th, td { border: .5pt solid #999; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #eee; } td:first-child, th:first-child { min-width: 3.5em; }
.ref { font-size: 8.5pt; line-height: 1.4; margin: .4em 0; }
"""


def slug(text):
    """Reproduce the heading anchors GitHub generates."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def seen_ids(page):
    return re.findall(r' id="([^"]+)"', page)


def body(source, tag, folder):
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    source = re.sub(r"</?details>", "", source)
    source = re.sub(r"^(\*\*v[\d.]+ · .*?\*\*) \| .*$", r"\1", source, count=1, flags=re.M)
    source = re.sub(r"<summary>(.*?)</summary>", r"\n### \1\n", source)
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    tokens = md.parse(source)
    seen, defined = {}, set(re.findall(r"^\[(\d+)\] ", source, flags=re.M))
    for i, token in enumerate(tokens):
        if token.type == "heading_open":
            name = slug("".join(c.content for c in tokens[i + 1].children if c.type in ("text", "code_inline")))
            count = seen.get(name, 0)
            seen[name] = count + 1
            token.attrSet("id", f"{name}-{count}" if count else name)
        if token.type == "paragraph_open":
            match = re.match(r"\[(\d+)\] ", tokens[i + 1].content)
            if match:
                token.attrSet("id", f"ref-{match[1]}")
                token.attrSet("class", "ref")
        for child in token.children or []:
            href = child.attrGet("href") if child.type == "link_open" else None
            if href and not re.match(r"[a-z]+:|#", href):
                path, _, anchor = href.partition("#")
                target = os.path.relpath((ROOT / folder / path).resolve(), ROOT)
                child.attrSet("href", f"{REPO}/blob/{tag}/{target}" + (f"#{anchor}" if anchor else ""))
    out = md.renderer.render(tokens, md.options, {})
    # Link numeric citations to the bibliography, leaving each entry's own label alone.
    out = re.sub(r"(?<!\">)\[(\d+)\]", lambda m: f'<a href="#ref-{m[1]}">{m[0]}</a>' if m[1] in defined else m[0], out)
    # Percent-encoded Chinese anchors exceed the PDF name limit, so number them.
    ids = {name: f"s{n}" for n, name in enumerate(seen_ids(out))}
    broken = {unquote(h) for h in re.findall(r'href="#([^"]+)"', out)} - set(ids)
    if broken:
        raise SystemExit(f"links to missing anchors: {sorted(broken)}")
    out = re.sub(r' id="([^"]+)"', lambda m: f' id="{ids[m[1]]}"', out)
    return re.sub(r'href="#([^"]+)"', lambda m: f'href="#{ids[unquote(m[1])]}"', out)


def build(lang, out_dir):
    folder = f"docs/{lang}"
    source = (ROOT / folder / "full-text.md").read_text(encoding="utf-8")
    title = re.match(r"# (.+)", source)[1]
    version, date = re.search(r"\*\*(v[\d.]+) · (\d{4}-\d\d-\d\d)", source).groups()
    content = body(source, version, folder)
    page = (f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<style>{CSS.replace("FONT", FONTS[lang])}</style><body>{content}</body></html>')
    target = out_dir / f"taiwan-national-strategy-{version}-{lang}.pdf"
    with tempfile.TemporaryDirectory() as tmp:
        web, raw = Path(tmp) / "page.html", Path(tmp) / "raw.pdf"
        web.write_text(page, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", f"--user-data-dir={tmp}/profile", "--disable-gpu",
                        "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        f"--print-to-pdf={raw}", web.as_uri()], check=True, capture_output=True, timeout=600)
        writer = PdfWriter(clone_from=PdfReader(raw))
        stamp = "D:" + date.replace("-", "") + "000000+08'00'"
        writer.add_metadata({"/Title": title, "/Author": "Kris Lai", "/Subject": f"{version}, CC BY 4.0",
                             "/CreationDate": stamp, "/ModDate": stamp})
        writer.write(target)
    print(target, len(PdfReader(target).pages), "pages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "output/pdf")
    out_dir = parser.parse_args().out
    out_dir.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda language: build(language, out_dir), ("en", "zh-TW")))
