# Spec — Presentations Section (`/presentations` & `/es/presentations`)

| Field | Value |
|---|---|
| **Status** | `IMPLEMENTED 2026-12-06` · Phases 1–3 completed (TDD + Playwright-validated) |
| **Author** | Ernesto Crespo |
| **Date** | 2026-12-05 |
| **Routes** | `/presentations` (EN) · `/es/presentations` (ES) — plus optional deep-link query `?talk=<slug>` |
| **Media Engines** | `reflex-pdfslick==0.1.0` (PDF decks) · `reflex-silverpoint-react>=0.10.0` `sp_deck` (`@silverpoint/marp`) · `reflex-react-player>=0.2.0` (`react-player@3.4.0`, YouTube & local MP4) |
| **Content & Assets** | `content/presentations/*.md` (Marp decks) · `assets/presentations/*.pdf` (PDF slide decks) · `assets/blog/video/*.mp4` & YouTube URLs (video) |

---

## 1. Goal & Feasibility Verdict

Add a dedicated, bilingual **Presentations** (`Presentaciones`) section to `seraph.to` where visitors can browse and interactively view technical talks, product demos, and slide decks across **three native formats**:

1. **PDF slide decks** rendered directly in the browser via `reflex-pdfslick` (already installed and Playwright-validated on `/cv`).
2. **Marp Markdown slide decks** with live interactive Silverpoint charts via `sp_deck` / `SilverpointDeck` (already shipped inside `reflex-silverpoint-react>=0.10.0`).
3. **YouTube and local MP4/WebM videos** via `reflex-react-player` (`0.2.0` on PyPI, wrapping `react-player@3.4.0`).

### Feasibility Summary — **HIGH (Fully Feasible, Low Risk)**

| Dimension | PDF (`reflex-pdfslick`) | Marp (`sp_deck`) | Video (`reflex-react-player`) |
|---|---|---|---|
| **Package status** | Already in `pyproject.toml` (`0.1.0`) | Already in `pyproject.toml` (`reflex-silverpoint-react>=0.10.0`) | Published on PyPI (`0.2.0`, requires `reflex>=0.10.0`, Python `>=3.11`) |
| **Underlying JS runtime** | `@pdfslick/react` + PDF.js | `@silverpoint/marp` (`@marp-team/marpit`) | `react-player@3.4.0` (v3 API) |
| **SSR / Vercel static export** | `NoSSRComponent` — verified working on Vercel | Server-renders slide 1, hydrates client controls/charts — no `NoSSR` needed | `NoSSRComponent` — safe for static export |
| **Static asset hosting** | `assets/presentations/*.pdf` served from Vercel CDN | `content/presentations/*.md` read once at Python import time | YouTube URLs + existing `assets/blog/video/*.mp4` on Vercel CDN |
| **Bundle impact** | Already bundled (shared with `/cv`) | ~856 kB raw / ~272 kB gzipped (`@silverpoint/marp`); isolated to `/presentations` route chunk | Lightweight wrapper; lazy YouTube iframe via `light` facade |
| **Verified technical quirks** | Parent requires `relative` + explicit height; **must pass `key=pdf_url`** to remount when switching PDFs | `palette` only accepts named presets (not custom hex `SITE_PALETTE`); **must pass `key=deck_id`** on deck switch; use `hash=False` in multi-deck catalog | **v3 uses `src=` (not `url=`)**; **must pass `key=video_src`** on source switch; imperative `controls.seek_to(id, s)` enables chapters |

### Key Architectural Takeaways from Feasibility Analysis

