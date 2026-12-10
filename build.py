#!/usr/bin/env python3
"""
Builds the Create Astronautics Wiki from content/*.md into _site/.

Every article is written once, in Markdown with a small front-matter block, and comes out as:
  - <slug>.html       the Wikipedia-style page people read
  - <slug>.md         a clean Markdown copy for AI assistants and scripts
  - llms.txt          an index of every page (https://llmstxt.org)
  - llms-full.txt     every page in one file, for loading the whole wiki into an AI's context at once
  - search-index.json, sitemap.xml, robots.txt, all-pages.html

Usage:  pip install markdown  &&  python build.py
        (set SITE_URL to override the public address, e.g. for a custom domain)
"""
import datetime
import html
import json
import os
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
ASSETS = ROOT / "assets"
OUT = ROOT / "_site"

SITE_NAME = "Create Astronautics Wiki"
SITE_TAGLINE = "The free space-flight encyclopedia"
SITE_URL = os.environ.get("SITE_URL", "https://mazijoni.github.io/create-astronautics-wiki").rstrip("/")
WIKI_REPO = "https://github.com/mazijoni/create-astronautics-wiki"
MOD_REPO = "https://github.com/mazijoni/create-astronautics"

# Sidebar sections, in order. Each article's front matter says which one it belongs to.
SECTIONS = ["Basics", "Gameplay", "Worlds", "Blocks and items", "Developers", "About"]

WIKILINK = re.compile(r"\[\[([^\]|#]+)(#[^\]|]+)?(?:\|([^\]]+))?\]\]")


def parse_page(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---\n"):
        head, body = text[4:].split("\n---\n", 1)
        for line in head.splitlines():
            if line.strip() and ":" in line:
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip()
    slug = path.stem
    infobox = [(k[len("infobox."):], v) for k, v in meta.items() if k.startswith("infobox.")]
    return {
        "slug": slug,
        "title": meta.get("title", slug),
        "summary": meta.get("summary", ""),
        "section": meta.get("section", "Basics"),
        "order": int(meta.get("order", "50")),
        "image": meta.get("image"),
        "caption": meta.get("caption", ""),
        "infobox_title": meta.get("infobox", meta.get("title", slug)),
        "infobox": infobox,
        "categories": [c.strip() for c in meta.get("categories", "").split(",") if c.strip()],
        "body": body.strip() + "\n",
        "source": f"content/{path.name}",
    }


def resolve_wikilinks(text, pages, ext, absolute=False):
    def repl(m):
        slug, anchor, label = m.group(1).strip(), m.group(2) or "", m.group(3)
        page = pages.get(slug)
        label = label or (page["title"] if page else slug)
        if page is None:
            print(f"  ! broken wikilink [[{slug}]]")
        href = (f"{SITE_URL}/" if absolute else "") + f"{slug}{ext}{anchor}"
        return f"[{label}]({href})"
    # Leave [[...]] alone inside fenced code blocks and inline code.
    parts = CODE.split(text)
    return "".join(part if CODE.fullmatch(part) else WIKILINK.sub(repl, part) for part in parts)


CODE = re.compile(r"(```.*?```|`[^`\n]+`)", re.S)


def inline_md(text, pages):
    """Markdown for a single infobox value - links allowed, no paragraph wrapper."""
    out = markdown.markdown(resolve_wikilinks(text, pages, ".html"))
    return re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)


def render_body(page, pages):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "admonition", "sane_lists", "md_in_html"],
                           extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})
    body = md.convert(resolve_wikilinks(page["body"], pages, ".html"))
    # Wikipedia-style "hatnote" and note boxes written as > **Note:** ... blockquotes
    body = body.replace("<table>", '<table class="wikitable">')
    return body, md.toc_tokens


def render_toc(tokens):
    if not tokens:
        return ""
    def items(toks, prefix=""):
        out = []
        for i, t in enumerate(toks, 1):
            num = f"{prefix}{i}"
            sub = items(t["children"], num + ".") if t.get("children") else ""
            out.append(f'<li class="toc-level-{t["level"]}"><a href="#{t["id"]}"><span class="tocnumber">{num}</span> '
                       f'<span class="toctext">{t["name"]}</span></a>{sub}</li>')
        return "<ul>" + "".join(out) + "</ul>"
    return items(tokens)


