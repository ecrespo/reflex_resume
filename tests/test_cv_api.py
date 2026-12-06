"""Tests for the Phase 3 on-demand Starlette CV PDF API (`GET /api/cv.pdf`)."""

from starlette.testclient import TestClient

from utils.build_cvs import count_pdf_pages
from web.cv_api import create_cv_api


def _client() -> TestClient:
    return TestClient(create_cv_api())


def test_cv_api_valid_inline_and_download():
    client = _client()
    resp = client.get("/api/cv.pdf?role=ai-engineer&lang=en")
    assert resp.status_code == 200
    assert resp.headers["content-type"] == "application/pdf"
    assert resp.headers["content-disposition"].startswith("inline;")
    assert "Ernesto_Crespo_ai_engineer_en.pdf" in resp.headers["content-disposition"]
    assert resp.content.startswith(b"%PDF-")
    assert 1 <= count_pdf_pages(resp.content) <= 2

    dl = client.get("/api/cv.pdf?role=ai-engineer&lang=es&download=1")
    assert dl.status_code == 200
    assert dl.headers["content-disposition"].startswith("attachment;")
    assert "Ernesto_Crespo_ai_engineer_es.pdf" in dl.headers["content-disposition"]


def test_cv_api_custom_sections_and_publications():
    client = _client()
    compact = client.get(
        "/api/cv.pdf?role=backend-engineer&lang=en&sections=summary,skills,education"
    )
    assert compact.status_code == 200
    assert compact.content.startswith(b"%PDF-")
    assert count_pdf_pages(compact.content) == 1

    with_pubs = client.get(
        "/api/cv.pdf?role=full-stack-engineer&lang=es&sections=summary,projects,publications,education"
    )
    assert with_pubs.status_code == 200
    assert with_pubs.content.startswith(b"%PDF-")
    assert 1 <= count_pdf_pages(with_pubs.content) <= 2


def test_cv_api_validation_errors():
    client = _client()
    bad_role = client.get("/api/cv.pdf?role=astronaut&lang=en")
    assert bad_role.status_code == 400
    assert "Unknown CV role" in bad_role.json()["error"]

    bad_lang = client.get("/api/cv.pdf?role=general&lang=de")
    assert bad_lang.status_code == 400
    assert "Unsupported language" in bad_lang.json()["error"]

    bad_sec = client.get("/api/cv.pdf?role=general&lang=en&sections=summary,nonexistent")
    assert bad_sec.status_code == 400
    assert "Unknown CV section" in bad_sec.json()["error"]