- **Zero backend storage required**: PDFs, Marp Markdown decks, and local MP4/VTT assets are served statically via Vercel CDN or bundled at build time; YouTube streams directly from YouTube.
- **Route-level bundle isolation**: Putting `sp_deck` and `react_player` on their own route (`/presentations`) keeps the ~272 kB gzipped Marp engine completely out of `/`, `/resume`, `/portfolio`, `/blog`, and `/dev-dashboard-stats` thanks to React Router v7 code splitting.
- **Multi-asset talks supported cleanly**: A single talk often has *both* slides (PDF or Marp) *and* a recorded video (YouTube or MP4). Supporting multiple media assets per presentation entry lets visitors toggle between **Slides** and **Video** in-place without duplicating catalog cards.
- **Existing real content ready on day 1**: The repository already contains 3 bilingual MP4 demos with posters and `.vtt` subtitles in `assets/blog/video/` (`framedown-tour.en.mp4`, `framedown-tour.es.mp4`, `n8n-nodes-silverpoint-demo.mp4`), 32 blog posts with YouTube videos (e.g., the 5-part Python S.O.L.I.D. series, Streamlit tutorials, Gapminder animation), and a complete Silverpoint Marp deck pattern in `content/posts/20261111-silverpoint-serie-22.md`.

---

## 2. Requirements (EARS Format)

- **R1 — Unified Bilingual Presentation Catalog (`web/presentations_data.py`)**
  - **R1.1**: WHEN the application loads `web/presentations_data.py`, THEN the system SHALL expose a typed, deterministic catalog of presentations supporting media kinds `"pdf"`, `"marp"`, and `"video"`, ordered newest-first.
  - **R1.2**: WHEN a presentation defines both a slide asset (`"pdf"` or `"marp"`) and a `"video"` asset, THEN the catalog schema SHALL associate them under a single presentation entry so visitors can switch media modes without leaving the selected presentation.
  - **R1.3**: WHEN rendering any presentation card or metadata header in English (`"en"`) or Spanish (`"es"`), THEN the system SHALL display localized title, summary, venue/series label, format badge, and optional companion links (blog post, GitHub repo, PDF download).
  - **R1.4**: WHEN a Marp presentation references a `.md` file under `content/presentations/`, THEN the loader SHALL read the Markdown at module import time with explicit UTF-8 encoding and support per-language files (`<slug>.en.md` / `<slug>.es.md`) with automatic fallback to `<slug>.md`.

- **R2 — PDF Slide Deck Viewer (`reflex-pdfslick`)**
  - **R2.1**: WHEN the active media asset has `kind == "pdf"`, THEN the system SHALL render `pdf_slick` inside a `relative` container with explicit responsive height (`h-[70vh] min-h-[480px] max-h-[780px]`) and pass `key=active_media_id` so switching PDFs reliably reloads the document.
  - **R2.2**: WHEN viewing a PDF deck, THEN the toolbar SHALL provide slide navigation (`Prev` / `Next` + `page / total`), zoom (`-`, `Fit slide` (`page-fit`), `Fit width` (`page-width`), `+`), `Thumbnails` toggle, and direct `Download PDF` button.
  - **R2.3**: WHEN a PDF slide deck opens initially, THEN the viewer SHALL default `scale_value` to `"page-fit"` so 16:9 slides fit cleanly in the viewport without horizontal clipping.

