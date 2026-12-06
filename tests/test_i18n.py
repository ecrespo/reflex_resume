"""Tests for bilingual routing and formatting helpers in `web.i18n`."""

import pytest

from web.i18n import (
    DEFAULT_LANG,
    LANGS,
    format_day,
    format_iso_day,
    format_number,
    localize,
    page_title,
    pick,
    t,
)


def test_t_selects_language():
    assert t("en", "Resume", "Currículum") == "Resume"
    assert t("es", "Resume", "Currículum") == "Currículum"
    assert t("fr", "Resume", "Currículum") == "Resume"


def test_pick_extracts_bilingual_dict_and_leaves_other_values_alone():
    bilingual = {"en": "Home", "es": "Inicio"}
    assert pick(bilingual, "en") == "Home"
    assert pick(bilingual, "es") == "Inicio"
    assert pick("plain", "es") == "plain"
    assert pick({"en": "only-en"}, "en") == {"en": "only-en"}
    assert pick(42, "es") == 42


@pytest.mark.parametrize(
    ("route", "lang", "expected"),
    [
        ("/", "en", "/"),
        ("/", "es", "/es"),
        ("/resume", "en", "/resume"),
        ("/resume", "es", "/es/resume"),
        ("/resume#skills-list", "es", "/es/resume#skills-list"),
        ("/#projects", "es", "/es#projects"),
        ("/feed.xml", "es", "/feed.xml"),
        ("/Resume_Ernesto_Crespo_software.pdf", "es", "/Resume_Ernesto_Crespo_software.pdf"),
        ("#education", "es", "#education"),
        ("https://seraph.to/blog", "es", "https://seraph.to/blog"),
        ("mailto:ecrespo@gmail.com", "es", "mailto:ecrespo@gmail.com"),
    ],
)
def test_localize(route: str, lang: str, expected: str):
    assert localize(route, lang) == expected


def test_page_title():
    assert page_title("en", "", "") == "Seraph"
    assert page_title("es", "", "") == "Seraph"
    assert page_title("en", "Resume", "Currículum") == "Resume | Seraph"
    assert page_title("es", "Resume", "Currículum") == "Currículum | Seraph"


def test_date_formatting():
    assert format_day(2026, 10, 24, "en") == "Oct 24, 2026"
    assert format_day(2026, 10, 24, "es") == "24 oct 2026"
    assert format_day(2026, 3, 5, "en", long=True) == "March 5, 2026"
    assert format_day(2026, 3, 5, "es", long=True) == "5 de marzo de 2026"
    assert format_iso_day("2026-11-29", "en") == "Nov 29, 2026"
    assert format_iso_day("2026-11-29T12:00:00Z", "es") == "29 nov 2026"


def test_format_number():
    assert format_number(3990, "en") == "3,990"
    assert format_number(3990, "es") == "3.990"
    assert format_number(42, "en") == "42"
    assert format_number(42, "es") == "42"


def test_language_constants():
    assert DEFAULT_LANG == "en"
    assert LANGS == ("en", "es")
