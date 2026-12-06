# Spec — Dynamic Role-Tailored CV Generator

| Field | Value |
|---|---|
| **Status** | `IMPLEMENTED 2026-12-05` · Phases 1–3 completed and Playwright-validated |
| **Author** | Ernesto Crespo |
| **Date** | 2026-12-05 |
| **Routes** | `/resume` (role selector & download bar) · `/cv` & `/es/cv` (interactive bilingual preview & `@media print`) |
| **Static outputs** | `assets/cv/Ernesto_Crespo_<role>_<lang>.pdf` + `assets/Resume_Ernesto_Crespo_software.pdf` (General EN alias) |

---

## 1. Goal

Replace the manually maintained static PDF (`assets/Resume_Ernesto_Crespo_software.pdf`, frozen since December 2025) with a deterministic, bilingual (English / Spanish) CV generator assembled directly from the repository's existing data sources and tailored to the primary engineering profiles evidenced in `/dev-dashboard-stats`.

### Design Principles

1. **Single source of truth**: every fact, metric, project, package, skill and certification comes from existing data modules (`resume_data.py`, `home_data.py`, `repositories_data.py`, `packages_data.py`, `dev_dashboard.json`, `timeline.json`, `web/blog/paths.py`). No manual copy-pasting into Word/Docs.
2. **Deterministic & reproducible**: pure Python assembly (`web/cv_builder.py`) with zero LLM calls and zero live external API calls at render time.
3. **Static-first for Vercel**: PDFs for every `(role × lang)` pair are generated at build time (`utils/build_cvs.py`), served directly from Vercel CDN with shareable URLs, and work even if the Railway backend is sleeping.
4. **ATS-friendly & concise**: strict 1–2 page single-column layout, selectable text, clickable links, clean section headings, and automatic compression of early career history (`1998–2014`).
5. **Bilingual parity**: every role generates both English and Spanish variants using the repository's existing translation tables (`web/i18n.py`, `resume_data.ES`, `packages_data.SUMMARIES_ES`, `repositories_data.DESCRIPTIONS_ES`, `dev_dashboard_data.ES_TERMS`).

### Requirements (EARS Format)

- **R1 — Role-Tailored Assembly (`web/cv_builder.py`)**
  - **R1.1**: WHEN `build_cv(role_slug, lang)` is called with a valid role slug and language (`"en"` or `"es"`), THEN the system SHALL return a deterministic `CVDocument` populated exclusively from repository data modules.
  - **R1.2**: WHEN an unknown `role_slug` or `lang` is requested, THEN the system SHALL raise `ValueError` (in library calls) or return HTTP `400` (in the API endpoint).
  - **R1.3**: WHEN `sections` filtering is specified, THEN the system SHALL include only the requested optional sections while always retaining header and contact metadata.
- **R2 — ATS-Friendly PDF Generation (`utils/build_cvs.py`)**
  - **R2.1**: WHEN `utils/build_cvs.py` executes, THEN the system SHALL compile all 12 static PDFs (`6 roles × 2 languages`) into `assets/cv/` and refresh `assets/Resume_Ernesto_Crespo_software.pdf` from `general` (`en`).
  - **R2.2**: WHEN any PDF is generated, THEN the system SHALL produce valid PDF bytes (`%PDF-`) with selectable text, clickable hyperlinks, single-column ATS structure, and at most 2 pages.
  - **R2.3**: IF `CV_PHONE` environment variable is unset, THEN the system SHALL omit any phone number from the rendered PDF.
- **R3 — Bilingual Web UI & Analytics (`/cv`, `/resume`, `sidebar.py`)**
  - **R3.1**: WHEN a visitor opens `/cv` or `/es/cv`, THEN the system SHALL render a live bilingual CV preview with a role selector, direct PDF download button, and print-ready (`@media print`) layout.
  - **R3.2**: WHEN a visitor clicks a role CV download button on `/resume`, `/cv`, or the sidebar, THEN the system SHALL trigger `rx.download` for the matching static PDF and emit a GA4 `resume_download` event carrying `role`, `lang`, and `file_name`.
  - **R3.3**: IF the Railway backend is unreachable, THEN all static PDF downloads and default prerendered previews SHALL continue to function from Vercel CDN.