- **R3 — Marp Slide Deck Viewer (`sp_deck` / `@silverpoint/marp`)**
  - **R3.1**: WHEN the active media asset has `kind == "marp"`, THEN the system SHALL render `sp_deck` with `markdown`, `key=active_media_id`, `size="16:9"`, `show_controls=True`, `keyboard=True`, `swipe=True`, `interactive=True`, and `hash=False`.
  - **R3.2**: WHEN a Marp deck contains ```` ```silverpoint ```` JSON chart fences, THEN `sp_deck` SHALL hydrate them as live interactive Silverpoint charts inheriting the site's ground/substrate (never passing non-preset custom `Palette` dicts to `sp_deck(palette=...)`).
  - **R3.3**: WHEN a visitor clicks the `Presenter notes` toggle above a Marp deck, THEN the viewer SHALL toggle `show_notes` between `False` and `True`, and display current `Slide X / Y` status driven by `on_ready` and `on_page_change`.

- **R4 — Video Player (`reflex-react-player`)**
  - **R4.1**: WHEN the active media asset has `kind == "video"`, THEN the system SHALL render `react_player` inside a responsive `16:9` (`aspect-video`) frame using the v3 `src=` prop, `controls=True`, `plays_inline=True`, `width="100%"`, `height="100%"`, and `key=active_media_id`.
  - **R4.2**: WHEN a video asset specifies a poster image or YouTube facade (`light`), THEN `react_player` SHALL use `light` mode by default so third-party YouTube iframes and scripts do not load until the visitor clicks play.
  - **R4.3**: WHEN a video asset defines optional chapters (`list[Chapter]` with `seconds` and localized `label`), THEN the UI SHALL render clickable timestamp chips that invoke `controls.seek_to(PLAYER_ID, seconds)` to jump directly to that section.
  - **R4.4**: IF `react_player` emits `on_error`, THEN the stage SHALL display a non-blocking localized error banner with a direct external link (`Watch on YouTube` / `Open video file`) as graceful fallback.

- **R5 — Discovery, Filtering, Bilingual UX & Analytics**
  - **R5.1**: WHEN a visitor navigates to `/presentations` or `/es/presentations`, THEN the page SHALL render inside `page_shell` with a top-level navbar entry (`Presentations` / `Presentaciones`), a featured interactive **Stage** at the top, and a filterable **Catalog Grid** below.
  - **R5.2**: WHEN a visitor filters by format (`All | PDF | Marp | Video`) or topic tag, THEN the catalog grid SHALL filter deterministically in `PresentationsState` and update the visible count badge.
  - **R5.3**: WHEN a visitor selects a presentation card (or switches between `Slides` and `Video` on a multi-asset presentation), THEN the active stage SHALL update immediately, reset viewer page/error state, and emit a GA4 `presentation_view` event carrying `slug`, `kind`, and `lang`.
  - **R5.4**: WHEN a visitor downloads a PDF deck, THEN the system SHALL emit a GA4 `presentation_download` event carrying `slug`, `lang`, and `file_name`.
  - **R5.5**: IF the Railway backend is unreachable on Vercel static hosting, THEN the default featured presentation and direct external/PDF links SHALL still render cleanly from static HTML/CDN.

- **R6 — Quality, Security & Local Playwright Verification**
  - **R6.1**: WHEN `uv run pytest` executes, THEN `tests/test_presentations.py` SHALL verify catalog schema integrity, bilingual field completeness, existence of every referenced local `.pdf`, `.md`, `.mp4`, and poster file, valid YouTube/HTTP URLs, and Marp deck size/slide sanity limits (`<= 512 KB`, `<= 300` slides, `<= 60` chart fences per Silverpoint `SP029`).
  - **R6.2**: WHEN `uv run ruff check .`, `uv run ruff format --check .`, `uv run bandit -c pyproject.toml -r .`, `uv lock --check`, and `uv run reflex compile` run, THEN all checks SHALL pass with zero errors and zero new security findings.
  - **R6.3**: BEFORE any commit implementing UI changes, the developer/agent SHALL verify `/presentations` and `/es/presentations` locally in a real browser with **Playwright**, asserting zero console/page errors and verifying all three viewers (PDF canvas rendered, Marp slide + chart hydrated, Video player mounted and switchable) plus format filters and responsive layout.

---

## 3. Architecture Decision Records (ADRs)

### ADR-1 — Dedicated Route `/presentations` vs. Subsection Inside `/portfolio`
- **Decision**: Create a dedicated top-level route `/presentations` & `/es/presentations` added to `NAV_ITEMS` in `web/components/navbar.py` (between `Portfolio` and `Blog`), plus a lightweight callout link from `/portfolio`.
- **Rationale**:
  1. Slide decks (`16:9` Marp/PDF) and videos need full content-column width (`max-w-5xl` / `max-w-6xl`) and uncluttered vertical rhythm; `/portfolio` already hosts Notebooks, 67 Published Packages, and Repositories.
  2. Isolates the ~272 kB gzipped `@silverpoint/marp` JS chunk to `/presentations`, keeping `/portfolio` fast.
  3. Gives presentations a clean shareable URL (`https://seraph.to/presentations` and `https://seraph.to/es/presentations`).

