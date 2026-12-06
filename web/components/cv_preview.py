"""Interactive role-tailored CV viewer (`/cv`, `/es/cv`) and `/resume` download bar.

Uses `reflex-pdfslick` (PDF.js + Zustand) to render the Typst-compiled PDFs
directly in the browser alongside a structured HTML/ATS preview and 1-click
downloads per role.
"""

from __future__ import annotations

import reflex as rx
import reflex_google_analytics_reactjs as rga
from reflex_pdfslick import pdf_slick
from reflex_silverpoint_react import (
    sp_button,
    sp_card,
    sp_segmented,
    sp_select,
    sp_statistic,
    sp_tag,
    ui_item,
)

from ..cv_builder import build_cv, cv_filename, cv_static_url
from ..cv_profiles import CV_PROFILES, OPTIONAL_SECTIONS, SECTION_LABELS
from ..i18n import localize, pick, t
from ..states.cv_state import CVState as S

_LINK = "text-[#2F6F86] hover:text-[#1F3D36] hover:underline"


def _role_items(lang: str) -> list[dict[str, str]]:
    return [{"key": cfg["slug"], "label": pick(cfg["short_label"], lang)} for cfg in CV_PROFILES]


def cv_download_strip(lang: str = "en") -> rx.Component:
    """Compact role-tailored CV download bar shown at the top of `/resume`."""
    return sp_card(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    t(
                        lang,
                        "Every PDF is generated from this site's data and tailored to the "
                        "engineering roles evidenced in Dev Dashboard Stats.",
                        "Cada PDF se genera desde los datos de este sitio y se adapta a los "
                        "roles de ingeniería respaldados por Estadísticas de desarrollo.",
                    ),
                    class_name="text-sm text-[#3E6A5E] mb-3",
                ),
                rx.el.div(
                    *[
                        sp_button(
                            pick(cfg["short_label"], lang),
                            size="sm",
                            on_click=[
                                rga.event(
                                    "resume_download",
                                    {
                                        "role": cfg["slug"],
                                        "lang": lang,
                                        "file_name": cv_filename(cfg["slug"], lang),
                                    },
                                ),
                                rx.download(
                                    url=cv_static_url(cfg["slug"], lang),
                                    filename=cv_filename(cfg["slug"], lang),
                                ),
                            ],
                        )
                        for cfg in CV_PROFILES
                    ],
                    class_name="flex flex-wrap gap-2",
                ),
            ),
            rx.el.div(
                sp_button(
                    t(lang, "Open interactive PDF viewer →", "Abrir visor PDF interactivo →"),
                    href=localize("/cv", lang),
                    size="sm",
                    label=t(
                        lang,
                        "Open the interactive role-tailored CV viewer",
                        "Abrir el visor interactivo de CV por rol",
                    ),
                ),
                class_name="mt-4 pt-3 border-t border-[#5C7B71]/25 flex justify-end",
            ),
        ),
        title=t(lang, "Download CV by role (PDF)", "Descargar CV por rol (PDF)"),
        heading_level=2,
        id="download-cv",
        class_name="mb-10 scroll-mt-24 no-print",
    )