- **R4 — Dynamic On-Demand PDF Customizer API (`GET /api/cv.pdf`)**
  - **R4.1**: WHEN `GET /api/cv.pdf?role=<slug>&lang=<en|es>&sections=<csv>` receives valid parameters, THEN the backend SHALL return HTTP `200` with `Content-Type: application/pdf`, `Content-Disposition: attachment`, and cached PDF bytes.
  - **R4.2**: WHEN `GET /api/cv.pdf` receives an invalid role, language, or unknown section name, THEN the backend SHALL return HTTP `400` with a JSON error payload without executing the PDF compiler.
- **R5 — Quality, Security & CI Parity**
  - **R5.1**: WHEN `uv run pytest`, `uv run ruff check .`, `uv run bandit`, `uv lock --check`, and `uv run reflex compile` run, THEN all checks SHALL pass with zero errors and zero new security findings.

---

## 2. Target Roles

Derived from `web/data/dev_dashboard.json` (as of `2026-12-05`, 4,365 hand-written commits across 163 repositories):

| Slug | Canonical Dashboard Profile | Priority | Depth / Momentum | Target Positioning |
|---|---|---|---|---|
| `forward-deployed-engineer` | `Forward Deployed Engineer` | P1 (Core) | 54.7% · 91.5% | End-to-end delivery: UI + API/MCP + LLM/data + production deployment (Prismal, Umbral, Framedown, Reflex Agent Stack, Asistensi, Escala24x7). |
| `ai-engineer` | `AI Engineer` | P1 (Core) | 50.8% · 94.4% | Multi-agent orchestration (LangGraph), MCP servers, GenAI observability, Markdown-to-video + TTS pipelines (Prismal AI, Umbral, Framedown, AgentKit/AgentLens/MCPHost). |
| `backend-engineer` | `Backend Engineer` | P1 (Core) | 44.1% · 79.4% | Python & Go backend systems, FastAPI/Django REST/WS/SSE, AWS Serverless, PostgreSQL/MongoDB/SQLite/DuckDB, testing & clean code (Asistensi, Escala24x7, Prismal Server/SDK, Vigia EEW). |
| `full-stack-engineer` | `Full-stack Engineer` | P1 (Core) | 42.2% · 69.4% | Reflex, React/TypeScript/Vue/Angular, data visualization systems, 50 PyPI + 13 npm packages (Silverpoint, Reflex component suite, `seraph.to`). |
| `data-engineer-scientist` | `Data Engineer / Scientist` | P2 (Emerging) | 22.7% · 87.6% | AWS data lakes (Athena/Glue/Redshift), Polars/DuckDB/PySpark, BI/EDA, Silverpoint BI hosts (Power BI, Tableau, KNIME, Superset, Databricks) and 104 notebooks. |
| `general` | `All profiles` | Default | 100% · 65.1% | Broad senior software engineer profile replacing `Resume_Ernesto_Crespo_software.pdf`. |

Total static matrix: **6 roles × 2 languages = 12 PDFs** (~40–60 KB each, ~600 KB total).

---

## 3. Prerequisites Already Completed

Before writing generator code, the four data gaps identified during feasibility analysis were resolved and covered by automated tests in `tests/test_data_integrity.py`:

1. **Centralized contact metadata** (`web/resume_data.CONTACT_DATA`): name, handle, email, location (`Guacara, Venezuela (UTC-4)`), work mode (`Remote` / `Remoto`), URLs (`seraph.to`, GitHub, GitLab, LinkedIn), languages, and methodologies. `web/components/footer.py` now reads `OWNER` and `EMAIL` from `CONTACT_DATA`.
2. **Skills cleanup & 2026 enrichment** (`web/resume_data.skills_data` + `web/states/resume_state.SKILL_LEVELS`): fixed the 3-element `"Database Engine"` row bug (where `"DuckDB"` was silently dropped), corrected typos (`Tableau`, `Windows`, `macOS`, `JavaScript`, `KNIME`, `n8n`), added verified 2026 technologies (`TypeScript`, `React`, `Vite`, `Tailwind CSS`, `Silverpoint`, `MCP`, `OpenAI SDK`, `Anthropic SDK`, `Ollama`, `SQLite`, `Redis`, `Vercel`, `Railway`) and the `"Developer tooling & QA"` category (`uv`, `pytest`, `Ruff`, `GitHub Actions`, `OpenTelemetry`, `Pydantic`).
3. **Role-affinity metadata for experience** (`web/resume_data.WORK_EXPERIENCE_META` + `experience_for_profile()`): 1:1 alignment with all 21 positions in `work_experience_data`, tagging canonical dashboard profiles and `tier` (`"core"` for 2014–present, `"early"` for 1998–2014).
4. **Deterministic certification classifier** (`web/timeline_data.CERTIFICATION_PROFILE_RULES`, `classify_certification()`, `certifications_for_profile()`): achieves **178 / 178 (100%)** classification coverage across `assets/timeline.json` and ranks flagship credentials ahead of introductory courses by recency.

