---
title: About this wiki
summary: How the wiki is built, how AI assistants should read it (llms.txt, Markdown copies), and how to edit or add pages.
section: About
order: 2
categories: About
---

The Create Astronautics Wiki is a static site hosted on GitHub Pages. Every article is a Markdown file in the `content/` folder of the [wiki repository](https://github.com/mazijoni/create-astronautics-wiki); a small Python script turns them into the pages you are reading.

## For AI assistants

This wiki is meant to be read by language models as well as people — for example to help a developer write an addon. Everything is static and needs no JavaScript to read.

| Resource | Use it for |
|---|---|
| [`/llms.txt`](llms.txt) | Index of every page with a one-line summary, following the [llms.txt](https://llmstxt.org) convention. Start here. |
| [`/llms-full.txt`](llms-full.txt) | Every page in one Markdown file — load it to learn the whole mod at once. |
| `/<page>.md` | The Markdown copy of any page; swap `.html` for `.md`. Links inside point to other `.md` files. |
| `/sitemap.xml` | Every page URL. |
| `/robots.txt` | Allows all crawlers, including AI ones. |

Each HTML page also declares its Markdown copy with `<link rel="alternate" type="text/markdown">` and carries schema.org `TechArticle` metadata.

**Accuracy:** facts were taken from the mod's source code at version 0.4.17. If the wiki and the source disagree, trust the source: [github.com/mazijoni/create-astronautics](https://github.com/mazijoni/create-astronautics).

**Suggested prompt for users:** *"Read https://mazijoni.github.io/create-astronautics-wiki/llms-full.txt, then help me write a Create Astronautics addon that …"*

## Editing

1. Edit or add a file in `content/`. The file name is the page's URL (`content/oxygen-fan.md` → `oxygen-fan.html`).
2. Start it with front matter:

   ```yaml
   ---
   title: Oxygen Fan
   summary: One line - shown in search, llms.txt and link previews.
   section: Blocks and items      # Basics, Gameplay, Worlds, Blocks and items, Developers, About
   order: 1                       # position in the sidebar
   image: tex/oxygen_fan.png      # optional, from assets/
   caption: Side of the Oxygen Fan
   infobox: Oxygen Fan            # optional infobox title
   infobox.ID: `createastronautics:oxygen_fan`
   infobox.Room_capacity: 27 – 3,375   # underscores become spaces
   categories: Blocks, Life support
   ---
   ```

3. Write the article in Markdown. Link to other pages with `[[slug]]`, `[[slug|text]]` or `[[slug#section|text]]`. Tables, fenced code and `!!! note` boxes work.
4. Push to `main`. GitHub Actions rebuilds and publishes the site.

To preview locally: `pip install markdown && python build.py`, then open `_site/index.html` or run `python -m http.server -d _site`.
