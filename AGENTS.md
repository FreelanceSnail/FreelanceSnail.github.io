# Repository Guidelines

## Project Structure & Module Organization
- Jekyll static site hosted on **GitHub Pages** (Chinese content). The public site root (`index.md`) is the **蜗牛咖啡馆** homepage. The **SolarPunkAI** home is `solarpunk-ai.md` (permalink `/solarpunk-ai/`); its evergreen **方案文档** live in `_solarpunk/` (a Jekyll Collection, no date prefix). Café pages (`index.md`, `snail-cafe/blog.md`, `snail-cafe/about.md`, `_posts/`) never link into SolarPunkAI; SolarPunkAI pages are reachable only by direct URL and may link among themselves. `snail-cafe/index.md`, `/blog/` and `/about/` are thin redirect pages. Dated **咖啡馆日志** live in `_posts/` using Jekyll's `YYYY-MM-DD-title.md` pattern (lowercase, hyphenated slugs) with `permalink: /:year/:month/:day/:title/`.
- Layout templates are in `_layouts/` (`solarpunk.html`, `solarpunk-document.html`, `snail-cafe.html`, `snail-cafe-page.html`, `post.html`, `redirect.html`; the 404 page uses `snail-cafe.html`). SolarPunkAI header anchors live in `_layouts/solarpunk.html`, while café navigation (`snail_cafe_navigation`) and site meta live in `_config.yml`.
- Static assets (images, styles, downloadable files) go in `assets/` (global CSS in `assets/css/site.css` with no build step; images in `assets/images/`). Reuse `favicon.ico` unless replacing intentionally. Custom domain is set via `CNAME`.
- The **量化实验室** pages and their data pipeline were retired in full; do not recreate `dashboard.md`, `lab/*`, or any `/lab/*.json` export path.
- Local/derived artifacts (`_site/`, `vendor/`, `venv/`) should not be committed.

## Build, Test, and Development Commands
- `bundle install` — install Ruby/Jekyll dependencies.
- `bundle exec jekyll serve --livereload --drafts` — run the site locally, watching for changes (drafts included).
- `bundle exec jekyll build` — produce the static site in `_site/`; run this before pushing to ensure the build is clean.
- `bundle exec jekyll doctor` — optional sanity check for config/link issues.
- `python3 scripts/verify_solarpunk_contract.py` — verify the public `_site/` contract (routes, navigation isolation, retired paths, stylesheet integrity) after a build.

## Coding Style & Naming Conventions
- Markdown uses Kramdown with GitHub Flavored Markdown; keep front matter minimal (`layout`, `title`, `date`, `categories`, `tags`, optional `excerpt`).
- Indent HTML/Liquid/YAML with 2 spaces; prefer 80–100 character soft wraps in prose. Keep Liquid logic simple; avoid heavy in-template computation.
- File naming: posts as `_posts/YYYY-MM-DD-slug.md`; pages use short, lowercase names (`about.md`). Asset names should be descriptive and hyphenated.
- Prefer concise headings and short paragraphs; bilingual content is fine—keep tone consistent across the page.

## Testing Guidelines
- The site has no unit-test framework; `bundle exec jekyll build` catches template/config errors and `python3 scripts/verify_solarpunk_contract.py` asserts the generated `_site/` contract.
- Before opening a PR, verify local serve output briefly (especially nav links and recent posts) and ensure no console/build warnings.

## Commit & Pull Request Guidelines
- Commit messages: short, present-tense summaries; bilingual is acceptable. Examples: `fix blog pagination`, `调整导航文案`.
- PRs should include: what changed and why, screenshots for visible UI/content changes, and which commands were run (`jekyll build` or `serve`). Link related issues if they exist and note any follow-up tasks.

## Content & Assets Tips
- Place images under `assets/`, prefer compressed formats (e.g., `jpg`/`webp`), and add alt text in Markdown (`![alt](../assets/example.jpg)`).
- Keep café navigation labels synchronized with `snail_cafe_navigation` in `_config.yml` and SolarPunkAI anchors synchronized with `_layouts/solarpunk.html`; update both the menu and target page when renaming sections. Café pages do not expose links to SolarPunkAI pages; SolarPunkAI pages keep their internal nav and a footer exit to the café at `/`.
- New blog posts can start from `_templates/post-template.md`: copy it to `_posts/YYYY-MM-DD-slug.md`, update front matter and body, then remove the top comment block. Alternatively, use the `create-post` skill (`python3 .agents/skills/create-post/create-post.py "文章主题"`) to generate the file with the current date and a proper slug automatically.
- Avoid committing generated `_site/` output; only source files belong in the repo.

## Agent skills

### Issue tracker

Issues are tracked as local Markdown files under `.scratch/`. See `docs/agents/issue-tracker.md`. Triage labels describe review state; implementation issues additionally follow that document's ready → in-progress → closed lifecycle and dependency gate.

### Triage labels

Triage uses the five canonical default labels. See `docs/agents/triage-labels.md`.

### Domain docs

Domain documentation uses a single-context layout. See `docs/agents/domain.md`.
