# Repository Guidelines

## Project Structure & Module Organization
- Jekyll static site hosted on **GitHub Pages** (Chinese content). Pages live at the root (`index.md`, `about.md`, `blog.md`, `dashboard.md`, `404.html`); blog posts live in `_posts/` using Jekyll’s `YYYY-MM-DD-title.md` pattern (lowercase, hyphenated slugs) with `permalink: /:year/:month/:day/:title/`. Lab pages live under `lab/` (e.g., `lab/momentum-rotation.md`, `lab/nav-chart.md`).
- Layout templates are in `_layouts/` (`default.html`, `page.html`, `post.html`). Navigation (including dropdown menus via `item.children`) and site meta live in `_config.yml`.
- **Quant Lab (Client-Side Rendering)**: Unlike blog posts, lab pages do **not** rely on Jekyll `site.data`. They embed HTML/JS to fetch static JSON at runtime (`lab/momentum-rotation.md` → `/lab/momentum-data.json`, `lab/nav-chart.md` → `/lab/nav-data.json` with ECharts). `lab/tools/momentum_rotation.py` uses `akshare` (Sina API first, Eastmoney fallback) to generate JSON committed to the repo so GitHub Pages can serve it statically.
- Static assets (images, styles, downloadable files) go in `assets/` (global CSS in `assets/css/style.css` with no build step; images in `assets/images/`); lab-specific styles live in `lab/*.css`. Reuse `favicon.ico` unless replacing intentionally. Custom domain is set via `CNAME`.
- Local/derived artifacts (`_site/`, `vendor/`, `venv/`) should not be committed.

## Build, Test, and Development Commands
- `bundle install` — install Ruby/Jekyll dependencies.
- `bundle exec jekyll serve --livereload --drafts` — run the site locally, watching for changes (drafts included).
- `bundle exec jekyll build` — produce the static site in `_site/`; run this before pushing to ensure the build is clean.
- `bundle exec jekyll doctor` — optional sanity check for config/link issues.
- `python lab/tools/momentum_rotation.py` — refresh quant lab data in `lab/momentum-data.json` (requires `pip install -U akshare pandas`).

## Coding Style & Naming Conventions
- Markdown uses Kramdown with GitHub Flavored Markdown; keep front matter minimal (`layout`, `title`, `date`, `categories`, `tags`, optional `excerpt`).
- Indent HTML/Liquid/YAML with 2 spaces; prefer 80–100 character soft wraps in prose. Keep Liquid logic simple; avoid heavy in-template computation.
- File naming: posts as `_posts/YYYY-MM-DD-slug.md`; pages use short, lowercase names (`about.md`). Asset names should be descriptive and hyphenated.
- Prefer concise headings and short paragraphs; bilingual content is fine—keep tone consistent across the page.

## Testing Guidelines
- No automated tests are present; rely on `bundle exec jekyll build` to catch syntax/config errors.
- Before opening a PR, verify local serve output briefly (especially nav links and recent posts) and ensure no console/build warnings.

## Commit & Pull Request Guidelines
- Commit messages: short, present-tense summaries; bilingual is acceptable. Examples: `fix blog pagination`, `调整导航文案`.
- PRs should include: what changed and why, screenshots for visible UI/content changes, and which commands were run (`jekyll build` or `serve`). Link related issues if they exist and note any follow-up tasks.

## Content & Assets Tips
- Place images under `assets/`, prefer compressed formats (e.g., `jpg`/`webp`), and add alt text in Markdown (`![alt](../assets/example.jpg)`).
- Keep navigation labels synchronized with `_config.yml`; update both the menu and target page when renaming sections.
- When adding a new lab metric page: create the `.md` under `lab/` (extracting styles to `lab/*.css` and data to `lab/*.json` rather than inlining everything), add it to `_config.yml` navigation, and wire up its data source in `lab/tools/` if it needs live data.
- New blog posts can start from `_templates/post-template.md`: copy it to `_posts/YYYY-MM-DD-slug.md`, update front matter and body, then remove the top comment block. Alternatively, use the `create-post` skill (`python3 .agents/skills/create-post/create-post.py "文章主题"`) to generate the file with the current date and a proper slug automatically.
- Avoid committing generated `_site/` output; only source files belong in the repo.

## Agent skills

### Issue tracker

Issues are tracked as local Markdown files under `.scratch/`. See `docs/agents/issue-tracker.md`. Triage labels describe review state; implementation issues additionally follow that document's ready → in-progress → closed lifecycle and dependency gate.

### Triage labels

Triage uses the five canonical default labels. See `docs/agents/triage-labels.md`.

### Domain docs

Domain documentation uses a single-context layout. See `docs/agents/domain.md`.
