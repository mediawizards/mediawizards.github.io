"""Builds the Denwix hub page for mediawizards.github.io from _build/tools.json.

  python _build/build.py      # writes index.html, 404.html, sitemap.xml, robots.txt

Folders starting with "_" are not published by GitHub Pages (Jekyll), so this script stays private.
tools.json is a copy of neocities-site/data/tools.json (the 178 tools listed on denwix.com).
"""
from __future__ import annotations

import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://mediawizards.github.io"
PER_CAT = 8  # a short, useful pick per topic; the full list lives on denwix.com/free-tools/

sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "neocities-site"))
from src.template import SOCIAL  # noqa: E402  (same denwix.com social accounts as the other sites)

CATS = [  # (category in tools.json, heading, one plain line about it)
    ("SEO", "SEO checks", "Find what holds a page back in search, then fix titles, tags and links."),
    ("Images", "Images", "Convert, shrink and resize images so pages load fast."),
    ("Developer", "Developer tools", "Format, validate and convert code and data in a few clicks."),
    ("Text", "Text tools", "Count, clean, sort and change text without a word processor."),
    ("Web & network", "Web and network", "Look up DNS, headers, IPs and links when a site acts up."),
    ("Security", "Security", "Make strong passwords and hashes, and check certificates."),
    ("Converters & calculators", "Converters and calculators", "Units, numbers, time and quick charts."),
    ("Email", "Email", "Build signatures, preview HTML mail and set up DMARC."),
    ("Audio & media", "Audio and media", "Test your mic, camera and speakers, or record a voice note."),
]


def social_html() -> str:
    out = []
    for label, href, color, path in SOCIAL:
        out.append(f'      <a class="soc" href="{href}" target="_blank" rel="noopener" title="{label}" style="--c:{color}">'
                   f'<span class="sr">{label}</span><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" '
                   f'focusable="false"><path fill="currentColor" d="{path}"/></svg></a>')
    return "\n".join(out)


def page(title: str, desc: str, canonical: str, body: str, schema=None, robots: str = "index, follow") -> str:
    ld = ""
    if schema:
        ld = '\n<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Denwix">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">{ld}
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/">den<b>wix</b></a>
    <nav><a href="#tools">Tools</a><a href="#crawler">Crawler</a><a href="https://denwix.com/free-tools/" rel="noopener">All tools</a></nav>
  </div>
</header>
{body}
<footer class="foot">
  <div class="wrap">
    <div class="social">
{social_html()}
    </div>
    <p>Denwix &middot; free web tools at <a href="https://denwix.com/" rel="noopener">denwix.com</a></p>
  </div>
</footer>
</body>
</html>
"""


def main() -> None:
    tools = json.load(open(os.path.join(HERE, "tools.json"), encoding="utf-8"))
    by_cat: dict = {}
    for t in tools:
        by_cat.setdefault(t["category"], []).append(t)

    sections = []
    for cat, heading, line in CATS:
        items = by_cat.get(cat, [])[:PER_CAT]
        if not items:
            continue
        links = "\n".join(f'        <li><a href="{t["url"]}" rel="noopener">{html.escape(t["name"])}</a></li>' for t in items)
        total = len(by_cat.get(cat, []))
        sections.append(f"""    <section class="cat">
      <h3>{html.escape(heading)} <span>{total} tools</span></h3>
      <p>{html.escape(line)}</p>
      <ul>
{links}
      </ul>
    </section>""")

    body = f"""<section class="hero">
  <div class="wrap">
    <p class="eyebrow">Free web tools</p>
    <h1>Denwix: {len(tools)} free tools for people who build and run websites</h1>
    <p class="lede">Check your SEO, shrink images, format code and clean up text. Open a tool, do the job, close the tab. No account needed.</p>
    <p class="cta"><a class="btn" href="https://denwix.com/free-tools/" rel="noopener">Browse all tools</a><a class="btn ghost" href="https://denwix.com/seo-checker/" rel="noopener">Check a page's SEO</a></p>
  </div>
</section>

<main class="wrap">
  <section class="intro">
    <h2>What Denwix is</h2>
    <p><a href="https://denwix.com/" rel="noopener">Denwix</a> is a collection of small, focused web tools. Each one does a single job well, from checking a page title to converting a PNG to WebP.</p>
    <p>Many of the tools run right in your browser, so your files stay on your device. There is nothing to install and no sign-up.</p>
  </section>

  <section id="tools">
    <h2>Popular tools by topic</h2>
    <div class="grid">
{chr(10).join(sections)}
    </div>
    <p class="more"><a href="https://denwix.com/free-tools/" rel="noopener">See the full list of {len(tools)} tools &rarr;</a></p>
  </section>

  <section id="crawler" class="crawler">
    <h2>Need to check a whole site?</h2>
    <p>The <a href="https://denwix.com/denwix-seo-crawler/" rel="noopener">Denwix SEO Crawler</a> is a desktop app that crawls every page of a website and lists broken links, redirects, missing titles and other SEO problems in one report.</p>
  </section>
</main>"""

    title = "Denwix \u2014 Free SEO, Image, Developer and Text Tools"
    desc = (f"Denwix offers {len(tools)} free web tools: SEO checker, image converter, JSON formatter, "
            "password generator and more. No sign-up, many run in your browser.")
    schema = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Denwix", "url": f"{SITE}/",
         "description": desc, "inLanguage": "en"},
        {"@context": "https://schema.org", "@type": "Organization", "name": "Denwix", "url": "https://denwix.com/",
         "sameAs": [s[1] for s in SOCIAL if "wa.me" not in s[1]]},
    ]
    w = lambda name, text: open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(text)
    w("index.html", page(title, desc, f"{SITE}/", body, schema))
    w("404.html", page("Page not found \u2014 Denwix", "This page could not be found.", f"{SITE}/",
                       """<main class="wrap nf"><h1>That page is not here</h1>
  <p>Go back to the <a href="/">Denwix tools overview</a> or open the <a href="https://denwix.com/free-tools/" rel="noopener">full tool list</a>.</p></main>"""))
    w("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                     f"  <url><loc>{SITE}/</loc></url>\n</urlset>\n")
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(tools), "tools,", len(sections), "sections")


if __name__ == "__main__":
    main()