### ADR-2 — Stage + Catalog Grid Layout (Single Mounted Viewer)
- **Decision**: Render **one active viewer stage** at the top of the page and a lightweight **card catalog grid** below (never mount multiple `pdf_slick`, `sp_deck`, or `react_player` instances simultaneously in the grid).
- **Rationale**: Mounting multiple PDF.js workers, Marpit instances, or YouTube iframes in a card grid causes heavy memory usage, competing keyboard listeners (`sp_deck` arrows/`f`/`o`/`n`), and slow Lighthouse scores. A single active stage guarantees smooth performance and clean keyboard focus.

### ADR-3 — Multi-Asset Presentation Model (`media: tuple[MediaAsset, ...]`)
- **Decision**: Model each `Presentation` with 1..N `MediaAsset` entries (e.g., `pdf` + `video`, or `marp` + `video`, or single `video`/`marp`/`pdf`). When a presentation has >1 asset, render an `sp_segmented` toggle (`Slides | Video`) directly inside the stage header.
- **Rationale**: Real conference talks and technical demos frequently pair slide decks with recordings. Keeping them under one `slug` avoids fragmented duplicate cards and makes the UX feel cohesive.

### ADR-4 — Media Storage & Asset Hygiene Policy
- **Decision**:
  - **Marp decks**: Store Markdown source in `content/presentations/<slug>.md` (optional `<slug>.en.md` / `<slug>.es.md`). Lightweight text in Git, versioned cleanly.
  - **PDF decks**: Store compact PDFs (`<= 5 MB` each) in `assets/presentations/<slug>.pdf`. For very large slide decks (`> 10 MB`), host on GitHub Releases or external CORS-enabled CDN instead of bloating Git history.
  - **Videos**: Prefer **YouTube URLs** for talks and tutorials. Reuse existing local MP4s in `assets/blog/video/` (`framedown-tour.{en,es}.mp4`, `n8n-nodes-silverpoint-demo.mp4`), and avoid committing new multi-megabyte video binaries to Git.
- **Rationale**: Keeps the repository clone fast and within Vercel's static deployment limits while supporting all three formats seamlessly.

### ADR-5 — Mandatory `key=` Remount Strategy Across All 3 Viewers
- **Decision**: Always bind `key=PresentationsState.active_media_id` on `pdf_slick`, `sp_deck`, and `react_player`.
- **Rationale**: Learned directly from `/cv` implementation: `usePDFSlick(url)` caches its initial URL on mount and does not reload when `url` changes on the same React instance. Applying the same deterministic `key=` remount to `sp_deck` and `react_player` guarantees clean page/fragment/playback resets whenever the visitor switches presentations or toggles Slides ↔ Video.

### ADR-6 — Gitleaks & Identifier Naming Hygiene
- **Decision**: Never name dict keys `*_key` when storing opaque identifiers/slugs/URLs (use `slug`, `media_id`, `asset_id`, `repo_id`).
- **Rationale**: Gitleaks `8.30.1` (`generic-api-key` rule) flags JSON/Python dict keys matching `*_key` paired with medium-entropy strings in CI.

---

## 4. Planned Files, Data Models & Component Interfaces

### File Map