---

## 4. Architecture & Planned Files

| File | Responsibility |
|---|---|
| `web/cv_profiles.py` | Declarative definitions for the 6 roles: slug, canonical profile key, bilingual headline, executive summary copy, prioritized skill categories, curated project/package boost rules, and page budget. |
| `web/cv_builder.py` | Pure Python assembler (`build_cv(role_slug: str, lang: str = "en") -> CVDocument`) combining all repository data sources into one serializable, typed document model. |
| `utils/cv_templates/ats_editorial.typ` | Typst template: clean single-column ATS layout with subtle *verdigris* accents (`#1F3D36` / `#2F6F86`), clickable links, compact typography, and 2-page budget. |
| `utils/build_cvs.py` | CLI script (`uv run python utils/build_cvs.py`) compiling all 12 `(role × lang)` PDFs into `assets/cv/` plus refreshing `assets/Resume_Ernesto_Crespo_software.pdf` from `general` + `en`. |
| `web/components/cv_preview.py` | Interactive bilingual web preview of `CVDocument` with `@media print` CSS and role/language switcher, mounted on `/cv` (`/es/cv`) and linked from `/resume` and `sidebar.py`. |
| `web/states/cv_state.py` | Minimal Reflex `State` holding the selected `role` slug for the `/cv` preview and `/resume` download bar (with static default `"general"` so prerendered pages work without the backend). |
| `tests/test_cv_builder.py` | Automated tests verifying all 12 `CVDocument` builds, EN/ES translation completeness, section bounds, and valid PDF generation (`%PDF-` header, page count `<= 2`). |

---

## 5. `CVDocument` Schema & Assembly Rules (`web/cv_builder.py`)

```python
@dataclass(frozen=True)
class CVDocument:
    role_slug: str
    role_label: str  # Localized role title shown under the name
    lang: str  # "en" | "es"
    as_of: str  # dev_dashboard_data.DATA_AS_OF
    contact: dict  # From resume_data.CONTACT_DATA (+ optional env CV_PHONE)
    summary: str  # Role-tailored 2–3 sentence executive summary
    evidence_strip: list[
        dict
    ]  # 3–4 KPIs from dev_dashboard slice (commits, repos, packages, years)
    skills: list[dict]  # Top 5–6 skill groups reordered for the role + recent 12m stack badges
    experience: list[dict]  # Filtered core positions (max 5–6) with localized bullets & stack
    early_experience_note: (
        str | None
    )  # 1-line summary of 1998–2014 career (PDVSA, Cenditel, UJAP, UC)
    projects: list[dict]  # Top 4–5 role-relevant projects with commit/test/release metrics & links
    packages_summary: dict  # Registry counts + top 4–6 published packages for the role
    certifications: list[dict]  # Top 6–8 from timeline_data.certifications_for_profile()
    education: dict  # Degree, university, year (localized)
    publications: list[dict]  # Optional 2–3 selected blog posts/series matching the role
```

### Deterministic Selection Rules

1. **Evidence Strip**: reads `dev_dashboard_data.get_slice("all", canonical_profile)["kpis"]` plus `packages_data.count("pypi")` / `count("npm")` and career span (`20+ years`).
2. **Experience**: calls `resume_data.experience_for_profile(canonical_profile, include_early=False)`. Always keeps the current role (`asistensi-se3`) first, followed by matching core positions (up to 5–6 entries). Remaining `tier="early"` positions are collapsed into a concise single-line summary (`"Earlier experience (1998–2014): Linux Systems Administration, SCADA Architecture & University Teaching at PDVSA, Cenditel, Fundabit, UJAP and Carabobo University"`).
3. **Projects**: joins `dev_dashboard_data._DATA["impact"]` (filtered to projects whose `profiles` include `canonical_profile`, or top 5 for `general`) with descriptions and URLs from `home_data.PROJECTS` and `repositories_data.REPOSITORIES`. Ordered by `impact` score descending; capped at **4–5 projects**.
4. **Published Packages**: filters `packages_data.PACKAGES` by role-relevant families (`silverpoint` / `reflex` for Full-stack, `prismal` / `apps` for AI & FDE, `prismal` / `apps` for Backend, `silverpoint` BI hosts + `prismal` for Data), capped at **4–6 highlighted packages** alongside total registry counts (`50 PyPI · 13 npm · 4 GitHub`).
5. **Skills**: reorders `resume_data.skills_data` according to each role's `skill_priority` list, keeps the top **5–6 categories**, and cross-checks against `dev_dashboard_data.get_slice("last12", canonical_profile)["stack"]` so active stack items appear first.
6. **Certifications**: calls `timeline_data.certifications_for_profile(canonical_profile, limit=6)` (limit 8 for `Data Engineer / Scientist` and `general`).
7. **Privacy**: `CONTACT_DATA` intentionally omits a phone number in git. `utils/build_cvs.py` accepts an optional `--phone` flag or `CV_PHONE` environment variable for private local exports when applying directly to recruiters.

