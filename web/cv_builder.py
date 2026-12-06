"""Deterministic CV document assembly and Typst PDF compilation.

Reads exclusively from the repository's structured data modules (`resume_data`,
`home_data`, `repositories_data`, `packages_data`, `dev_dashboard_data`,
`timeline_data`, and `web.blog.paths`). No external API calls occur at build or
render time. See `specs/dynamic-cv-generator.md`.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import typst

from . import (
    dev_dashboard_data,
    home_data,
    packages_data,
    repositories_data,
    resume_data,
    timeline_data,
)
from .cv_profiles import (
    CV_PROFILE_MAP,
    CV_PROFILES,
    DEFAULT_SECTIONS,
    OPTIONAL_SECTIONS,
    SECTION_LABELS,
)
from .i18n import LANGS, format_iso_day, format_number, pick, t

TEMPLATE_PATH = Path(__file__).resolve().parent / "cv_templates" / "engineering_ats.typ"
SITE_URL = "https://www.seraph.to"

# Map Dev Dashboard impact project names to structured metadata (for links & bilingual copy).
_PROJECT_META: dict[str, dict[str, Any]] = {
    "Prismal ecosystem": {
        "name": "Prismal AI",
        "home_name": "Prismal AI",
        "repo_key": "prismal-ai/prismal",
        "url": "https://github.com/prismal-ai",
        "links": [
            {"label": "GitHub", "url": "https://github.com/prismal-ai"},
            {"label": "PyPI", "url": "https://pypi.org/project/prismal-ai/"},
        ],
    },
    "umbral": {
        "name": "Umbral",
        "home_name": "Umbral",
        "repo_key": "ecrespo/umbral",
        "url": "https://github.com/ecrespo/umbral",
        "links": [{"label": "GitHub", "url": "https://github.com/ecrespo/umbral"}],
    },
    "Silverpoint ecosystem": {
        "name": "Silverpoint",
        "home_name": "Silverpoint",
        "repo_key": "ecrespo/silverpoint",
        "url": "https://github.com/ecrespo/silverpoint",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/silverpoint"},
            {"label": "npm", "url": "https://www.npmjs.com/org/silverpoint"},
            {"label": "Site", "url": "https://silverpointweb.vercel.app/"},
        ],
    },
    "framedown": {
        "name": "Framedown",
        "home_name": "Framedown",
        "repo_key": "ecrespo/framedown",
        "url": "https://github.com/ecrespo/framedown",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/framedown"},
            {"label": "PyPI", "url": "https://pypi.org/project/framedown/"},
        ],
    },
    "vigia-eew": {
        "name": "Vigia EEW",
        "home_name": "Vigia EEW",
        "repo_key": "ecrespo/vigia-eew",
        "url": "https://github.com/ecrespo/vigia-eew",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/vigia-eew"},
            {"label": "PyPI", "url": "https://pypi.org/project/vigia-eew/"},
        ],
    },
    "Reflex component suite": {
        "name": {"en": "Reflex Component Suite (38 repos)", "es": "Suite de componentes Reflex"},
        "repo_key": None,
        "summary": {
            "en": (
                "37+ open-source Reflex wrappers published on PyPI bringing React visualization, "
                "mapping, 3D, medical imaging (DICOM/NiiVue), PDF and AI chat libraries to Python."
            ),
            "es": (
                "Más de 37 componentes open-source de Reflex publicados en PyPI que llevan "
                "librerías React de visualización, mapas, 3D, imagen médica, PDF y chat IA a Python."
            ),
        },
        "tags": ["Python", "Reflex", "React", "TypeScript", "PyPI"],
        "url": "https://pypi.org/user/seraph13/",
        "links": [{"label": "PyPI", "url": "https://pypi.org/user/seraph13/"}],
    },
    "reflex-agentkit": {
        "name": "reflex-agentkit",
        "repo_key": "ecrespo/reflex-agentkit",
        "url": "https://github.com/ecrespo/reflex-agentkit",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/reflex-agentkit"},
            {"label": "PyPI", "url": "https://pypi.org/project/reflex-agentkit/"},
        ],
    },
    "reflex-agentlens": {
        "name": "reflex-agentlens",
        "repo_key": "ecrespo/reflex-agentlens",
        "url": "https://github.com/ecrespo/reflex-agentlens",
        "links": [{"label": "GitHub", "url": "https://github.com/ecrespo/reflex-agentlens"}],
    },
    "reflex-mcphost": {
        "name": "reflex-mcphost",
        "repo_key": "ecrespo/reflex-mcphost",
        "url": "https://github.com/ecrespo/reflex-mcphost",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/reflex-mcphost"},
            {"label": "PyPI", "url": "https://pypi.org/project/reflex-mcphost/"},
        ],
    },
    "reflex_resume": {
        "name": "seraph.to (reflex_resume)",
        "repo_key": "ecrespo/reflex_resume",
        "url": "https://github.com/ecrespo/reflex_resume",
        "links": [
            {"label": "GitHub", "url": "https://github.com/ecrespo/reflex_resume"},
            {"label": "Site", "url": SITE_URL},
        ],
    },
    "LangChain / LangGraph labs": {
        "name": {
            "en": "LangChain & LangGraph Labs",
            "es": "Laboratorios de LangChain y LangGraph",
        },
        "repo_key": "ecrespo/Langgraph_tutorials",
        "url": "https://github.com/ecrespo/Langgraph_tutorials",
        "links": [{"label": "GitHub", "url": "https://github.com/ecrespo/Langgraph_tutorials"}],
    },
}

_REPOS_BY_KEY: dict[str, dict] = {
    f"{r['owner']}/{r['name']}": r for r in repositories_data.REPOSITORIES
}
_HOME_BY_NAME: dict[str, dict] = {p["name"]: p for p in home_data.PROJECTS}
_IMPACT_BY_NAME: dict[str, dict] = {p["project"]: p for p in dev_dashboard_data.IMPACT}
_PACKAGES_BY_KEY: dict[str, dict] = {packages_data.key(p): p for p in packages_data.PACKAGES}
_SKILLS_BY_CATEGORY: dict[str, str] = {cat: items for cat, items in resume_data.skills_data}


@dataclass(frozen=True)
class CVDocument:
    """Serializable, language-specific CV payload consumed by both Typst and web UI."""

    role_slug: str
    role_label: str
    canonical_profile: str
    lang: str
    as_of: str
    as_of_formatted: str
    sections: tuple[str, ...]
    headings: dict[str, str]
    contact: dict[str, Any]
    summary: str
    evidence_strip: list[dict[str, str]]
    skills: list[dict[str, str]]
    active_stack: list[str]
    experience: list[dict[str, Any]]
    early_experience_note: str
    projects: list[dict[str, Any]]
    packages_summary: dict[str, Any]
    certifications: list[dict[str, Any]]
    education: dict[str, str]
    publications: list[dict[str, str]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def cv_filename(role_slug: str, lang: str) -> str:
    """Download filename for a `(role_slug, lang)` CV PDF."""
    _validate_role_lang(role_slug, lang)
    return f"Ernesto_Crespo_{role_slug.replace('-', '_')}_{lang}.pdf"


def cv_static_url(role_slug: str, lang: str) -> str:
    """Static asset URL under `/cv/` for a `(role_slug, lang)` CV PDF."""
    return f"/cv/{cv_filename(role_slug, lang)}"


def _validate_role_lang(role_slug: str, lang: str) -> None:
    if role_slug not in CV_PROFILE_MAP:
        valid = ", ".join(sorted(CV_PROFILE_MAP))
        raise ValueError(f"Unknown CV role '{role_slug}'. Expected one of: {valid}")
    if lang not in LANGS:
        raise ValueError(f"Unsupported language '{lang}'. Expected one of: {', '.join(LANGS)}")


def parse_sections(raw: str | Iterable[str] | None) -> tuple[str, ...]:
    """Validate and normalize requested CV sections, preserving canonical display order."""
    if raw is None:
        return DEFAULT_SECTIONS
    if isinstance(raw, str):
        items = [part.strip().lower() for part in raw.split(",") if part.strip()]
    else:
        items = [str(part).strip().lower() for part in raw if str(part).strip()]
    if not items:
        return DEFAULT_SECTIONS
    unknown = [item for item in items if item not in OPTIONAL_SECTIONS]
    if unknown:
        raise ValueError(
            f"Unknown CV section(s): {', '.join(unknown)}. "
            f"Valid sections: {', '.join(OPTIONAL_SECTIONS)}"
        )
    chosen = set(items)
    return tuple(sec for sec in OPTIONAL_SECTIONS if sec in chosen)


def _int_from_kpi(value: Any) -> int:
    if isinstance(value, int):
        return value
    return int(str(value).replace(",", "").replace(".", ""))


def _build_contact(lang: str, phone: str | None) -> dict[str, Any]:
    raw = resume_data.CONTACT_DATA
    resolved_phone = (phone if phone is not None else os.environ.get("CV_PHONE", "")).strip()
    return {
        "name": raw["name"],
        "handle": raw["handle"],
        "email": raw["email"],
        "phone": resolved_phone or None,
        "location": pick(raw["location"], lang),
        "work_mode": pick(raw["work_mode"], lang),
        "website": raw["website"],
        "github": raw["github"],
        "gitlab": raw["gitlab"],
        "linkedin": raw["linkedin"],
        "languages": [
            {"name": pick(item["name"], lang), "level": pick(item["level"], lang)}
            for item in raw["languages"]
        ],
        "methodologies": list(raw["methodologies"]),
    }


def _build_evidence(canonical_profile: str, lang: str) -> list[dict[str, str]]:
    profile_key = "all" if canonical_profile == "All profiles" else canonical_profile
    all_slice = dev_dashboard_data.get_slice("all", profile_key)
    commits = _int_from_kpi(all_slice["kpis"]["commits"])
    repos = int(all_slice["kpis"]["repos"])
    pypi_n = packages_data.count("pypi")
    npm_n = packages_data.count("npm")
    gh_n = packages_data.count("github")
    total_pkgs = pypi_n + npm_n + gh_n
    return [
        {
            "label": t(lang, "Experience", "Experiencia"),
            "value": t(lang, "20+ years", "20+ años"),
        },
        {
            "label": t(lang, "Verified commits", "Commits verificados"),
            "value": format_number(commits, lang),
        },
        {
            "label": t(lang, "Repositories", "Repositorios"),
            "value": format_number(repos, lang),
        },
        {
            "label": t(lang, "Published packages", "Paquetes publicados"),
            "value": f"{total_pkgs} ({pypi_n} PyPI · {npm_n} npm · {gh_n} GH)",
        },
    ]


def _build_skills(
    cfg: dict, canonical_profile: str, lang: str
) -> tuple[list[dict[str, str]], list[str]]:
    rows = []
    for cat in cfg["skill_categories"]:
        if cat in _SKILLS_BY_CATEGORY:
            label = (
                t(lang, "AI & Agents", "IA y agentes")
                if cat == "IA"
                else resume_data.translate(cat, lang)
            )
            rows.append({"category": label, "items": _SKILLS_BY_CATEGORY[cat]})
    profile_key = "all" if canonical_profile == "All profiles" else canonical_profile
    recent_slice = dev_dashboard_data.get_slice("last12", profile_key)
    active_stack = [row["component"] for row in recent_slice.get("stack", [])[:10]]
    return rows, active_stack


def _build_experience(cfg: dict, canonical_profile: str, lang: str) -> list[dict[str, Any]]:
    matched = resume_data.experience_for_profile(canonical_profile, include_early=False)
    # Always guarantee the current role is listed first.
    all_core = resume_data.experience_for_profile(None, include_early=False)
    if all_core and (not matched or matched[0]["id"] != all_core[0]["id"]):
        matched = [all_core[0], *[r for r in matched if r["id"] != all_core[0]["id"]]]

    selected = matched[: cfg["exp_limit"]]
    out = []
    for row in selected:
        out.append(
            {
                "id": row["id"],
                "title": resume_data.translate(row["title"], lang),
                "company": resume_data.translate(row["company"], lang),
                "period": resume_data.period_text(row["period"], lang),
                "responsibilities": [
                    resume_data.translate(bullet, lang) for bullet in row["responsibilities"]
                ],
                "tech_stack": resume_data.translate(row["tech_stack"], lang),
            }
        )
    return out


def _project_description(impact_key: str, meta: dict, lang: str) -> str:
    if "summary" in meta:
        return pick(meta["summary"], lang)
    home_name = meta.get("home_name")
    if home_name and home_name in _HOME_BY_NAME:
        return pick(_HOME_BY_NAME[home_name]["tagline"], lang)
    repo_key = meta.get("repo_key")
    if repo_key and repo_key in _REPOS_BY_KEY:
        if lang == "es" and repo_key in repositories_data.DESCRIPTIONS_ES:
            return repositories_data.DESCRIPTIONS_ES[repo_key]
        return _REPOS_BY_KEY[repo_key]["description"]
    return ""


def _project_tags(meta: dict) -> list[str]:
    if "tags" in meta:
        return list(meta["tags"])
    home_name = meta.get("home_name")
    if home_name and home_name in _HOME_BY_NAME:
        return list(_HOME_BY_NAME[home_name]["tags"])
    repo_key = meta.get("repo_key")
    if repo_key and repo_key in _REPOS_BY_KEY:
        return list(_REPOS_BY_KEY[repo_key]["tags"])
    return []


def _build_projects(cfg: dict, canonical_profile: str, lang: str) -> list[dict[str, Any]]:
    boost_order = list(cfg["project_boost"])
    candidates: list[str] = []
    for key in boost_order:
        if key in _IMPACT_BY_NAME and key not in candidates:
            candidates.append(key)
    for row in dev_dashboard_data.IMPACT:
        key = row["project"]
        if key in candidates or key not in _PROJECT_META:
            continue
        if canonical_profile == "All profiles" or canonical_profile in row["profiles"]:
            candidates.append(key)

    projects = []
    for key in candidates[: cfg["project_limit"]]:
        impact_row = _IMPACT_BY_NAME[key]
        meta = _PROJECT_META[key]
        commits_fmt = format_number(impact_row["commits"], lang)
        parts = [f"{commits_fmt} commits"]
        if impact_row.get("tests"):
            parts.append(
                t(
                    lang,
                    f"{format_number(impact_row['tests'], lang)} test commits",
                    f"{format_number(impact_row['tests'], lang)} con tests",
                )
            )
        if impact_row.get("pypi"):
            parts.append(f"{impact_row['pypi']} PyPI")
        if impact_row.get("tags"):
            n_tags = impact_row["tags"]
            parts.append(
                t(
                    lang,
                    f"{n_tags} release" if n_tags == 1 else f"{n_tags} releases",
                    f"{n_tags} versión" if n_tags == 1 else f"{n_tags} versiones",
                )
            )
        projects.append(
            {
                "key": key,
                "name": pick(meta["name"], lang),
                "description": _project_description(key, meta, lang),
                "metrics": " · ".join(parts),
                "tags": _project_tags(meta)[:6],
                "url": meta["url"],
                "links": meta["links"],
            }
        )
    return projects


def _build_packages(cfg: dict, lang: str) -> dict[str, Any]:
    featured: list[dict[str, Any]] = []
    seen: set[str] = set()
    for pkg_key in cfg["featured_packages"]:
        pkg = _PACKAGES_BY_KEY.get(pkg_key)
        if pkg and pkg_key not in seen:
            seen.add(pkg_key)
            featured.append(pkg)
    for family_name in cfg["package_families"]:
        for pkg in packages_data.PACKAGES:
            pkg_key = packages_data.key(pkg)
            if len(featured) >= 6:
                break
            if pkg_key not in seen and packages_data.family(pkg) == family_name:
                seen.add(pkg_key)
                featured.append(pkg)

    items = [
        {
            "name": pkg["name"],
            "registry": "PyPI" if pkg["registry"] == "pypi" else pkg["registry"],
            "version": pkg["version"],
            "summary": packages_data.summary(pkg, lang),
            "url": pkg["url"],
        }
        for pkg in featured[:6]
    ]
    return {
        "total": len(packages_data.PACKAGES),
        "pypi": packages_data.count("pypi"),
        "npm": packages_data.count("npm"),
        "github": packages_data.count("github"),
        "items": items,
    }


def _build_publications(cfg: dict, lang: str, limit: int = 3) -> list[dict[str, str]]:
    from .blog.paths import sorted_posts
    from .i18n import localize

    keywords = tuple(k.lower() for k in cfg.get("blog_keywords", ()))
    out: list[dict[str, str]] = []
    for post in sorted_posts:
        card = post.card(lang)
        haystack = f"{card['title']} {card['category']} {' '.join(card['tags'])}".lower()
        if any(kw in haystack for kw in keywords):
            out.append(
                {
                    "title": card["title"],
                    "date": post.date.strftime("%Y-%m"),
                    "category": card["category"],
                    "url": f"{SITE_URL}{localize(f'/blog/{post.slug}', lang)}",
                }
            )
            if len(out) >= limit:
                break
    return out


def build_cv(
    role_slug: str,
    lang: str = "en",
    sections: str | Iterable[str] | None = None,
    phone: str | None = None,
) -> CVDocument:
    """Assemble a role-tailored `CVDocument` from repository data sources."""
    _validate_role_lang(role_slug, lang)
    chosen_sections = parse_sections(sections)
    cfg = CV_PROFILE_MAP[role_slug]
    canonical_profile = cfg["profile"]

    skills, active_stack = _build_skills(cfg, canonical_profile, lang)
    degree, university, year = resume_data.education_data

    early_note = t(
        lang,
        "Earlier experience (1998–2014): Linux Systems Administration, SCADA & Network "
        "Architecture, and University Teaching at PDVSA, Cenditel, Fundabit, José Antonio Páez "
        "University, and Carabobo University.",
        "Experiencia previa (1998–2014): Administración de sistemas Linux, arquitectura SCADA y "
        "redes, y docencia universitaria en PDVSA, Cenditel, Fundabit, Universidad José Antonio "
        "Páez y Universidad de Carabobo.",
    )

    publications = _build_publications(cfg, lang) if "publications" in chosen_sections else []

    return CVDocument(
        role_slug=role_slug,
        role_label=pick(cfg["title"], lang),
        canonical_profile=canonical_profile,
        lang=lang,
        as_of=dev_dashboard_data.DATA_AS_OF,
        as_of_formatted=format_iso_day(dev_dashboard_data.DATA_AS_OF, lang),
        sections=chosen_sections,
        headings={k: pick(v, lang) for k, v in SECTION_LABELS.items()},
        contact=_build_contact(lang, phone),
        summary=pick(cfg["summary"], lang),
        evidence_strip=_build_evidence(canonical_profile, lang),
        skills=skills,
        active_stack=active_stack,
        experience=_build_experience(cfg, canonical_profile, lang),
        early_experience_note=early_note,
        projects=_build_projects(cfg, canonical_profile, lang),
        packages_summary=_build_packages(cfg, lang),
        certifications=timeline_data.certifications_for_profile(
            canonical_profile, limit=cfg["cert_limit"]
        ),
        education={
            "degree": resume_data.translate(degree, lang),
            "university": resume_data.translate(university, lang),
            "year": year,
        },
        publications=publications,
    )


@lru_cache(maxsize=64)
def _compile_cached(
    role_slug: str,
    lang: str,
    sections: tuple[str, ...],
    phone: str,
) -> bytes:
    doc = build_cv(role_slug, lang=lang, sections=sections, phone=phone)
    payload = json.dumps(doc.to_dict(), ensure_ascii=False)
    pdf_bytes = typst.compile(
        str(TEMPLATE_PATH),
        ignore_system_fonts=True,
        sys_inputs={"data": payload},
    )
    if not isinstance(pdf_bytes, bytes):
        raise RuntimeError("Expected bytes from typst.compile")
    return pdf_bytes


def render_cv_pdf(
    role_slug: str,
    lang: str = "en",
    sections: str | Iterable[str] | None = None,
    phone: str | None = None,
) -> bytes:
    """Compile a role-tailored CV to ATS-friendly PDF bytes via Typst (LRU-cached)."""
    _validate_role_lang(role_slug, lang)
    normalized_sections = parse_sections(sections)
    resolved_phone = (phone if phone is not None else os.environ.get("CV_PHONE", "")).strip()
    return _compile_cached(role_slug, lang, normalized_sections, resolved_phone)


def all_cv_documents() -> dict[str, dict[str, dict[str, Any]]]:
    """Precomputed `{role_slug: {lang: doc_dict}}` lookup for static UI rendering."""
    return {
        cfg["slug"]: {lang: build_cv(cfg["slug"], lang=lang).to_dict() for lang in LANGS}
        for cfg in CV_PROFILES
    }