| File | Responsibility |
|---|---|
| `pyproject.toml` & `uv.lock` | Add `reflex-react-player>=0.2.0` via `uv add reflex-react-player`. |
| `content/presentations/` | Marp Markdown slide decks (`.md`), e.g. `silverpoint-architecture.md` (with live `silverpoint` chart fences) and bilingual variants. |
| `assets/presentations/` | Static PDF slide decks (`.pdf`) served directly by Vercel CDN. |
| `web/presentations_data.py` | Typed `MediaAsset`, `VideoChapter`, and `Presentation` dataclasses, Marp file loader, catalog list, format/tag helpers, and validation helpers. |
| `web/states/presentations_state.py` | `PresentationsState(rx.State)`: `selected_slug`, `active_media_index`, `format_filter` (`"all" \| "pdf" \| "marp" \| "video"`), `tag_filter`, PDF toolbar state (`pdf_page`, `pdf_num_pages`, `pdf_scale`, `pdf_show_thumbs`), Marp state (`deck_page`, `deck_total`, `deck_show_notes`), and video error state (`video_error`). |
| `web/components/presentations.py` | Unified stage (`_pdf_stage`, `_marp_stage`, `_video_stage`), multi-asset switcher, chapter bar, format/tag filters, catalog card grid, and `presentations_section(lang)`. |
| `web/web.py` | Add `presentations_page(lang)` and register `("/presentations", presentations_page, "Presentations", "Presentaciones")` in `_PAGES`. |
| `web/components/navbar.py` | Add `({"en": "Presentations", "es": "Presentaciones"}, "/presentations")` to `NAV_ITEMS` (and link from `not_found_page()`). |
| `rxconfig.py` | Update `VitePrebundlePlugin.include` **only if** local `reflex run` testing shows Vite mid-session re-optimization on `react-player` or `@silverpoint/marp`. |
| `tests/test_presentations.py` | Unit and data-integrity tests covering schema, EN/ES parity, local asset existence, URL hygiene, and Marp `SP029` bounds. |

### Core Data Schema (`web/presentations_data.py`)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

MediaKind = Literal["pdf", "marp", "video"]
BilingualText = dict[str, str]  # {"en": "...", "es": "..."}


@dataclass(frozen=True)
class VideoChapter:
    seconds: int
    label: BilingualText


@dataclass(frozen=True)
class MediaAsset:
    media_id: str  # Unique stable id used as React `key=`
    kind: MediaKind
    label: BilingualText  # e.g. {"en": "Slides (Marp)", "es": "Diapositivas (Marp)"}
    # Source per kind:
    # - "pdf":   static URL under "/presentations/<file>.pdf" (or per-lang dict)
    # - "marp":  filename under "content/presentations/<file>.md" (loaded at import time)
    # - "video": YouTube URL or local "/blog/video/<file>.mp4" (supports per-lang dict)
    source: str | BilingualText
    poster: str | BilingualText | None = None  # Passed to react_player(light=...)
    chapters: tuple[VideoChapter, ...] = ()
    download_filename: str | None = None  # For PDF download button


@dataclass(frozen=True)
class Presentation:
    slug: str
    title: BilingualText
    summary: BilingualText
    date: str  # YYYY-MM-DD
    venue: BilingualText  # e.g. {"en": "Product Demo", "es": "Demo de producto"}
    language: Literal["en", "es", "bilingual"]
    tags: tuple[str, ...]
    media: tuple[MediaAsset, ...]
    featured: bool = False
    blog_slug: str | None = None  # Optional link to /blog/<slug>
    repo_url: str | None = None  # Optional link to GitHub repo