def _pdf_toolbar(lang: str) -> rx.Component:
    """Compact PDFSlick navigation and zoom toolbar."""
    download_url = S.pdf_download_url_es if lang == "es" else S.pdf_download_url_en
    pdf_name = S.pdf_filename_es if lang == "es" else S.pdf_filename_en
    return rx.el.div(
        rx.el.div(
            sp_button(
                t(lang, "Prev", "Anterior"),
                size="sm",
                on_click=S.pdf_prev_page,
                label=t(lang, "Previous page", "Página anterior"),
            ),
            rx.el.span(
                S.pdf_page,
                " / ",
                S.pdf_num_pages,
                class_name="text-sm font-medium text-[#1F3D36] px-2 tabular-nums",
            ),
            sp_button(
                t(lang, "Next", "Siguiente"),
                size="sm",
                on_click=S.pdf_next_page,
                label=t(lang, "Next page", "Página siguiente"),
            ),
            class_name="flex items-center gap-1.5",
        ),
        rx.el.div(
            sp_button(
                "−",
                size="sm",
                on_click=S.pdf_zoom_out,
                label=t(lang, "Zoom out", "Alejar"),
            ),
            sp_button(
                t(lang, "Fit width", "Ajustar ancho"),
                size="sm",
                on_click=S.pdf_fit_width,
                label=t(lang, "Fit page width", "Ajustar al ancho"),
            ),
            sp_button(
                "+",
                size="sm",
                on_click=S.pdf_zoom_in,
                label=t(lang, "Zoom in", "Acercar"),
            ),
            sp_button(
                t(lang, "Thumbnails", "Miniaturas"),
                size="sm",
                on_click=S.toggle_thumbnails,
                label=t(lang, "Toggle page thumbnails", "Mostrar u ocultar miniaturas"),
            ),
            sp_button(
                t(lang, "Print", "Imprimir"),
                size="sm",
                on_click=S.pdf_print,
                label=t(lang, "Print PDF", "Imprimir PDF"),
            ),
            sp_button(
                t(lang, "Download PDF", "Descargar PDF"),
                size="sm",
                on_click=[
                    rga.event(
                        "resume_download",
                        {"role": S.role, "lang": lang, "file_name": pdf_name},
                    ),
                    rx.download(url=download_url, filename=pdf_name),
                ],
                label=t(lang, "Download current CV as PDF", "Descargar el CV actual en PDF"),
            ),
            class_name="flex flex-wrap items-center gap-1.5",
        ),
        class_name=(
            "flex flex-wrap items-center justify-between gap-2 px-3 py-2 "
            "bg-[#DFF1EC] border border-[#5C7B71]/40 rounded-t-lg no-print"
        ),
    )


def _pdf_viewer(lang: str) -> rx.Component:
    """Interactive PDF.js viewer powered by `reflex-pdfslick`."""
    pdf_url = S.pdf_url_es if lang == "es" else S.pdf_url_en
    return rx.el.div(
        _pdf_toolbar(lang),
        rx.cond(
            S.pdf_error != "",
            rx.el.p(
                S.pdf_error,
                class_name="text-sm text-red-700 bg-red-50 border border-red-200 px-3 py-2",
            ),
            rx.fragment(),
        ),
        rx.el.div(
            pdf_slick(
                url=pdf_url,
                key=pdf_url,
                scale_value="page-width",
                show_thumbnails=S.pdf_show_thumbnails,
                command=S.pdf_command,
                on_document_load=S.on_pdf_load,
                on_page_change=S.on_pdf_page_change,
                on_error=S.on_pdf_error,
            ),
            class_name=(
                "relative w-full h-[780px] md:h-[940px] "
                "border-x border-b border-[#5C7B71]/40 rounded-b-lg overflow-hidden bg-[#FBF8EF]"
            ),
            id="cv-pdf-viewer",
        ),
        class_name="w-full",
    )


def _cv_section_heading(title: str) -> rx.Component:
    return rx.el.h2(
        title,
        class_name=(
            "text-sm font-bold uppercase tracking-wider text-[#1F3D36] "
            "border-b border-[#5C7B71]/50 pb-1 mt-6 mb-3"
        ),
    )


