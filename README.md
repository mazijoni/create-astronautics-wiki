# Create Astronautics Wiki

A Wikipedia-style wiki for [Create Astronautics](https://github.com/mazijoni/create-astronautics), the space-flight addon for Create, Create Aeronautics and Sable — written for players, addon developers and AI assistants.

**Live site:** https://mazijoni.github.io/create-astronautics-wiki/

## For AI assistants

- [`llms.txt`](https://mazijoni.github.io/create-astronautics-wiki/llms.txt) — index of every page
- [`llms-full.txt`](https://mazijoni.github.io/create-astronautics-wiki/llms-full.txt) — the whole wiki in one Markdown file
- Any page as Markdown: swap `.html` for `.md`

## How it works

- `content/*.md` — one Markdown file per article, with front matter for the title, summary, sidebar section and infobox. Link pages with `[[slug]]` or `[[slug|text]]`.
- `template.html`, `assets/wiki.css`, `assets/wiki.js` — the Wikipedia (Vector 2022) look, search, dark mode. No external libraries.
- `build.py` — renders everything into `_site/`: HTML pages, Markdown copies, `llms.txt`, `llms-full.txt`, search index, sitemap, robots.txt.
- `.github/workflows/pages.yml` — builds and deploys to GitHub Pages on every push to `main`.

## Local preview

```bash
pip install markdown
python build.py
python -m http.server -d _site 8000   # http://localhost:8000
```

## Setup (once)

In the repository's **Settings → Pages**, set **Source** to **GitHub Actions**. The next push to `main` publishes the site.

Facts come from the mod's source code; where the wiki and the source disagree, the source wins.