```

### Verified Viewer Bindings (Exact Prop Contracts)

1. **PDF (`reflex-pdfslick`)**:
   ```python
   pdf_slick(
       id="presentations-pdf-viewer",
       key=S.active_media_id,
       url=active_pdf_url,
       scale_value=S.pdf_scale,  # default "page-fit" for 16:9 decks
       page_number=S.pdf_page,
       show_thumbs=S.pdf_show_thumbs,
       on_load=S.on_pdf_load,
       on_page_change=S.on_pdf_page_change,
       on_scale_change=S.on_pdf_scale_change,
   )
   ```
2. **Marp (`reflex-silverpoint-react`)**:
   ```python
   sp_deck(
       active_marp_markdown,
       key=S.active_media_id,
       default_page=1,
       size="16:9",
       show_controls=True,
       show_notes=S.deck_show_notes,
       keyboard=True,
       swipe=True,
       hash=False,
       interactive=True,
       on_ready=S.on_deck_ready,
       on_page_change=S.on_deck_page_change,
   )
   ```
3. **Video (`reflex-react-player`)**:
   ```python
   react_player(
       id="presentations-video-player",
       key=S.active_media_id,
       src=active_video_src,  # react-player v3 uses `src`, NOT `url`
       controls=True,
       plays_inline=True,
       light=active_video_poster_or_true,
       width="100%",
       height="100%",
       on_error=S.on_video_error,
   )
   ```

---

## 5. Seed Catalog (Grounded in Existing Repo Content)

To validate all three engines with authentic content on day 1 without inventing placeholder filler:

| Slug | Format(s) | Source | Notes |
|---|---|---|---|
| `silverpoint-live-decks` | **Marp** (`sp_deck`) | `content/presentations/silverpoint-live-decks.{en,es}.md` | Interactive bilingual Marp showcase with live `line-chart` & `donut-chart` Silverpoint fences + presenter notes (adapted from Silverpoint article 22). |
| `framedown-tour` | **Video** (Local MP4, bilingual) | `/blog/video/framedown-tour.en.mp4` & `.es.mp4` (+ `.jpg` posters) | Already present in `assets/blog/video/` with posters and `.vtt` transcripts; showcases `reflex-react-player` local MP4 playback + language-aware source switching. |
| `n8n-nodes-silverpoint-demo` | **Video** (Local MP4) | `/blog/video/n8n-nodes-silverpoint-demo.mp4` (+ `.jpg` poster) | Already present in `assets/blog/video/`; links to the Silverpoint n8n node repo. |
| `python-solid-principles` | **Video** (YouTube) | `https://www.youtube.com/watch?v=pTB30aXS77U` + companion blog links | Already embedded in the 5-part `python_solid1..5` blog series; validates YouTube playback + `light=True` facade + chapter timestamps. |
| `streamlit-intro-tutorial` | **Video** (YouTube) | `https://youtu.be/FdbbT8G2UEM` | Already embedded in `python-tutorial-streamlit`; links to blog post. |
| `pdf-deck-sample` *(or real talk PDF supplied by Ernesto)* | **PDF** (`pdf_slick`) | `assets/presentations/<talk>.pdf` | Can be compiled cleanly via Typst (`16:9` slide deck about `seraph.to` / Silverpoint / Engineering Stack) or replaced with Ernesto's existing conference PDF deck(s) (e.g., FUDcon / PyCon / AWS talks). |

---

## 6. Error Handling & Edge Cases

| Scenario | Handling |
|---|---|
| Switching between two PDFs or two videos | `key=S.active_media_id` forces clean React unmount/remount so PDF.js reloads and previous video audio stops immediately. |
| Switching from Video → Marp/PDF while video is playing | Conditional rendering (`rx.match(S.active_media_kind, ...)`) unmounts `react_player`, immediately stopping playback. |
| YouTube blocked by corporate firewall or ad-blocker | `on_error` sets `S.video_error` and displays an inline banner with a direct `Open on YouTube ↗` link. |
| Invalid `silverpoint` JSON fence inside a Marp deck | Silverpoint renders an inline `SP026` diagnostic box on that slide without crashing the page; `tests/test_presentations.py` also validates every JSON block inside `content/presentations/*.md` at test time. |
| Presentation only available in one language | Display a subtle language badge (`EN` / `ES`) on the card while keeping surrounding UI chrome localized to the visitor's active route (`/presentations` vs `/es/presentations`). |
| `sp_segmented` two-line label wrapping | Wrap `sp_segmented` controls in `rx.el.div(..., class_name="[&_*]:whitespace-nowrap")` (same pattern proven on `/cv`). |
| Clicking arrows inside `sp_deck` vs page scrolling | `sp_deck` captures keyboard arrows only when focus is inside the deck container; clicking outside restores normal page scroll. |
| Static build with sleeping Railway backend | Default featured presentation (Marp deck or static PDF/Video) is pre-bound in initial state so first paint is complete from Vercel CDN. |

---

## 7. Phased SDD Implementation Plan (Ready for Execution)