def _web_cv_sheet(role_slug: str, lang: str) -> rx.Component:
    """Static, print-ready HTML rendering of one `(role_slug, lang)` CVDocument."""
    doc = build_cv(role_slug, lang=lang)
    contact = doc.contact
    h = doc.headings
    pkgs = doc.packages_summary

    return rx.el.article(
        # Header
        rx.el.header(
            rx.el.h2(contact["name"], class_name="text-3xl font-bold text-[#1F3D36]"),
            rx.el.p(doc.role_label, class_name="text-lg italic text-[#2F6F86] mt-0.5"),
            rx.el.div(
                rx.el.span(f"{contact['location']} · {contact['work_mode']}"),
                rx.el.span(" | ", class_name="text-[#5C7B71]"),
                rx.el.a(contact["email"], href=f"mailto:{contact['email']}", class_name=_LINK),
                rx.el.span(" | ", class_name="text-[#5C7B71]"),
                rx.el.a("seraph.to", href=contact["website"], target="_blank", class_name=_LINK),
                rx.el.span(" | ", class_name="text-[#5C7B71]"),
                rx.el.a(
                    "github.com/ecrespo", href=contact["github"], target="_blank", class_name=_LINK
                ),
                rx.el.span(" | ", class_name="text-[#5C7B71]"),
                rx.el.a(
                    "linkedin.com/in/ernestocrespo",
                    href=contact["linkedin"],
                    target="_blank",
                    class_name=_LINK,
                ),
                class_name="flex flex-wrap justify-center gap-x-1.5 gap-y-0.5 text-sm text-[#3E6A5E] mt-2",
            ),
            class_name="text-center pb-4 border-b border-[#5C7B71]/40",
        ),
        # Summary
        _cv_section_heading(h["summary"]),
        rx.el.p(doc.summary, class_name="text-[#1F3D36] leading-relaxed"),
        # Evidence strip
        rx.el.div(
            *[sp_statistic(item["label"], item["value"], size="sm") for item in doc.evidence_strip],
            class_name=(
                "grid grid-cols-2 md:grid-cols-4 gap-3 my-4 p-3 "
                "bg-[#DFF1EC]/50 border border-[#5C7B71]/35 rounded"
            ),
        ),
        # Skills
        _cv_section_heading(h["skills"]),
        rx.el.div(
            *[
                rx.el.p(
                    rx.el.strong(f"{row['category']}: ", class_name="text-[#1F3D36]"),
                    row["items"],
                    class_name="text-sm text-gray-800 mb-1",
                )
                for row in doc.skills
            ],
            rx.el.p(
                rx.el.strong(
                    t(
                        lang,
                        "Most active stack (past 12 months): ",
                        "Stack más activo (últimos 12 meses): ",
                    )
                ),
                ", ".join(doc.active_stack),
                class_name="text-xs text-[#3E6A5E] mt-2",
            ),
        ),
        # Experience
        _cv_section_heading(h["experience"]),
        *[
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        rx.el.strong(exp["title"], class_name="text-[#1F3D36]"),
                        f" — {exp['company']}",
                        class_name="text-base",
                    ),
                    rx.el.span(
                        exp["period"], class_name="text-sm text-[#3E6A5E] whitespace-nowrap"
                    ),
                    class_name="flex flex-wrap justify-between gap-2 items-baseline",
                ),
                rx.el.ul(
                    *[
                        rx.el.li(b, class_name="text-sm text-gray-800")
                        for b in exp["responsibilities"]
                    ],
                    class_name="list-disc ml-5 mt-1 space-y-0.5",
                ),
                rx.el.p(
                    rx.el.strong("Stack: "),
                    exp["tech_stack"],
                    class_name="text-xs text-[#3E6A5E] mt-1",
                )
                if exp["tech_stack"]
                else rx.fragment(),
                class_name="mb-4",
            )
            for exp in doc.experience
        ],
        rx.el.p(doc.early_experience_note, class_name="text-xs italic text-[#3E6A5E] mt-1"),
        # Projects
        _cv_section_heading(h["projects"]),
        *[
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.a(
                            proj["name"],
                            href=proj["url"],
                            target="_blank",
                            class_name=f"font-semibold {_LINK}",
                        ),
                        rx.el.div(
                            *[sp_tag(tag, tone=1, size="sm") for tag in proj["tags"]],
                            class_name="inline-flex flex-wrap gap-1 ml-2",
                        ),
                        class_name="flex flex-wrap items-center gap-y-1",
                    ),
                    rx.el.span(
                        proj["metrics"], class_name="text-xs text-[#3E6A5E] whitespace-nowrap"
                    ),
                    class_name="flex flex-wrap justify-between gap-2 items-baseline",
                ),
                rx.el.p(proj["description"], class_name="text-sm text-gray-800 mt-0.5"),
                class_name="mb-3",
            )
            for proj in doc.projects
        ],
        # Packages
        _cv_section_heading(
            f"{h['packages']} ({pkgs['total']}: {pkgs['pypi']} PyPI · {pkgs['npm']} npm · {pkgs['github']} GitHub)"
        ),
        rx.el.ul(
            *[
                rx.el.li(
                    rx.el.a(
                        pkg["name"],
                        href=pkg["url"],
                        target="_blank",
                        class_name=f"font-semibold {_LINK}",
                    ),
                    rx.el.span(
                        f" ({pkg['registry']} v{pkg['version']}): ",
                        class_name="text-xs text-[#3E6A5E]",
                    ),
                    pkg["summary"],
                    class_name="text-sm text-gray-800",
                )
                for pkg in pkgs["items"]
            ],
            class_name="list-disc ml-5 space-y-1",
        ),
        # Certifications
        _cv_section_heading(h["certifications"]),
        rx.el.ul(
            *[
                rx.el.li(
                    rx.el.span(
                        f"{cert['year']}-{cert['month']:02d} ",
                        class_name="text-xs text-[#3E6A5E] tabular-nums mr-1",
                    ),
                    rx.el.strong(cert["headline"], class_name="text-[#1F3D36]"),
                    class_name="text-sm",
                )
                for cert in doc.certifications
            ],
            class_name="list-disc ml-5 space-y-0.5",
        ),
        # Education & Languages
        _cv_section_heading(h["education"]),
        rx.el.div(
            rx.el.p(
                rx.el.strong(doc.education["degree"], class_name="text-[#1F3D36]"),
                f" — {doc.education['university']}",
                class_name="text-sm",
            ),
            rx.el.span(doc.education["year"], class_name="text-sm text-[#3E6A5E]"),
            class_name="flex justify-between items-baseline",
        ),
        rx.el.p(
            rx.el.strong(t(lang, "Languages: ", "Idiomas: ")),
            " · ".join(f"{item['name']} ({item['level']})" for item in contact["languages"]),
            "  |  ",
            rx.el.strong(t(lang, "Practices: ", "Metodologías: ")),
            ", ".join(contact["methodologies"]),
            class_name="text-xs text-[#3E6A5E] mt-1",
        ),
        class_name=(
            "cv-sheet bg-[#FBF8EF] border border-[#5C7B71]/40 rounded-lg p-6 md:p-10 shadow-sm"
        ),
    )


