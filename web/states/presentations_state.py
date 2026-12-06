"""State for the interactive `/presentations` and `/es/presentations` page.

Manages the active presentation, multi-asset media selection (Marp / PDF / Video),
catalog format and tag filters, and viewer-specific controls for `reflex-pdfslick`,
`reflex_silverpoint_react.sp_deck`, and `reflex-react-player`.
"""

from __future__ import annotations

from typing import Any

import reflex as rx
from reflex_pdfslick import commands as pdf_cmd

from ..presentations_data import (
    ALL_TAGS,
    DEFAULT_SLUG,
    PRESENTATIONS,
    MediaAsset,
    Presentation,
    filter_presentations,
    get_presentation,
    load_marp_markdown,
    resolve_media_source,
    resolve_poster,
)

_VALID_SLUGS: frozenset[str] = frozenset(p.slug for p in PRESENTATIONS)
_VALID_FORMATS: frozenset[str] = frozenset({"all", "marp", "pdf", "video"})
_VALID_TAGS: frozenset[str] = frozenset(ALL_TAGS)


class PresentationsState(rx.State):
    """Reactive state backing the unified presentations stage and catalog."""

    selected_slug: str = DEFAULT_SLUG
    active_media_index: int = 0
    format_filter: str = "all"  # "all" | "marp" | "pdf" | "video"
    tag_filter: str = ""

    # PDFSlick viewer state
    pdf_page: int = 1
    pdf_num_pages: int = 1
    pdf_show_thumbnails: bool = False
    pdf_error: str = ""
    pdf_command: dict[str, Any] = {}

    # Silverpoint Marp deck state
    deck_page: int = 1
    deck_total: int = 1
    deck_show_notes: bool = False

    # Video player state
    video_error: str = ""

    def _current_presentation(self) -> Presentation:
        return get_presentation(self.selected_slug)

    def _current_asset(self) -> MediaAsset:
        pres = self._current_presentation()
        idx = self.active_media_index
        if idx < 0 or idx >= len(pres.media):
            idx = 0
        return pres.media[idx]

    def _reset_viewer_state(self) -> None:
        self.pdf_page = 1
        self.pdf_num_pages = 1
        self.pdf_show_thumbnails = False
        self.pdf_error = ""
        self.pdf_command = {}
        self.deck_page = 1
        self.deck_total = 1
        self.deck_show_notes = False
        self.video_error = ""

    @rx.event
    def sync_from_query(self):
        """Optional `?talk=<slug>` deep-link handler on page load."""
        talk = self.router.url.query_parameters.get("talk", "")
        if talk and talk in _VALID_SLUGS and talk != self.selected_slug:
            self.selected_slug = talk
            self.active_media_index = 0
            self._reset_viewer_state()

    @rx.event
    def select_presentation(self, slug: str):
        if slug not in _VALID_SLUGS:
            return
        self.selected_slug = slug
        self.active_media_index = 0
        self._reset_viewer_state()

    @rx.event
    def select_media_index(self, index: int):
        pres = self._current_presentation()
        if index < 0 or index >= len(pres.media):
            return
        if index != self.active_media_index:
            self.active_media_index = index
            self._reset_viewer_state()

    @rx.event
    def select_media_index_str(self, value: str):
        """String-keyed wrapper for `sp_segmented` (`"0"`, `"1"`, ...)."""
        try:
            idx = int(value)
        except (TypeError, ValueError):
            return
        self.select_media_index(idx)

    @rx.event
    def set_format_filter(self, fmt: str):
        if fmt in _VALID_FORMATS:
            self.format_filter = fmt

    @rx.event
    def toggle_tag(self, tag: str):
        if tag == "":
            self.tag_filter = ""
            return
        if tag not in _VALID_TAGS:
            return
        self.tag_filter = "" if self.tag_filter == tag else tag

    @rx.event
    def clear_filters(self):
        self.format_filter = "all"
        self.tag_filter = ""

    # --- PDFSlick controls ---

    @rx.event
    def toggle_thumbnails(self):
        self.pdf_show_thumbnails = not self.pdf_show_thumbnails

    @rx.event
    def pdf_prev_page(self):
        self.pdf_command = pdf_cmd.prev_page()

    @rx.event
    def pdf_next_page(self):
        self.pdf_command = pdf_cmd.next_page()

    @rx.event
    def pdf_zoom_in(self):
        self.pdf_command = pdf_cmd.zoom_in()

    @rx.event
    def pdf_zoom_out(self):
        self.pdf_command = pdf_cmd.zoom_out()

    @rx.event
    def pdf_fit_slide(self):
        self.pdf_command = pdf_cmd.set_zoom_preset("page-fit")

    @rx.event
    def pdf_fit_width(self):
        self.pdf_command = pdf_cmd.set_zoom_preset("page-width")

    @rx.event
    def on_pdf_load(self, num_pages: int):
        self.pdf_num_pages = int(num_pages) if num_pages else 1
        self.pdf_error = ""

    @rx.event
    def on_pdf_page_change(self, page: int):
        self.pdf_page = int(page) if page else 1

    @rx.event
    def on_pdf_error(self, err: dict[str, Any]):
        self.pdf_error = str(err.get("message", "Unable to render PDF"))

    # --- Silverpoint Marp deck controls ---

    @rx.event
    def on_deck_ready(self, total: int):
        self.deck_total = int(total) if total else 1

    @rx.event
    def on_deck_page_change(self, page: int, total: int):
        self.deck_page = int(page) if page else 1
        if total:
            self.deck_total = int(total)

    @rx.event
    def toggle_deck_notes(self):
        self.deck_show_notes = not self.deck_show_notes

    # --- Video player controls ---

    @rx.event
    def on_video_error(self, message: str):
        self.video_error = str(message) if message else "Unable to load video"

    # --- Computed vars ---

    @rx.var
    def active_media_id(self) -> str:
        return self._current_asset().media_id

    @rx.var
    def active_media_kind(self) -> str:
        return self._current_asset().kind

    @rx.var
    def active_media_count(self) -> int:
        return len(self._current_presentation().media)

    @rx.var
    def active_media_index_str(self) -> str:
        return str(self.active_media_index)

    @rx.var
    def active_media_options_en(self) -> list[dict[str, str]]:
        pres = self._current_presentation()
        return [{"key": str(i), "label": a.label["en"]} for i, a in enumerate(pres.media)]

    @rx.var
    def active_media_options_es(self) -> list[dict[str, str]]:
        pres = self._current_presentation()
        return [{"key": str(i), "label": a.label["es"]} for i, a in enumerate(pres.media)]

    @rx.var
    def active_title_en(self) -> str:
        return self._current_presentation().title["en"]

    @rx.var
    def active_title_es(self) -> str:
        return self._current_presentation().title["es"]

    @rx.var
    def active_summary_en(self) -> str:
        return self._current_presentation().summary["en"]

    @rx.var
    def active_summary_es(self) -> str:
        return self._current_presentation().summary["es"]

    @rx.var
    def active_venue_en(self) -> str:
        return self._current_presentation().venue["en"]

    @rx.var
    def active_venue_es(self) -> str:
        return self._current_presentation().venue["es"]

    @rx.var
    def active_date(self) -> str:
        return self._current_presentation().date

    @rx.var
    def active_blog_slug(self) -> str:
        return self._current_presentation().blog_slug or ""

    @rx.var
    def active_repo_url(self) -> str:
        return self._current_presentation().repo_url or ""

    @rx.var
    def active_pdf_url_en(self) -> str:
        asset = self._current_asset()
        return resolve_media_source(asset, "en") if asset.kind == "pdf" else ""

    @rx.var
    def active_pdf_url_es(self) -> str:
        asset = self._current_asset()
        return resolve_media_source(asset, "es") if asset.kind == "pdf" else ""

    @rx.var
    def active_pdf_filename(self) -> str:
        asset = self._current_asset()
        if asset.kind != "pdf":
            return ""
        return asset.download_filename or f"{self.selected_slug}.pdf"

    @rx.var
    def active_marp_en(self) -> str:
        asset = self._current_asset()
        return load_marp_markdown(asset, "en") if asset.kind == "marp" else ""

    @rx.var
    def active_marp_es(self) -> str:
        asset = self._current_asset()
        return load_marp_markdown(asset, "es") if asset.kind == "marp" else ""

    @rx.var
    def active_video_src_en(self) -> str:
        asset = self._current_asset()
        return resolve_media_source(asset, "en") if asset.kind == "video" else ""

    @rx.var
    def active_video_src_es(self) -> str:
        asset = self._current_asset()
        return resolve_media_source(asset, "es") if asset.kind == "video" else ""

    @rx.var
    def active_video_poster_en(self) -> str:
        asset = self._current_asset()
        if asset.kind != "video":
            return ""
        return resolve_poster(asset, "en") or ""

    @rx.var
    def active_video_poster_es(self) -> str:
        asset = self._current_asset()
        if asset.kind != "video":
            return ""
        return resolve_poster(asset, "es") or ""

    @rx.var
    def filtered_slugs(self) -> list[str]:
        return [p.slug for p in filter_presentations(self.format_filter, tag=self.tag_filter)]

    @rx.var
    def filtered_count(self) -> int:
        return len(self.filtered_slugs)
