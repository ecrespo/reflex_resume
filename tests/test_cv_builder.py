"""Tests for Phase 1 dynamic CV assembly, section filtering, and Typst PDF output."""

from pathlib import Path

import pytest

from utils.build_cvs import LEGACY_PDF, OUT_DIR, count_pdf_pages
from web.cv_builder import (
    all_cv_documents,
    build_cv,
    cv_filename,
    cv_static_url,
    parse_sections,
    render_cv_pdf,
)
from web.cv_profiles import (
    CV_PROFILE_SLUGS,
    DEFAULT_SECTIONS,
    OPTIONAL_SECTIONS,
)
from web.i18n import LANGS


@pytest.mark.parametrize("role_slug", CV_PROFILE_SLUGS)
@pytest.mark.parametrize("lang", LANGS)
def test_build_cv_all_roles_and_languages(role_slug: str, lang: str):
    doc = build_cv(role_slug, lang=lang)
    assert doc.role_slug == role_slug
    assert doc.lang == lang
    assert doc.sections == DEFAULT_SECTIONS
    assert doc.summary.strip()
    assert len(doc.evidence_strip) == 4
    assert len(doc.skills) >= 5
    assert len(doc.experience) >= 1
    assert doc.experience[0]["id"] == "asistensi-se3"
    assert len(doc.projects) >= 4
    assert len(doc.packages_summary["items"]) >= 4
    assert len(doc.certifications) >= 5
    assert doc.education["degree"]
    assert doc.contact["phone"] is None

    # Every embedded URL must use HTTPS.
    for key in ("website", "github", "gitlab", "linkedin"):
        assert doc.contact[key].startswith("https://")
    for proj in doc.projects:
        assert proj["url"].startswith("https://")
    for pkg in doc.packages_summary["items"]:
        assert pkg["url"].startswith("https://")


def test_build_cv_validation_errors():
    with pytest.raises(ValueError, match="Unknown CV role"):
        build_cv("nonexistent-role", lang="en")
    with pytest.raises(ValueError, match="Unsupported language"):
        build_cv("ai-engineer", lang="fr")
    with pytest.raises(ValueError, match="Unknown CV section"):
        parse_sections("summary,bogus_section")


def test_section_filtering_and_publications():
    chosen = parse_sections("projects,summary,publications")
    assert chosen == ("summary", "projects", "publications")

    doc = build_cv("ai-engineer", lang="es", sections=chosen)
    assert doc.sections == ("summary", "projects", "publications")
    assert len(doc.publications) >= 1
    assert all(pub["url"].startswith("https://www.seraph.to/es/blog/") for pub in doc.publications)


def test_optional_phone_handling():
    doc_default = build_cv("general", lang="en")
    assert doc_default.contact["phone"] is None

    doc_phone = build_cv("general", lang="en", phone="+1 555 0100")
    assert doc_phone.contact["phone"] == "+1 555 0100"


def test_filenames_and_static_urls():
    assert cv_filename("ai-engineer", "en") == "Ernesto_Crespo_ai_engineer_en.pdf"
    assert cv_static_url("ai-engineer", "es") == "/cv/Ernesto_Crespo_ai_engineer_es.pdf"


@pytest.mark.parametrize("role_slug", CV_PROFILE_SLUGS)
@pytest.mark.parametrize("lang", LANGS)
def test_render_cv_pdf_and_static_assets_valid(role_slug: str, lang: str):
    pdf_bytes = render_cv_pdf(role_slug, lang=lang)
    assert pdf_bytes.startswith(b"%PDF-")
    assert len(pdf_bytes) > 5_000
    pages = count_pdf_pages(pdf_bytes)
    assert 1 <= pages <= 2, f"{role_slug} ({lang}) rendered {pages} pages"

    asset_path = Path(OUT_DIR) / cv_filename(role_slug, lang)
    assert asset_path.exists(), f"Missing generated static CV: {asset_path}"


def test_legacy_resume_pdf_exists_and_valid():
    assert LEGACY_PDF.exists()
    raw = LEGACY_PDF.read_bytes()
    assert raw.startswith(b"%PDF-")
    assert 1 <= count_pdf_pages(raw) <= 2


def test_all_cv_documents_matrix_and_sections():
    matrix = all_cv_documents()
    assert set(matrix) == set(CV_PROFILE_SLUGS)
    for slug in CV_PROFILE_SLUGS:
        assert set(matrix[slug]) == set(LANGS)
    assert "publications" in OPTIONAL_SECTIONS