def _web_preview(lang: str) -> rx.Component:
    """Switch among the 6 statically rendered bilingual CV sheets."""
    cases = [(cfg["slug"], _web_cv_sheet(cfg["slug"], lang)) for cfg in CV_PROFILES]
    return rx.el.div(
        rx.el.div(
            sp_button(
                t(lang, "Print web view", "Imprimir vista web"),
                size="sm",
                on_click=rx.call_script("window.print()"),
                label=t(lang, "Print this CV view", "Imprimir esta vista del CV"),
            ),
            class_name="flex justify-end mb-3 no-print",
        ),
        rx.match(S.role, *cases, _web_cv_sheet("general", lang)),
        id="cv-web-preview",
    )


def _section_customizer(lang: str) -> rx.Component:
    """Toggle CV sections on/off; default sections use static CDN PDFs, custom sets hit `/api/cv.pdf`."""
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                t(lang, "Sections:", "Secciones:"),
                class_name="text-xs font-semibold uppercase tracking-wide text-[#3E6A5E]",
            ),
            rx.cond(
                S.is_custom_sections,
                rx.el.span(
                    t(lang, "Dynamic PDF (custom)", "PDF dinámico (personalizado)"),
                    class_name="text-xs italic text-[#2F6F86]",
                ),
                rx.el.span(
                    t(lang, "Standard ATS preset", "Preajuste ATS estándar"),
                    class_name="text-xs text-[#5C7B71]",
                ),
            ),
            rx.cond(
                S.is_custom_sections,
                sp_button(
                    t(lang, "Reset sections", "Restablecer secciones"),
                    size="sm",
                    on_click=S.reset_sections,
                    label=t(lang, "Reset CV sections to defaults", "Restablecer secciones del CV"),
                ),
                rx.fragment(),
            ),
            class_name="flex flex-wrap items-center gap-3 mb-2",
        ),
        rx.el.div(
            *[
                rx.el.button(
                    pick(SECTION_LABELS[sec], lang),
                    type="button",
                    on_click=S.toggle_section(sec),
                    data_section=sec,
                    aria_pressed=S.selected_sections.contains(sec),
                    class_name=rx.cond(
                        S.selected_sections.contains(sec),
                        "px-2.5 py-1 text-xs rounded border border-[#1F3D36] bg-[#1F3D36] text-white cursor-pointer transition-colors",
                        "px-2.5 py-1 text-xs rounded border border-[#5C7B71]/50 bg-[#FBF8EF] text-[#3E6A5E] hover:border-[#1F3D36] cursor-pointer transition-colors",
                    ),
                )
                for sec in OPTIONAL_SECTIONS
            ],
            class_name="flex flex-wrap gap-1.5",
        ),
        id="cv-section-customizer",
        class_name="mb-4 p-3 rounded-lg border border-[#5C7B71]/35 bg-[#DFF1EC]/40 no-print",
    )


