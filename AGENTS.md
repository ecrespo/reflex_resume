<!-- reflex managed begin (do not edit inside this block; add custom content outside the markers) -->
# Agents

This project uses the **Reflex agent skills** — up-to-date knowledge for building full-stack Python web apps with [Reflex](https://reflex.dev). Install them first, then use them as described below.

## Installing the Skills

Before working on this project, make sure the Reflex skills are available to you.

### Claude Code

If the skills are not already available, install them yourself by running these shell commands:

```bash
claude plugin marketplace add reflex-dev/agent-skills
claude plugin install reflex@reflex-agent-skills
```

Newly installed plugins load on the next session. After installing, tell the user to restart the session so the skills auto-load; until then, read the skill files directly from `~/.claude/plugins/` when you need them.

### Other agents (Cursor, OpenCode, Codex, Pi)

```
npx skills add reflex-dev/agent-skills
```

Or clone https://github.com/reflex-dev/agent-skills and copy the `skills/` folders into your agent's skill directory (see the repo README for paths).

### Verifying

Before writing or editing any Reflex code, confirm these three skills are available: `reflex-docs`, `setup-python-env`, and `reflex-process-management`. If they are not, STOP and run the install step above — do not proceed without them.

## Using the Skills

### Reflex documentation

For anything about Reflex APIs — components, state management, events, styling, database, routing, authentication — use the **reflex-docs** skill rather than relying on memory. It carries current, version-accurate docs.

### Initializing a new Reflex project

When starting a new Reflex project or setting up a development environment, you **must** follow the **setup-python-env** skill before doing anything else.

Do not skip any steps. Do not assume a virtual environment or Reflex is already available — always verify first by following the skill's instructions in order.

After the environment is ready and Reflex is installed, run:

```bash
reflex init
```

Then proceed with the user's request.

### Managing a Reflex process

When you need to compile, run, reload, or debug a Reflex application, follow the **reflex-process-management** skill for the correct sequence and error investigation steps.
<!-- reflex managed end -->

# AGENTS.md — `reflex-resume` (`seraph.to`)

## Project Overview

Personal resume site, technical portfolio, interactive GitHub EDA dashboard, and bilingual blog (English & Spanish) for **seraph.to**, built with **Reflex** (Python 3.13 + React/Vite + FastAPI) and **Silverpoint** (`reflex-silverpoint-react`).

For the full architectural reference, data pipelines, and blog/timeline maintenance details, see `CLAUDE.md`.

## Technology Stack

- **Framework**: Reflex `>=0.10.0` (`app_name="web"` in `rxconfig.py`)
- **UI & Charts**: `reflex-silverpoint-react>=0.10.0` + Tailwind CSS v4 (`TailwindV4Plugin`)
- **Language**: Python 3.13+ (`.python-version`)
- **Package Manager**: `uv` (`uv.lock` is the single lockfile)
- **Analytics**: Google Analytics 4 (`reflex-google-analytics-reactjs`) & Vercel Web Analytics (`reflex-vercel-analytics`)
- **Quality & Testing**: `pytest`, `ruff`, `bandit`, `pip-audit`, `gitleaks`, `hadolint`

## Project Structure

```
reflex_resume/
├── web/                        # Main Reflex application package
│   ├── web.py                  # App entry point, global styles, EN/ES route registration
│   ├── i18n.py                 # Bilingual helpers (English at /, Spanish under /es)
│   ├── blog/                   # Static blog loader, pages, terms, Atom feeds
│   ├── components/             # Layout, navbar, sidebar, footer, resume/portfolio/dashboard UI
│   ├── states/                 # Reflex State classes (resume, certifications, blog, dev_dashboard)
│   ├── data/                   # Pre-aggregated JSON (dev_dashboard.json, packages.json)
│   └── *_data.py               # Structured data modules (home, resume, timeline, packages, repos)
├── content/
│   ├── posts/                  # Spanish blog posts (source)
│   ├── posts_en/               # English translations (same filenames)
│   └── images/                 # Source blog images (mirrored to assets/blog/images/)
├── assets/                     # Static assets (timeline.json, certificates/, blog/images/, feed.xml)
├── utils/                      # Maintenance & EDA scripts (github_eda, fetch_*, validate_links, check_translations)
├── tests/                      # Automated pytest suite
├── public/                     # Auto-generated static export served by Vercel (do not hand-edit)
├── .github/workflows/          # CI (lint, test, security, compile, docker) & Static Build
├── pyproject.toml              # Project metadata, dependencies, ruff/bandit/pytest config
├── uv.lock                     # Locked dependencies
├── rxconfig.py                 # Reflex configuration & VitePrebundlePlugin
└── Dockerfile                  # Multi-stage backend image for Railway (api.seraph.to)
```

## Common Commands

```bash
# Environment
uv sync                                           # install dependencies from uv.lock
uv run reflex init                                # initialize .web/ on first run

# Development
API_URL=http://localhost:8000 uv run reflex run   # local frontend + local backend (recommended for state changes)
uv run reflex run                                 # local frontend wired to production API_URL (https://api.seraph.to)

# Tests & CI checks
uv run pytest                                     # run unit and data-integrity tests
uv run ruff check . && uv run ruff format --check .
uv run bandit -c pyproject.toml -r .
uv run reflex compile

# Static build & data pipelines
bash build_local.sh                               # local static export into public/
uv run python web/blog/rss.py                     # regenerate assets/feed.xml and assets/es/feed.xml
uv run python utils/validate_links.py --check     # validate internal blog links
uv run python utils/check_translations.py         # validate EN/ES blog translations
uv run python utils/fetch_certificates.py         # download missing certificate thumbnails
uv run python utils/fetch_packages.py             # refresh web/data/packages.json
```

## Development Conventions

1. **Always use `uv run`** for Python commands and `uv add` / `uv remove` so `uv.lock` stays in sync (`CI` runs `uv lock --check`).
2. **Work on `develop`**: `main` is the protected deployment branch; merges to `main` trigger the static export (`public/`) for Vercel and the Railway Docker backend build.
3. **Keep bilingual parity**: every page in `_PAGES` (`web/web.py`) is compiled in both English (`/…`) and Spanish (`/es/…`). New blog posts require both `content/posts/` and `content/posts_en/` plus regenerated Atom feeds.
4. **Single sources of truth**:
   - Certifications: `assets/timeline.json` (see `timeline.md`).
   - Site version: `[project] version` in `pyproject.toml` (read at compile time by `web/components/footer.py`).
   - Pre-aggregated datasets: `web/data/dev_dashboard.json` and `web/data/packages.json` (never call external APIs at render time).
5. **Do not edit generated directories**: `.web/`, `.states/`, and `public/`.
