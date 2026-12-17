#!/usr/bin/env python3
"""Build the signscore GitHub Pages site into _site/.

Plain markdown -> static HTML with one small template: README is the
landing page, docs/ and languages/ become pages, LICENSING.md gets its
own page. Relative links to .md files are rewritten to the built
.html pages; links into lexicon/ and data/ point at the repo, where
the JSON lives. No JavaScript, nothing tracked -- the site is a view
of the repo, never a second source.
"""
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
REPO = "https://github.com/LaPingvino/signscore/blob/main/"

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — SignScore</title>
<style>
  body {{ margin:0; font-family: system-ui, sans-serif; background:#f7f3ea; color:#263238; }}
  nav {{ padding: 12px 22px; background:#263238; }}
  nav a {{ color:#f7f3ea; margin-right:16px; text-decoration:none; font-weight:600; }}
  main {{ max-width: 82ch; margin: 0 auto; padding: 18px 22px 40px; background:#fff; }}
  a {{ color:#9b7b4f; }}
  code {{ background:#f7f3ea; padding:0 4px; }}
  pre {{ background:#f7f3ea; padding:10px; overflow:auto; }}
  table {{ border-collapse: collapse; }}
  th, td {{ border:1px solid #ddd3bd; padding:4px 8px; text-align:left; }}
</style>
</head>
<body>
<nav>
  <a href="{prefix}index.html">Playground</a>
  <a href="{prefix}about.html">SignScore</a>
  <a href="{prefix}docs/roadmap.html">The gaps (signer baiting)</a>
  <a href="{prefix}docs/format.html">Format</a>
  <a href="{prefix}licensing.html">Licensing</a>
  <a href="https://github.com/LaPingvino/signscore">GitHub</a>
</nav>
<main>
{body}
</main>
</body>
</html>
"""


def rewrite_links(html: str, prefix: str) -> str:
    # .md links -> built pages (LICENSING.md has a root-level page).
    html = re.sub(r'href="LICENSING\.md"', 'href="' + prefix + 'licensing.html"', html)
    html = re.sub(r'href="((?:docs|languages)/[a-z0-9-]+)\.md"', r'href="' + prefix + r"\1.html\"", html)
    html = re.sub(r'href="(docs/[a-z0-9-]+)\.md"', r'href="' + prefix + r"\1.html\"", html)
    # JSON/data links -> the repo, where the files live.
    html = re.sub(r'href="((?:lexicon|data|corpus|examples|tools)/[^"]+)"',
                  'href="' + REPO + r'\1"', html)
    return html


def build(src: Path, dest: Path, title: str, prefix: str):
    text = src.read_text(encoding="utf-8")
    body = markdown.markdown(text, extensions=["tables", "fenced_code"])
    body = rewrite_links(body, prefix)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(TEMPLATE.format(title=title, prefix=prefix, body=body), encoding="utf-8")
    print("built", dest.relative_to(OUT))


def main():
    # The playground (built from akvarelo's web-sign by the Pages
    # workflow) owns the site root: index.html, sign.wasm, lexica.
    # This script only adds the documentation pages around it, so it
    # never wipes _site.
    OUT.mkdir(parents=True, exist_ok=True)
    build(ROOT / "README.md", OUT / "about.html", "SignScore", "")
    build(ROOT / "LICENSING.md", OUT / "licensing.html", "Licensing", "")
    for md in sorted((ROOT / "docs").glob("*.md")):
        build(md, OUT / "docs" / (md.stem + ".html"), md.stem, "../")
    for md in sorted((ROOT / "languages").glob("*.md")):
        build(md, OUT / "languages" / (md.stem + ".html"), md.stem, "../")


if __name__ == "__main__":
    sys.exit(main())