def cv_page_content(lang: str = "en") -> rx.Component:
    """Main body of `/cv` and `/es/cv`: role selector, section customizer, PDFSlick viewer and web preview."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    t(lang, "Role-Tailored CV", "CV por rol"),
                    class_name="text-3xl font-bold text-[#1F3D36] leading-tight",
                ),
                rx.el.p(
                    t(
                        lang,
                        "Select an engineering profile from Dev Dashboard Stats to view, "
                        "customize and download its ATS-friendly PDF.",
                        "Selecciona un perfil de ingeniería de Estadísticas de desarrollo para "
                        "visualizar, personalizar y descargar su PDF compatible con ATS.",
                    ),
                    class_name="text-sm text-[#3E6A5E] mt-1",
                ),
                class_name="min-w-0 mr-auto",
            ),
            rx.el.div(
                rx.el.div(
                    sp_select(
                        _role_items(lang),
                        value=S.role,
                        on_change=S.set_role,
                        label=t(lang, "Role", "Rol"),
                        width="100%",
                        id="cv-role-select",
                    ),
                    class_name="w-full sm:w-64",
                ),
                rx.el.div(
                    sp_segmented(
                        label=t(lang, "View", "Vista"),
                        name="cv-view-mode",
                        items=[
                            ui_item("pdf", t(lang, "PDF Viewer", "Visor PDF")),
                            ui_item("web", t(lang, "Web Preview", "Vista web")),
                        ],
                        value=S.view_mode,
                        on_change=S.set_view_mode,
                        size="sm",
                    ),
                    class_name="[&_*]:whitespace-nowrap",
                ),
                class_name="flex flex-wrap items-end gap-3",
            ),
            class_name="flex flex-wrap items-end justify-between gap-4 mb-4 no-print",
        ),
        _section_customizer(lang),
        rx.cond(S.view_mode == "pdf", _pdf_viewer(lang), _web_preview(lang)),
        id="cv-page",
        class_name="container mx-auto max-w-5xl",
    )