---

## 6. PDF Rendering Engine & Template Selection (`RenderCV` / `typst`)

### Template Benchmark (Data Science · AI Engineer · Forward Deployed Engineer)

Industry best practice for AI Engineer, Data Science and FDE hiring pipelines (Greenhouse, Lever, Workday) strongly favors **single-column, high-signal, ATS-linear** layouts over multi-column/sidebar designs:

| Option | Engine | Strengths for DS / AI / FDE | Trade-off |
|---|---|---|---|
| **`RenderCV` — `engineeringresumes` theme** *(Recommended)* | Python + Pydantic + Typst | Modeled on `r/engineeringresumes` (gold standard for SWE/DS/AI/FDE): dense single-column, inline tech stacks, quantified metrics, near-100% ATS parse rate, native YAML/dict input, customizable colors (`#1F3D36` / `#2F6F86`), outputs PDF + PNG + Markdown + HTML automatically. | Adds `rendercv[full]` to `dev`/build deps (still zero `apt`/Chromium/LaTeX deps). |
| **`RenderCV` — `sb2nov` / `engineeringclassic`** | Python + Pydantic + Typst | `sb2nov`: crisp full-width section dividers recognized across tech. `engineeringclassic`: slightly more formal/editorial hierarchy for Lead/Principal/Research roles. Switchable with one config field. | Slightly less dense than `engineeringresumes`. |
| **Custom Typst template** (inspired by `basic-resume` / `tech-focused-resume`) | `typst` wheel (~30 MB) | Total pixel-level control over EB Garamond + *verdigris* palette, smallest dependency footprint (`typst` only), <80 ms/PDF. | Requires maintaining `.typ` layout rules manually. |

### Recommended Configuration

- **Primary engine**: `rendercv[full]` (using Typst underneath — zero LaTeX, Chromium, or Pango/Cairo system libraries) with the **`engineeringresumes`** theme (or `sb2nov` as an alternate preset) customized with subtle *verdigris* accents (`#1F3D36` headings, `#2F6F86` clickable links).
- **Fallback / ultra-lightweight option**: raw `typst` Python wheel with `utils/cv_templates/ats_editorial.typ` implementing the exact `engineeringresumes` single-column grammar.
- **Section order & bullet discipline (ATS + Google X-Y-Z)**:
  1. **Header**: Name, Role Title, Location/UTC-4/Remote, Email, `seraph.to`, GitHub, LinkedIn.
  2. **Professional Summary**: 2–3 sentences with years of experience, core domain (Agentic AI / End-to-end delivery / Data & Cloud), and flagship proof points.
  3. **Technical Skills**: grouped inline by domain (`Languages`, `AI / LLM & Agents`, `Data & ML`, `Backend & Cloud`, `Frontend / Viz`, `Tooling & QA`) using exact ATS spellings (e.g. `Retrieval-Augmented Generation (RAG)`, `Model Context Protocol (MCP)`).
  4. **Professional Experience**: reverse-chronological core roles with quantified X-Y-Z impact bullets (`Accomplished X as measured by Y by doing Z`) + 1-line summary of earlier roles (`1998–2014`).
  5. **Selected Projects & Published Packages**: top 4–5 role-aligned projects (`Prismal AI`, `Umbral`, `Silverpoint`, `Framedown`, `Reflex Agent Stack`, `Vigia EEW`) with verified commit/test/release counts and direct GitHub/PyPI/npm links.
  6. **Certifications & Education**: top 6–8 role-matched certifications from `timeline_data.certifications_for_profile()` + Electrical Engineer degree (Carabobo University, 2001).
