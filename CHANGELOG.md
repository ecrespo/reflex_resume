# Changelog

The site's version lives in `pyproject.toml` (`[project] version`) and is shown in the footer of
every page. Each release is tagged `v<version>` in git. Versions follow [Semantic
Versioning](https://semver.org): **major** for a redesign or a change in the site's structure,
**minor** for a new page, section or feature, **patch** for fixes, data refreshes and new blog
posts.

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
