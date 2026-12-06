# Changelog

The site's version lives in `pyproject.toml` (`[project] version`) and is shown in the footer of
every page. Each release is tagged `v<version>` in git. Versions follow [Semantic
Versioning](https://semver.org): **major** for a redesign or a change in the site's structure,
**minor** for a new page, section or feature, **patch** for fixes, data refreshes and new blog
posts.

## 1.0.2 — 2026-12-05

- Dev Dashboard Stats: refreshed GitHub EDA as of 2026-12-05 (4,365 hand-written commits across 163
  repositories of `ecrespo` and `prismal-ai`, 2,816 in 2026), with `framedown` entering the top-5
  impact ranking and updated profile opportunity notes (EN/ES).
- Portfolio: refreshed published packages (67 total: 50 PyPI, 13 npm, 4 GitHub releases) adding
  `framedown` and `framedown-kokoro` (v0.1.1) with GitHub links and Spanish summaries; added
  `ecrespo/framedown` (250 commits) and refreshed commit figures for `umbral` (452),
  `reflex_resume` (79) and `silverpoint_web` (26).
- Home: updated profile summary and figures (4,365 commits, 50 PyPI packages), added the
  `Framedown` project card, refreshed `Umbral` and `Silverpoint` stats, and extended monthly
  project activity through December 2026.

## 1.0.1 — 2026-11-29

- Blog: new post "framedown 0.1.0" (Spanish and English), announcing the Markdown-to-video
  package, with the two-minute tour in both languages, its captions and posters.
- Atom feeds regenerated.

## 1.0.0 — 2026-11-28

First versioned release. Everything before it is in the git history.

- Bilingual site (English and Spanish under `/es`) built with Reflex and silverpoint, exported
  statically to Vercel, with the backend on Railway.
- Home: profile summary, figures from the GitHub EDA and the main projects with their monthly
  activity.
- Resume: education, work experience, skills with radar charts, social media and the
  certifications timeline.
- Portfolio: notebooks, one card per published package (PyPI, npm and GitHub releases) and one per
  repository, grouped by category.
- Dev Dashboard Stats: an interactive EDA of 3,990 hand-written commits across ecrespo and
  prismal-ai.
- Blog: posts in Spanish with English translations, archives, categories, tags and an Atom feed
  per language.
- Footer with the site's version.
