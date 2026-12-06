"""Tests for static data modules, translations, and cross-file invariants."""

import tomllib
from pathlib import Path

from web import (
    dev_dashboard_data,
    packages_data,
    repositories_data,
    resume_data,
    timeline_data,
)
from web.components import footer

ROOT = Path(__file__).resolve().parent.parent


def test_footer_version_matches_pyproject():
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert pyproject["project"]["version"] == footer.VERSION
    assert footer.VERSION_URL.endswith(f"/v{footer.VERSION}")


def test_timeline_slugify_and_unique_ids():
    assert timeline_data.slugify("Certificación Python 3") == "certificacion-python-3"
    assert timeline_data.slugify("2026 Award") == "_2026-award"

    sample = {
        "events": [
            {"text": {"headline": "Same Title"}},
            {"text": {"headline": "Same Title"}},
            {"text": {"headline": ""}},
        ]
    }
    headlines = timeline_data._assign_ids(sample)
    ids = [event["unique_id"] for event in sample["events"]]
    assert ids == ["same-title", "same-title-2", "slide-2"]
    assert headlines["same-title"] == "Same Title"


def test_timeline_data_and_local_certificates_exist():
    events = timeline_data.certifications_data["events"]
    assert len(events) > 0

    unique_ids = [event["unique_id"] for event in events]
    assert len(unique_ids) == len(set(unique_ids))

    certs_dir = ROOT / "assets" / "certificates"
    for event in events:
        url = (event.get("media") or {}).get("url", "")
        if url.startswith("/certificates/"):
            assert (certs_dir / url.removeprefix("/certificates/")).exists()


def test_packages_data_integrity_and_spanish_summaries():
    assert len(packages_data.PACKAGES) > 0
    assert packages_data.count("pypi") + packages_data.count("npm") + packages_data.count(
        "github"
    ) == len(packages_data.PACKAGES)

    assert packages_data.family({"name": "@silverpoint/core"}) == "silverpoint"
    assert packages_data.family({"name": "reflex-silverpoint-react"}) == "reflex"
    assert packages_data.family({"name": "prismal-ai"}) == "prismal"
    assert packages_data.family({"name": "vigia-eew"}) == "apps"
    assert packages_data.family({"name": "framedown"}) == "apps"
    assert packages_data.family({"name": "framedown-kokoro"}) == "apps"

    for pkg in packages_data.PACKAGES:
        pkg_key = packages_data.key(pkg)
        assert pkg_key in packages_data.SUMMARIES_ES, f"Missing Spanish summary for {pkg_key}"
        assert packages_data.summary(pkg, "en")
        assert packages_data.summary(pkg, "es")
        assert pkg.get("repository"), f"Missing repository URL for {pkg_key}"
        if pkg["registry"] == "github" and "kind" in pkg:
            assert pkg["kind"] in packages_data.KINDS_ES


def test_repositories_data_integrity():
    category_ids = {cat["id"] for cat in repositories_data.CATEGORIES}
    assert category_ids == set(repositories_data.CATEGORY_TITLES_ES)

    assert len(repositories_data.REPOSITORIES) > 0
    for repo in repositories_data.REPOSITORIES:
        assert repo["category"] in category_ids
        repo_key = f"{repo['owner']}/{repo['name']}"
        assert repo_key in repositories_data.DESCRIPTIONS_ES


def test_dev_dashboard_slices_and_helpers():
    assert dev_dashboard_data.TOTAL_COMMITS > 0
    assert dev_dashboard_data.short_label("reflex-silverpoint-react") == "rx-silv…"
    assert (
        len(dev_dashboard_data.short_label("Silverpoint ecosystem"))
        <= dev_dashboard_data.LABEL_CHARS
    )
    assert dev_dashboard_data.short_label("AI Engineer") == "AI"

    # Every (period, profile) combination must have a pre-aggregated slice.
    for period in dev_dashboard_data.PERIODS:
        for profile in dev_dashboard_data.PROFILE_OPTIONS:
            profile_key = "all" if profile == dev_dashboard_data.ALL_PROFILES else profile
            key = dev_dashboard_data.slice_key(period["key"], profile_key)
            assert key in dev_dashboard_data.SLICES
            sl = dev_dashboard_data.SLICES[key]
            for required in ("kpis", "monthly", "repos", "tech", "stack", "profile_mix"):
                assert required in sl

    # Fallback returns all-time / all-profiles slice.
    assert (
        dev_dashboard_data.get_slice("unknown", "unknown") is dev_dashboard_data.SLICES["all|all"]
    )

    # Spanish translations for dashboard terms and opportunities.
    assert dev_dashboard_data.es_week("Oct 27") == "27 oct"
    assert dev_dashboard_data.es_list("AI Engineer, Backend Engineer") == (
        "Ingeniero de IA, Ingeniero backend"
    )
    translated = dev_dashboard_data.es_rows(
        [{"label": "AI", "week": "Nov 3", "profile": "AI Engineer"}],
        "label",
        "week",
        "profile",
    )
    assert translated == [{"label": "IA", "week": "3 nov", "profile": "Ingeniero de IA"}]

    for profile in dev_dashboard_data.PROFILE_OPTIONS[1:]:
        assert profile in dev_dashboard_data.OPPORTUNITY_ES


def test_resume_data_present():
    assert len(resume_data.education_data) >= 3
    assert len(resume_data.work_experience_data) > 0
    assert len(resume_data.skills_data) > 0
    assert len(resume_data.social_media_data) > 0