def render_infobox(page, pages):
    if not page["infobox"] and not page["image"]:
        return ""
    rows = []
    if page["image"]:
        rows.append(f'<tr><td colspan="2" class="infobox-image"><img src="assets/{page["image"]}" alt="{html.escape(page["infobox_title"])}" '
                    f'loading="lazy"><div class="infobox-caption">{inline_md(page["caption"], pages)}</div></td></tr>')
    for key, value in page["infobox"]:
        if key.startswith("_"):
            rows.append(f'<tr><th colspan="2" class="infobox-header">{html.escape(key[1:].replace("_", " "))}</th></tr>')
        else:
            rows.append(f'<tr><th scope="row">{html.escape(key.replace("_", " "))}</th><td>{inline_md(value, pages)}</td></tr>')
    above = f'<tr><th colspan="2" class="infobox-above">{html.escape(page["infobox_title"])}</th></tr>'
    return f'<table class="infobox"><tbody>{above}{"".join(rows)}</tbody></table>'


def sidebar(pages, current):
    out = []
    for section in SECTIONS:
        members = sorted((p for p in pages.values() if p["section"] == section and p["slug"] != "index"),
                         key=lambda p: (p["order"], p["title"]))
        if not members:
            continue
        links = "".join(f'<li{" class=selected" if p["slug"] == current else ""}><a href="{p["slug"]}.html">{html.escape(p["title"])}</a></li>'
                        for p in members)
        out.append(f'<nav class="portal"><h3>{section}</h3><ul>{links}</ul></nav>')
    return "".join(out)


TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")


def build_html(page, pages, built):
    body, toc_tokens = render_body(page, pages)
    is_main = page["slug"] == "index"
    toc_html = "" if is_main else render_toc(toc_tokens)
    cats = "".join(f'<li><a href="all-pages.html#cat-{html.escape(c.lower().replace(" ", "-"))}">{html.escape(c)}</a></li>'
                   for c in page["categories"])
    catlinks = f'<div class="catlinks"><a href="all-pages.html">Categories</a>: <ul>{cats}</ul></div>' if cats else ""
    jsonld = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "headline": page["title"], "description": page["summary"],
        "url": f"{SITE_URL}/{page['slug']}.html", "dateModified": built,
        "about": {"@type": "SoftwareApplication", "name": "Create Astronautics",
                  "applicationCategory": "GameModification", "codeRepository": MOD_REPO},
        "encoding": {"@type": "MediaObject", "encodingFormat": "text/markdown",
                     "contentUrl": f"{SITE_URL}/{page['slug']}.md"},
    }
    replacements = {
        "{{title}}": html.escape(page["title"]),
        "{{page_title}}": SITE_NAME if is_main else f"{html.escape(page['title'])} - {SITE_NAME}",
        "{{site_name}}": SITE_NAME,
        "{{tagline}}": SITE_TAGLINE,
        "{{summary}}": html.escape(page["summary"]),
        "{{slug}}": page["slug"],
        "{{canonical}}": f"{SITE_URL}/{page['slug']}.html",
        "{{site_url}}": SITE_URL,
        "{{infobox}}": render_infobox(page, pages),
        "{{body}}": body,
        "{{toc}}": toc_html,
        "{{toc_class}}": "no-toc" if not toc_html else "has-toc",
        "{{main_class}}": "main-page" if is_main else "article",
        "{{sidebar}}": sidebar(pages, page["slug"]),
        "{{catlinks}}": catlinks,
        "{{edit_url}}": f"{WIKI_REPO}/edit/main/{page['source']}",
        "{{history_url}}": f"{WIKI_REPO}/commits/main/{page['source']}",
        "{{talk_url}}": f"{WIKI_REPO}/issues",
        "{{mod_repo}}": MOD_REPO,
        "{{wiki_repo}}": WIKI_REPO,
        "{{built}}": built,
        "{{jsonld}}": json.dumps(jsonld),
    }
    out = TEMPLATE
    for k, v in replacements.items():
        out = out.replace(k, v)
    return out


def markdown_copy(page, pages, absolute=False):
    ext = ".md"
    body = resolve_wikilinks(page["body"], pages, ext, absolute)
    facts = ""
    if page["infobox"]:
        lines = [f"| {k.replace('_', ' ')} | {resolve_wikilinks(v, pages, ext, absolute)} |"
                 for k, v in page["infobox"] if not k.startswith("_")]
        facts = "| Property | Value |\n|---|---|\n" + "\n".join(lines) + "\n\n"
    head = f"# {page['title']}\n\n"
    if page["summary"]:
        head += f"> {page['summary']}\n\n"
    url = f"Source: {SITE_URL}/{page['slug']}.html\n\n"
    return head + url + facts + body