- **Dependency placement**:
  - In **Phase 1–2 (static generation)**, `rendercv` / `typst` belongs in `[dependency-groups] dev` so the Railway runtime Docker image (`UV_NO_DEV=1`) stays minimal and unchanged.
  - In **Phase 3 (optional dynamic FastAPI endpoint)**, the chosen engine moves to `[project] dependencies` with zero `Dockerfile` `apt-get` additions required.

---

## 7. UI & UX Integration

1. **Sidebar ([sidebar.py](file:///home/ernesto/PycharmProjects/reflex_resume/web/components/sidebar.py))**:
   - The existing *"Download Resume"* button continues to download the General CV in the page's current language (`/cv/Ernesto_Crespo_general_en.pdf` or `_es.pdf`), keeping 1-click simplicity.
   - Directly below it, a compact secondary link (*"Tailor by role →"* / *"Elegir por rol →"*) navigates to `localize("/cv", lang)`.
2. **Resume Page ([web.py](file:///home/ernesto/PycharmProjects/reflex_resume/web/web.py))**:
   - Adds a compact *"Download CV by role"* strip below the page header with quick buttons/select for the 5 dashboard roles + General, each triggering `rga.event("resume_download", {"role": role, "lang": lang, "file_name": filename})` and `rx.download(...)`.
3. **Interactive CV Page (`/cv` & `/es/cv`)**:
   - Role selector (`sp_select` / `sp_segmented`) + language switcher (via sidebar) + *"Download PDF"* button + *"Print"* button (`window.print()` with `@media print` CSS hiding sidebar/navbar/footer).
   - Renders the exact `CVDocument` sections on screen so visitors and recruiters can inspect the tailored profile before downloading.
   - Because all 6 roles × 2 languages are small precomputed dicts, the page works statically on Vercel even without backend round-trips if rendered as tabs or static routes (e.g. `/cv` with `DevDashboardState`-style static defaults, or `/cv/<role>` static routes).

---

## 8. Build, CI & Validation

1. **Local & CI generation**:
   ```bash
   uv run python utils/build_cvs.py
   ```
   Optionally wired into `remote_build.sh` (if `typst` is installed in the static build environment) or run whenever EDA/resume data changes (matching the existing `web/blog/rss.py` workflow).
2. **Automated tests (`tests/test_cv_builder.py`)**:
   - All 6 roles × 2 languages build cleanly without raising exceptions.
   - No untranslated English strings leak into Spanish CVs (for headings, summary, location, education, early-career note).
   - Every generated PDF starts with `%PDF-`, is non-empty (`> 5 KB`), and fits within `<= 2` pages.
   - All URLs embedded in `CVDocument` start with `https://`.

---

## 9. LinkedIn Cross-Check Notes

Automated inspection of `https://www.linkedin.com/in/ernestocrespo/` confirmed that LinkedIn's public profile page is not indexed by search engines and requires authentication (anti-bot/authwall). Because the repository's existing PDF (`assets/Resume_Ernesto_Crespo_software.pdf`) predates 2026, verify the following items manually against LinkedIn (or export LinkedIn via *More → Save to PDF* and share it) before finalizing Phase 1 copy:

- [ ] **Current role dates & title at Asistensi**: verify if title or responsibilities changed since `Jul 2022 – present`, and whether any 2024–2026 AI/LLM/automation initiatives at Asistensi should be added to `work_experience_data`.
- [ ] **Location & work preferences**: confirm `Guacara, Venezuela (UTC-4)` and `Remote` (from the Dec 2025 PDF) are still accurate.
- [ ] **English proficiency label**: confirm whether to list `"Professional working"` / `"Profesional / Intermedio"` or a CEFR level (e.g. `B2` / `C1`).
- [ ] **LinkedIn-only certifications or awards**: verify if any cloud vendor certifications (e.g. AWS Certified, Coursera/DeepLearning.AI/Anthropic credentials from 2026) exist on LinkedIn that are not yet in `assets/timeline.json`.
- [ ] **Recommendations / headline keywords**: check if specific domain keywords on LinkedIn (e.g. *InsurTech*, *HealthTech*, *Agentic AI*, *MCP*) should be echoed in `web/cv_profiles.py`.

---

### Architecture Decision Record: PDF Compiler Engine

- **Context**: The generator must run in local dev, CI (`pip-audit --strict`), static builds (`remote_build.sh`), and the minimal Railway Docker image (Phase 3 on-demand endpoint) without `apt` dependencies (Chromium/Pango/LaTeX).
- **Options Considered**:
  1. `rendercv[full]` — ready-made `engineeringresumes` theme, but pulls many transitive Python packages (higher `pip-audit` surface and larger runtime image in Phase 3).
  2. `typst` Python wheel + custom `engineeringresumes`-style template (`web/cv_templates/engineering_ats.typ`) — single self-contained Rust wheel with zero Python transitive dependencies, ~30 ms compile time, identical `engineeringresumes` single-column ATS visual grammar, exact *verdigris* palette control, and minimal Docker footprint for Phase 3.
- **Decision**: Use the **`typst` Python wheel** with a clean `engineeringresumes`-modeled single-column ATS Typst template (`web/cv_templates/engineering_ats.typ`).
- **Rationale**: Delivers the exact `engineeringresumes` / `sb2nov` visual density and ATS compliance while keeping zero transitive Python deps for `pip-audit --strict` and Phase 3 Railway runtime compatibility.

---

## 10. SDD Task Checklist

### Phase 1 — Core Builder, Typst Engine & Static PDFs
- [x] `1.1` Add `typst` dependency (`uv add typst`) and verify `uv lock --check` & `pip-audit`. _Requirements: R2.2, R5.1_
- [x] `1.2` Create `web/cv_profiles.py` with the 6 role configurations (EN/ES labels, summaries, skill priorities, project/package filters). _Requirements: R1.1_
- [x] `1.3` Create `web/cv_builder.py` (`CVDocument`, `build_cv()`, `render_cv_pdf()` with `@lru_cache`, section filtering, strict validation). _Requirements: R1.1, R1.2, R1.3, R2.2, R2.3_
- [x] `1.4` Create `web/cv_templates/engineering_ats.typ` implementing the `engineeringresumes` single-column ATS layout with subtle *verdigris* accents and 1–2 page fit. _Requirements: R2.2_
- [x] `1.5` Create `utils/build_cvs.py` and generate all 12 static PDFs (`assets/cv/*.pdf`) + refreshed `assets/Resume_Ernesto_Crespo_software.pdf`. _Requirements: R2.1, R2.2_
- [x] `1.6` Create `tests/test_cv_builder.py`, inspect rendered PDFs visually, verify `pytest`/`ruff`/`bandit`, and commit Phase 1. _Requirements: R1.1–R2.3, R5.1_

### Phase 2 — Bilingual Web UI (`/cv`, `/resume`, `sidebar.py`) & `reflex-pdfslick` Viewer
- [x] `2.1` Create `web/states/cv_state.py` with role selection, PDFSlick toolbar commands, view mode toggle, and static defaults. _Requirements: R3.1, R3.3_
- [x] `2.2` Create `web/components/cv_preview.py` (role selector, interactive `reflex-pdfslick` PDF.js viewer with toolbar, live bilingual HTML preview, print button + `@media print` CSS, static PDF download + GA4 tracking). _Requirements: R3.1, R3.2, R3.3_
- [x] `2.3` Register `/cv` & `/es/cv` in `web/web.py`, add the role download strip to `/resume`, and update `web/components/sidebar.py` (language-aware General PDF + `/cv` link). _Requirements: R3.1, R3.2_
- [x] `2.4` Validate live with Playwright on `/resume`, `/cv`, and `/es/cv`, verify `pytest`/`ruff`/`bandit`/`reflex compile`, and commit Phase 2. _Requirements: R3.1–R3.3, R5.1_

### Phase 3 — Dynamic On-Demand PDF Customizer API (Railway Starlette)
- [x] `3.1` Create `web/cv_api.py` exposing `GET /api/cv.pdf` (`role`, `lang`, `sections`, `download`) with strict parameter validation and cached Typst PDF compilation. _Requirements: R4.1, R4.2_
- [x] `3.2` Register the route via `app.api_transformer = create_cv_api()` in `web/web.py`, fix `pdf_slick` remounting (`key=pdf_url`) on role/section changes, add section toggles to `/cv`, and replace sidebar download button with `View CV by Role`. _Requirements: R3.3, R4.1_
- [x] `3.3` Add `tests/test_cv_api.py` covering valid downloads, custom section subsets, and `400` error handling. _Requirements: R4.1, R4.2, R5.1_
- [x] `3.4` Mark spec `IMPLEMENTED`, validate role switching + dynamic `/api/cv.pdf` live with Playwright, run full verification (`pytest`, `ruff`, `bandit`, `uv lock --check`, `reflex compile`), and commit Phase 3. _Requirements: R5.1_
