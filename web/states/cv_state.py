"""State for the interactive `/cv` viewer, section customizer, and role-tailored PDF downloads."""

from __future__ import annotations

import os
from typing import Any

import reflex as rx
from reflex_pdfslick import commands as pdf_cmd

from ..cv_builder import cv_filename, cv_static_url
from ..cv_profiles import (
    CV_PROFILE_MAP,
    CV_PROFILE_SLUGS,
    DEFAULT_SECTIONS,
    OPTIONAL_SECTIONS,
)

DEFAULT_CV_ROLE = CV_PROFILE_SLUGS[0]  # "forward-deployed-engineer"
_API_URL = os.environ.get("API_URL", "https://api.seraph.to").rstrip("/")


class CVState(rx.State):
    """Holds the selected CV role, section filters, preview mode, and PDFSlick controls."""

    role: str = DEFAULT_CV_ROLE
    view_mode: str = "pdf"  # "pdf" | "web"
    selected_sections: list[str] = list(DEFAULT_SECTIONS)

    # PDFSlick viewer state
    pdf_page: int = 1
    pdf_num_pages: int = 2
    pdf_show_thumbnails: bool = False
    pdf_error: str = ""
    pdf_command: dict[str, Any] = {}

    @rx.event
    def set_role(self, value: str):
        if value in CV_PROFILE_MAP and value != self.role:
            self.role = value
            self.pdf_page = 1
            self.pdf_error = ""
            self.pdf_command = {}

    @rx.event
    def set_view_mode(self, value: str):
        if value in ("pdf", "web"):
            self.view_mode = value

    @rx.event
    def toggle_section(self, section: str):
        if section not in OPTIONAL_SECTIONS:
            return
        current = set(self.selected_sections)
        if section in current:
            if len(current) <= 1:
                return  # Keep at least one section active.
            current.remove(section)
        else:
            current.add(section)
        self.selected_sections = [s for s in OPTIONAL_SECTIONS if s in current]
        self.pdf_page = 1
        self.pdf_error = ""
        self.pdf_command = {}

    @rx.event
    def reset_sections(self):
        self.selected_sections = list(DEFAULT_SECTIONS)
        self.pdf_page = 1
        self.pdf_error = ""
        self.pdf_command = {}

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
    def pdf_fit_width(self):
        self.pdf_command = pdf_cmd.set_zoom_preset("page-width")

    @rx.event
    def pdf_print(self):
        self.pdf_command = pdf_cmd.print_document()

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

    @rx.var
    def is_custom_sections(self) -> bool:
        return tuple(self.selected_sections) != DEFAULT_SECTIONS

    def _pdf_url_for(self, lang: str, download: bool = False) -> str:
        if not self.is_custom_sections:
            return cv_static_url(self.role, lang)
        sections_csv = ",".join(self.selected_sections)
        suffix = "&download=1" if download else ""
        return f"{_API_URL}/api/cv.pdf?role={self.role}&lang={lang}&sections={sections_csv}{suffix}"

    @rx.var
    def pdf_url_en(self) -> str:
        return self._pdf_url_for("en", download=False)

    @rx.var
    def pdf_url_es(self) -> str:
        return self._pdf_url_for("es", download=False)

    @rx.var
    def pdf_download_url_en(self) -> str:
        return self._pdf_url_for("en", download=True)

    @rx.var
    def pdf_download_url_es(self) -> str:
        return self._pdf_url_for("es", download=True)

    @rx.var
    def pdf_filename_en(self) -> str:
        return cv_filename(self.role, "en")

    @rx.var
    def pdf_filename_es(self) -> str:
        return cv_filename(self.role, "es")
