"""TDD tests for PresentationsState, navigation wiring, and route registration."""

from __future__ import annotations

from web.components.navbar import NAV_ITEMS
from web.presentations_data import DEFAULT_SLUG, PRESENTATIONS, filter_presentations
from web.states.presentations_state import PresentationsState


def _make_state() -> PresentationsState:
    return PresentationsState()


def test_default_state_points_to_featured_marp_deck():
    st = _make_state()
    assert st.selected_slug == DEFAULT_SLUG
    assert st.active_media_index == 0
    assert st.format_filter == "all"
    assert st.tag_filter == ""
    assert st.active_media_kind == "marp"
    assert st.active_media_id == "marp-silverpoint-live-decks"
    assert "```silverpoint" in st.active_marp_en
    assert "```silverpoint" in st.active_marp_es


def test_selecting_pdf_and_video_presentations_updates_active_viewer_and_resets_errors():
    st = _make_state()
    st.video_error = "stale"
    st.pdf_error = "stale"
    st.pdf_page = 5
    st.deck_page = 3

    st.select_presentation("arquitectura-agentes-ia-langgraph")
    assert st.selected_slug == "arquitectura-agentes-ia-langgraph"
    assert st.active_media_kind == "pdf"
    assert st.active_pdf_url_en == "/presentations/arquitectura-agentes-ia-langgraph-2026-05.pdf"
    assert st.pdf_page == 1
    assert st.pdf_error == ""
    assert st.video_error == ""

    st.select_presentation("framedown-markdown-to-video")
    assert st.active_media_kind == "video"
    assert "CE6PUsOilYc" in st.active_video_src_en
    assert st.active_media_count == 2

    # Switch to companion local bilingual MP4
    st.select_media_index(1)
    assert st.active_media_index == 1
    assert st.active_video_src_en == "/blog/video/framedown-tour.en.mp4"
    assert st.active_video_src_es == "/blog/video/framedown-tour.es.mp4"
    assert st.active_video_poster_en == "/blog/video/framedown-tour.en.jpg"
    assert st.active_video_poster_es == "/blog/video/framedown-tour.es.jpg"

    # Unknown slug or out-of-range media index is ignored safely
    st.select_presentation("does-not-exist")
    assert st.selected_slug == "framedown-markdown-to-video"
    st.select_media_index(99)
    assert st.active_media_index == 1


def test_multi_asset_marp_to_pdf_switching():
    st = _make_state()
    st.select_presentation("prisma-notebooks")
    assert st.active_media_kind == "marp"
    assert "prisma-notebooks" in st.active_marp_es

    st.select_media_index(1)
    assert st.active_media_kind == "pdf"
    assert st.active_pdf_url_es == "/presentations/prisma-notebooks-2026-11.pdf"


def test_format_and_tag_filters():
    st = _make_state()
    assert st.filtered_count == len(PRESENTATIONS)

    st.set_format_filter("video")
    assert st.format_filter == "video"
    assert st.filtered_count == len(filter_presentations("video"))
    assert "framedown-markdown-to-video" in st.filtered_slugs
    assert "streamlit-intro-tutorial" in st.filtered_slugs

    st.set_format_filter("invalid")
    assert st.format_filter == "video"

    st.set_format_filter("all")
    st.toggle_tag("Debian")
    assert st.tag_filter == "Debian"
    assert st.filtered_count == len(filter_presentations("all", tag="Debian"))

    # Toggling the same tag clears it
    st.toggle_tag("Debian")
    assert st.tag_filter == ""
    assert st.filtered_count == len(PRESENTATIONS)


def test_viewer_controls_and_error_handlers():
    st = _make_state()
    st.on_deck_ready(4)
    assert st.deck_total == 4
    st.on_deck_page_change(2, 4)
    assert st.deck_page == 2
    assert st.deck_total == 4
    st.toggle_deck_notes()
    assert st.deck_show_notes is True

    st.on_pdf_load(26)
    assert st.pdf_num_pages == 26
    st.on_pdf_page_change(7)
    assert st.pdf_page == 7
    st.pdf_fit_slide()
    assert st.pdf_command.get("action") == "zoomPreset"
    assert st.pdf_command.get("value") == "page-fit"
    st.pdf_fit_width()
    assert st.pdf_command.get("action") == "zoomPreset"
    assert st.pdf_command.get("value") == "page-width"
    st.toggle_thumbnails()
    assert st.pdf_show_thumbnails is True
    st.on_pdf_error({"message": "corrupt pdf"})
    assert st.pdf_error == "corrupt pdf"

    st.on_video_error("network blocked")
    assert st.video_error == "network blocked"


def test_navbar_includes_presentations_entry():
    urls = [url for _, url in NAV_ITEMS]
    assert "/presentations" in urls
    entry = next(text for text, url in NAV_ITEMS if url == "/presentations")
    assert entry["en"] == "Presentations"
    assert entry["es"] == "Presentaciones"
