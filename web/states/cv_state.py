"""State for the interactive `/cv` viewer and role-tailored PDF downloads."""

from __future__ import annotations

from typing import Any

import reflex as rx
from reflex_pdfslick import commands as pdf_cmd

from ..cv_builder import cv_filename, cv_static_url
from ..cv_profiles import CV_PROFILE_MAP, CV_PROFILE_SLUGS

DEFAULT_CV_ROLE = CV_PROFILE_SLUGS[0]  # "forward-deployed-engineer"


class CVState(rx.State):
    """Holds the selected CV role, preview mode, and PDFSlick viewer controls."""

    role: str = DEFAULT_CV_ROLE
    view_mode: str = "pdf"  # "pdf" | "web"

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
    def pdf_url_en(self) -> str:
        return cv_static_url(self.role, "en")

    @rx.var
    def pdf_url_es(self) -> str:
        return cv_static_url(self.role, "es")

    @rx.var
    def pdf_filename_en(self) -> str:
        return cv_filename(self.role, "en")

    @rx.var
    def pdf_filename_es(self) -> str:
        return cv_filename(self.role, "es")