def main():
    pages = {p["slug"]: p for p in (parse_page(f) for f in sorted(CONTENT.glob("*.md")))}
    built = datetime.date.today().isoformat()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    (OUT / ".nojekyll").write_text("")

    # Generated "Special:AllPages" page, grouped by section and by category.
    all_lines = ["Every article on this wiki, by section and by category. AI assistants: see [llms.txt](llms.txt) "
                 "for the same list with summaries, or [llms-full.txt](llms-full.txt) for every page in one file.\n"]
    for section in SECTIONS:
        members = sorted((p for p in pages.values() if p["section"] == section), key=lambda p: (p["order"], p["title"]))
        if members:
            all_lines.append(f"## {section}\n")
            all_lines += [f"- [[{p['slug']}]] — {p['summary']}" for p in members]
            all_lines.append("")
    cats = {}
    for p in pages.values():
        for c in p["categories"]:
            cats.setdefault(c, []).append(p)
    all_lines.append("## Categories\n")
    for c in sorted(cats):
        cid = c.lower().replace(" ", "-")
        all_lines.append(f"### {c} {{#cat-{cid}}}\n")
        all_lines += [f"- [[{p['slug']}]]" for p in sorted(cats[c], key=lambda p: p["title"])]
        all_lines.append("")
    pages["all-pages"] = {"slug": "all-pages", "title": "All pages", "summary": "Index of every article on the wiki.",
                          "section": "About", "order": 99, "image": None, "caption": "", "infobox_title": "",
                          "infobox": [], "categories": [], "body": "\n".join(all_lines) + "\n",
                          "source": "build.py"}

    for page in pages.values():
        (OUT / f"{page['slug']}.html").write_text(build_html(page, pages, built), encoding="utf-8")
        (OUT / f"{page['slug']}.md").write_text(markdown_copy(page, pages), encoding="utf-8")

    ordered = [p for s in SECTIONS for p in sorted((p for p in pages.values() if p["section"] == s),
                                                    key=lambda p: (p["order"], p["title"]))]
    ordered = [pages["index"]] + [p for p in ordered if p["slug"] != "index"]

    # llms.txt - https://llmstxt.org
    llms = [f"# {SITE_NAME}", "",
            "> Reference wiki for Create Astronautics, a NeoForge 1.21.1 Minecraft mod (addon for Create, Create Aeronautics "
            "and Sable) that adds rockets, space suits, life support, Deep Space and the Moon, Mercury, Venus and Mars. "
            "Written so both players and AI assistants can learn how the mod works and build addons for it.", "",
            "Every page is available as plain Markdown by swapping `.html` for `.md`. "
            f"`{SITE_URL}/llms-full.txt` contains every page in one file. Facts were taken from the mod's source code "
            f"({MOD_REPO}); where this wiki and the source disagree, the source wins.", ""]
    for section in SECTIONS:
        members = [p for p in ordered if p["section"] == section and p["slug"] != "index"]
        if members:
            name = "Optional" if section == "About" else section
            llms.append(f"## {name}\n")
            llms += [f"- [{p['title']}]({SITE_URL}/{p['slug']}.md): {p['summary']}" for p in members]
            llms.append("")
    (OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

    full = [f"# {SITE_NAME} — full text\n", f"Generated {built} from {WIKI_REPO}. Mod source: {MOD_REPO}\n"]
    for p in ordered:
        if p["slug"] == "all-pages":
            continue
        full.append("\n\n---\n\n" + markdown_copy(p, pages, absolute=True))
    (OUT / "llms-full.txt").write_text("".join(full), encoding="utf-8")

    index = [{"slug": p["slug"], "title": p["title"], "summary": p["summary"], "section": p["section"],
              "text": re.sub(r"\s+", " ", re.sub(r"[#*`>|\[\]()_-]+", " ", p["body"]))[:4000]} for p in ordered]
    (OUT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    urls = "".join(f"<url><loc>{SITE_URL}/{p['slug']}.html</loc><lastmod>{built}</lastmod></url>" for p in ordered)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (OUT / "robots.txt").write_text(
        "# AI crawlers and assistants are welcome - this wiki exists to be read by them.\n"
        "User-agent: *\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\nUser-agent: Claude-User\nAllow: /\n\nUser-agent: Claude-SearchBot\nAllow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\nUser-agent: ChatGPT-User\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n# LLM index: {SITE_URL}/llms.txt\n")
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