### Phase 1 — Catalog Data Layer, Seed Content & Tests
- [x] Create `content/presentations/` with an authentic bilingual Marp deck (`silverpoint-live-decks.en.md` / `silverpoint-live-decks.es.md`) featuring at least two live ```` ```silverpoint ```` chart fences and presenter notes, plus 12 bilingual Marp decks converted from Ernesto's PPTX/ODP talks (`R1.4`, `R3.2`).
- [x] Add 12 clean URL-safe PDF slide decks under `assets/presentations/` (10 original PDFs + 2 LibreOffice-exported companions for `prisma-notebooks` and `matematicas-aplicadas-python`) (`R2.1`).
- [x] Implement `web/presentations_data.py` with `Presentation`, `MediaAsset`, `VideoChapter`, Marp loader, and 27-entry catalog spanning 2006–2026 across Marp, PDF, local MP4, and YouTube talks (`CE6PUsOilYc`, `FdbbT8G2UEM`, `uRDO3trlSG8`) (`R1.1`–`R1.4`).
- [x] Add `tests/test_presentations.py` and `tests/test_presentations_converter.py` validating schema, bilingual keys, `.en.md`/`.es.md` parity, asset file existence, URL format, Marp `SP029` limits, and valid JSON in all ```` ```silverpoint ```` chart fences (`R6.1`).
- [x] Run `uv run pytest` and `uv run ruff check .`.

### Phase 2 — `reflex-react-player` Integration, Unified Stage UI & Routing
- [x] Install `reflex-react-player` (`0.2.0`) via `uv add reflex-react-player` and verify `uv lock --check`.
- [x] Implement `web/states/presentations_state.py` (`PresentationsState`) managing active presentation, active media asset (Slides ↔ Video), format/tag filters, PDF toolbar state, Marp page/notes state, and video error state (`R2`–`R5`).
- [x] Implement `web/components/presentations.py` with unified stage (`pdf_slick` + `sp_deck` + `react_player`), multi-asset toggle, format/tag filter bar, catalog grid, and GA4 events (`presentation_view`, `presentation_download`) (`R2`–`R5`).
- [x] Register `/presentations` & `/es/presentations` in `web/web.py` (with `?talk=<slug>` `on_load` handler), add `Presentations` / `Presentaciones` to `NAV_ITEMS` in `web/components/navbar.py`, and add links in `not_found_page()` (`R5.1`).
- [x] Run `uv run reflex compile`, `uv run ruff check .`, `uv run ruff format --check .`, and `uv run bandit -c pyproject.toml -r .` (`R6.2`).

### Phase 3 — Local Playwright E2E Validation & Release
- [x] Boot local full-stack Reflex (`API_URL=http://localhost:8000 uv run reflex run`) and verify zero Vite re-optimization issues (`VitePrebundlePlugin` needed no extra entries).
- [x] Execute a **Playwright** validation script (mandatory before commit) verifying on both `/presentations` and `/es/presentations`:
  - Zero console errors and zero uncaught page errors (`R6.3`).
  - **Marp deck**: EN & ES slides render, live Silverpoint SVG chart hydrates (`6` SVGs), next/prev navigation advances slide count, presenter notes toggle works, translated `prisma-notebooks` renders EN on `/presentations` and ES on `/es/presentations`.
  - **PDF deck**: PDF.js canvas renders with non-zero dimensions, `Next` advances (`1 / 11` → `2 / 11`), switching to LangGraph (`1 / 26`) remounts cleanly via `key=active_media_id`.
  - **Video player**: `react-player` mounts in 16:9 container (`1032×581`) for all 3 YouTube talks (`CE6PUsOilYc`, `FdbbT8G2UEM`, `uRDO3trlSG8`) and switches cleanly to bilingual local MP4 (`framedown-tour.{en,es}.mp4`).
  - **Filters & responsive**: `All (27) | Marp (13) | PDF (12) | Video (4)` and `Debian (7)` filters verified; desktop (`1440×900`) and mobile (`390×844`) layouts confirmed at `0px` horizontal overflow.
- [x] Run full CI verification (`uv run pytest`, `ruff`, `bandit`, `uv lock --check`, `uv run reflex compile`), commit on `develop`, tag release `v1.2.0`, and open PR to `main`.
