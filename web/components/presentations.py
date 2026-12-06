"""Interactive Presentations section (`/presentations`, `/es/presentations`).

Combines three native viewers on a single active stage:
- Silverpoint Marp decks (`sp_deck` / `@silverpoint/marp`)
- PDF slide decks (`reflex-pdfslick`)
- YouTube & local MP4 videos (`reflex-react-player`)

Below the stage sits a filterable bilingual catalog grid spanning 2006–2026.
"""

from __future__ import annotations

import reflex as rx
import reflex_google_analytics_reactjs as rga
from reflex_pdfslick import pdf_slick
from reflex_react_player import react_player
from reflex_silverpoint_react import sp_button, sp_card, sp_deck, sp_segmented, sp_tag, ui_item

from ..i18n import pick, t
from ..presentations_data import ALL_TAGS, PRESENTATIONS, Presentation, catalog_counts
from ..states.presentations_state import PresentationsState as S

_LINK = "text-[#2F6F86] hover:text-[#1F3D36] hover:underline"
_KIND_LABELS: dict[str, dict[str, str]] = {
    "marp": {"en": "Marp", "es": "Marp"},
    "pdf": {"en": "PDF", "es": "PDF"},
    "video": {"en": "Video", "es": "Video"},
}


def _pdf_toolbar(lang: str) -> rx.Component:
    pdf_url = S.active_pdf_url_es if lang == "es" else S.active_pdf_url_en
    return rx.el.div(
        rx.el.div(
            sp_button(
                t(lang, "Prev", "Anterior"),
                size="sm",
                on_click=S.pdf_prev_page,
                label=t(lang, "Previous slide", "Diapositiva anterior"),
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
                label=t(lang, "Next slide", "Siguiente diapositiva"),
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
                t(lang, "Fit slide", "Ajustar lámina"),
                size="sm",
                on_click=S.pdf_fit_slide,
                label=t(lang, "Fit slide in viewport", "Ajustar diapositiva"),
            ),
            sp_button(
                t(lang, "Fit width", "Ajustar ancho"),
                size="sm",
                on_click=S.pdf_fit_width,
                label=t(lang, "Fit slide width", "Ajustar al ancho"),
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
                label=t(lang, "Toggle slide thumbnails", "Mostrar u ocultar miniaturas"),
            ),
            sp_button(
                t(lang, "Download PDF", "Descargar PDF"),
                size="sm",
                on_click=[
                    rga.event(
                        "presentation_download",
                        {
                            "slug": S.selected_slug,
                            "lang": lang,
                            "file_name": S.active_pdf_filename,
                        },
                    ),
                    rx.download(url=pdf_url, filename=S.active_pdf_filename),
                ],
                label=t(lang, "Download slide deck PDF", "Descargar presentación en PDF"),
            ),
            class_name="flex flex-wrap items-center gap-1.5",
        ),
        class_name=(
            "flex flex-wrap items-center justify-between gap-2 px-3 py-2 "
            "bg-[#DFF1EC] border border-[#5C7B71]/40 rounded-t-lg"
        ),
    )


def _pdf_stage(lang: str) -> rx.Component:
    pdf_url = S.active_pdf_url_es if lang == "es" else S.active_pdf_url_en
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
                key=S.active_media_id,
                scale_value="page-fit",
                show_thumbnails=S.pdf_show_thumbnails,
                command=S.pdf_command,
                on_document_load=S.on_pdf_load,
                on_page_change=S.on_pdf_page_change,
                on_error=S.on_pdf_error,
            ),
            class_name=(
                "relative w-full h-[540px] md:h-[680px] "
                "border-x border-b border-[#5C7B71]/40 rounded-b-lg overflow-hidden bg-[#FBF8EF]"
            ),
            id="presentations-pdf-viewer",
        ),
        class_name="w-full",
    )


def _marp_stage(lang: str) -> rx.Component:
    markdown = S.active_marp_es if lang == "es" else S.active_marp_en
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                t(lang, "Slide ", "Diapositiva "),
                S.deck_page,
                " / ",
                S.deck_total,
                class_name="text-sm font-medium text-[#1F3D36] tabular-nums",
            ),
            rx.el.div(
                rx.el.span(
                    t(
                        lang,
                        "Keys: ←/→ navigate · o overview · f fullscreen · n notes",
                        "Teclas: ←/→ navegar · o vista general · f pantalla completa · n notas",
                    ),
                    class_name="hidden md:inline text-xs text-[#3E6A5E]",
                ),
                sp_button(
                    rx.cond(
                        S.deck_show_notes,
                        t(lang, "Hide notes", "Ocultar notas"),
                        t(lang, "Presenter notes", "Notas del presentador"),
                    ),
                    size="sm",
                    on_click=S.toggle_deck_notes,
                    label=t(lang, "Toggle presenter notes", "Mostrar u ocultar notas"),
                ),
                class_name="flex items-center gap-3",
            ),
            class_name=(
                "flex flex-wrap items-center justify-between gap-2 px-3 py-2 "
                "bg-[#DFF1EC] border border-[#5C7B71]/40 rounded-t-lg"
            ),
        ),
        rx.el.div(
            sp_deck(
                markdown,
                key=S.active_media_id,
                default_page=1,
                size="16:9",
                show_controls=True,
                show_notes=S.deck_show_notes,
                keyboard=True,
                swipe=True,
                hash=False,
                interactive=True,
                on_ready=S.on_deck_ready,
                on_page_change=S.on_deck_page_change,
            ),
            class_name=(
                "w-full p-2 md:p-4 border-x border-b border-[#5C7B71]/40 rounded-b-lg bg-[#FBF8EF]"
            ),
            id="presentations-marp-viewer",
        ),
        class_name="w-full",
    )


def _video_stage(lang: str) -> rx.Component:
    video_src = S.active_video_src_es if lang == "es" else S.active_video_src_en
    video_poster = S.active_video_poster_es if lang == "es" else S.active_video_poster_en
    return rx.el.div(
        rx.cond(
            S.video_error != "",
            rx.el.div(
                rx.el.span(
                    t(
                        lang,
                        "Unable to embed video directly: ",
                        "No se pudo incrustar el video directamente: ",
                    ),
                    S.video_error,
                    class_name="text-sm text-amber-900",
                ),
                rx.el.a(
                    t(lang, "Open video directly ↗", "Abrir video directamente ↗"),
                    href=video_src,
                    target="_blank",
                    rel="noopener noreferrer",
                    class_name=_LINK + " text-sm font-medium ml-2",
                ),
                class_name=(
                    "flex flex-wrap items-center justify-between gap-2 px-3 py-2 mb-2 "
                    "bg-amber-50 border border-amber-300 rounded"
                ),
            ),
            rx.fragment(),
        ),
        rx.el.div(
            react_player(
                id="presentations-video-player",
                key=S.active_media_id,
                src=video_src,
                controls=True,
                plays_inline=True,
                light=video_poster,
                width="100%",
                height="100%",
                on_error=S.on_video_error,
            ),
            class_name=(
                "relative w-full aspect-video rounded-lg overflow-hidden "
                "border border-[#5C7B71]/40 bg-[#1F3D36]"
            ),
            id="presentations-video-viewer",
        ),
        class_name="w-full",
    )


def _stage_header(lang: str) -> rx.Component:
    title = S.active_title_es if lang == "es" else S.active_title_en
    summary = S.active_summary_es if lang == "es" else S.active_summary_en
    venue = S.active_venue_es if lang == "es" else S.active_venue_en
    media_options = S.active_media_options_es if lang == "es" else S.active_media_options_en
    blog_prefix = "/es/blog/" if lang == "es" else "/blog/"

    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    S.active_date,
                    class_name="text-xs font-semibold uppercase tracking-wider text-[#2F6F86] tabular-nums",
                ),
                rx.el.span(" · ", class_name="text-[#5C7B71]/70 mx-1"),
                rx.el.span(venue, class_name="text-xs font-medium text-[#3E6A5E]"),
                class_name="flex flex-wrap items-center mb-1",
            ),
            rx.el.h2(
                title,
                class_name="text-2xl md:text-3xl font-bold text-[#1F3D36] leading-tight",
            ),
            rx.el.p(
                summary,
                class_name="text-base text-[#3E6A5E] mt-1.5 max-w-3xl",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.el.div(
            rx.cond(
                S.active_media_count > 1,
                rx.el.div(
                    sp_segmented(
                        items=media_options,
                        value=S.active_media_index_str,
                        on_change=S.select_media_index_str,
                        label=t(lang, "Presentation media format", "Formato de la presentación"),
                    ),
                    class_name="max-w-full overflow-x-auto no-scrollbar [&_*]:whitespace-nowrap",
                ),
                rx.fragment(),
            ),
            rx.el.div(
                rx.cond(
                    S.active_blog_slug != "",
                    rx.el.a(
                        t(lang, "Read blog post →", "Leer artículo →"),
                        href=blog_prefix + S.active_blog_slug,
                        class_name=_LINK + " text-sm font-medium whitespace-nowrap",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    S.active_repo_url != "",
                    rx.el.a(
                        t(lang, "Repository ↗", "Repositorio ↗"),
                        href=S.active_repo_url,
                        target="_blank",
                        rel="noopener noreferrer",
                        class_name=_LINK + " text-sm font-medium whitespace-nowrap",
                    ),
                    rx.fragment(),
                ),
                class_name="flex flex-wrap items-center gap-3",
            ),
            class_name="flex flex-col items-start md:items-end gap-2 flex-shrink-0",
        ),
        class_name="flex flex-col md:flex-row md:items-start justify-between gap-4 mb-4",
    )


def _active_stage(lang: str) -> rx.Component:
    return sp_card(
        rx.el.div(
            _stage_header(lang),
            rx.match(
                S.active_media_kind,
                ("marp", _marp_stage(lang)),
                ("pdf", _pdf_stage(lang)),
                ("video", _video_stage(lang)),
                _marp_stage(lang),
            ),
            class_name="w-full",
        ),
        id="presentations-stage",
        class_name="mb-10 scroll-mt-20",
    )


def _filter_bar(lang: str) -> rx.Component:
    counts = catalog_counts()
    format_items = [
        ui_item("all", f"{t(lang, 'All', 'Todas')} ({counts['all']})"),
        ui_item("marp", f"Marp ({counts['marp']})"),
        ui_item("pdf", f"PDF ({counts['pdf']})"),
        ui_item("video", f"{t(lang, 'Video', 'Video')} ({counts['video']})"),
    ]
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                sp_segmented(
                    items=format_items,
                    value=S.format_filter,
                    on_change=S.set_format_filter,
                    label=t(
                        lang, "Filter presentations by format", "Filtrar presentaciones por formato"
                    ),
                ),
                class_name="max-w-full overflow-x-auto no-scrollbar [&_*]:whitespace-nowrap",
            ),
            rx.el.span(
                S.filtered_count,
                " ",
                t(lang, "presentations shown", "presentaciones visibles"),
                class_name="text-sm text-[#3E6A5E] tabular-nums",
            ),
            class_name="flex flex-wrap items-center justify-between gap-3 mb-3",
        ),
        rx.el.div(
            *[
                rx.el.button(
                    tag,
                    type="button",
                    on_click=S.toggle_tag(tag),
                    class_name=rx.cond(
                        S.tag_filter == tag,
                        (
                            "px-2.5 py-1 text-xs font-semibold rounded border "
                            "bg-[#1F3D36] text-[#FBF8EF] border-[#1F3D36] transition-colors cursor-pointer"
                        ),
                        (
                            "px-2.5 py-1 text-xs font-medium rounded border "
                            "bg-[#FBF8EF] text-[#1F3D36] border-[#5C7B71]/50 "
                            "hover:bg-[#DFF1EC] transition-colors cursor-pointer"
                        ),
                    ),
                )
                for tag in ALL_TAGS
            ],
            rx.cond(
                (S.format_filter != "all") | (S.tag_filter != ""),
                rx.el.button(
                    t(lang, "Clear filters", "Limpiar filtros"),
                    type="button",
                    on_click=S.clear_filters,
                    class_name="px-2.5 py-1 text-xs font-medium text-[#2F6F86] hover:underline cursor-pointer",
                ),
                rx.fragment(),
            ),
            class_name="flex flex-wrap items-center gap-1.5",
        ),
        class_name="mb-6",
    )


def _format_badges(pres: Presentation, lang: str) -> rx.Component:
    seen: list[str] = []
    for asset in pres.media:
        if asset.kind not in seen:
            seen.append(asset.kind)
    return rx.el.div(
        *[
            sp_tag(
                _KIND_LABELS[kind][lang],
                size="sm",
            )
            for kind in seen
        ],
        class_name="flex flex-wrap gap-1.5",
    )


def _presentation_card(pres: Presentation, lang: str) -> rx.Component:
    primary_kind = pres.media[0].kind
    is_selected = S.selected_slug == pres.slug
    visible = S.filtered_slugs.contains(pres.slug)

    return rx.cond(
        visible,
        rx.el.article(
            rx.el.button(
                rx.el.div(
                    rx.el.span(
                        pres.date,
                        class_name="text-xs font-semibold text-[#2F6F86] tabular-nums",
                    ),
                    _format_badges(pres, lang),
                    class_name="flex items-center justify-between gap-2 w-full mb-2",
                ),
                rx.el.h3(
                    pick(pres.title, lang),
                    class_name="text-lg font-bold text-[#1F3D36] text-left leading-snug mb-1.5",
                ),
                rx.el.p(
                    pick(pres.venue, lang),
                    class_name="text-xs font-medium text-[#2F6F86] text-left mb-2",
                ),
                rx.el.p(
                    pick(pres.summary, lang),
                    class_name="text-sm text-[#3E6A5E] text-left line-clamp-3 mb-3 flex-1",
                ),
                rx.el.div(
                    *[
                        rx.el.span(
                            tag,
                            class_name=(
                                "text-[11px] px-1.5 py-0.5 rounded bg-[#DFF1EC]/80 "
                                "text-[#1F3D36] border border-[#5C7B71]/25"
                            ),
                        )
                        for tag in pres.tags[:4]
                    ],
                    class_name="flex flex-wrap gap-1 mt-auto w-full",
                ),
                type="button",
                on_click=[
                    S.select_presentation(pres.slug),
                    rga.event(
                        "presentation_view",
                        {"slug": pres.slug, "kind": primary_kind, "lang": lang},
                    ),
                    rx.call_script(
                        "document.getElementById('presentations-stage')"
                        "?.scrollIntoView({behavior: 'smooth', block: 'start'})"
                    ),
                ],
                class_name=rx.cond(
                    is_selected,
                    (
                        "flex flex-col items-start w-full h-full p-4 rounded-lg border-2 "
                        "border-[#2F6F86] bg-[#DFF1EC]/65 shadow-sm transition-all cursor-pointer"
                    ),
                    (
                        "flex flex-col items-start w-full h-full p-4 rounded-lg border "
                        "border-[#5C7B71]/45 bg-[#FBF8EF] hover:border-[#2F6F86] "
                        "hover:bg-[#DFF1EC]/35 transition-all cursor-pointer"
                    ),
                ),
                data_presentation_slug=pres.slug,
            ),
            class_name="h-full",
        ),
        rx.fragment(),
    )


def presentations_section(lang: str = "en") -> rx.Component:
    """Full bilingual presentations page body: header, interactive stage, filters, catalog."""
    return rx.el.section(
        rx.el.header(
            rx.el.h1(
                t(lang, "Presentations & Talks", "Presentaciones y Charlas"),
                class_name="text-4xl font-bold text-[#1F3D36] mb-2",
            ),
            rx.el.p(
                t(
                    lang,
                    "20 years of technical talks, workshops, Marp decks with live charts, "
                    "PDF slides, and video demos (2006–2026).",
                    "20 años de charlas técnicas, talleres, presentaciones Marp con gráficos "
                    "vivos, diapositivas en PDF y demos en video (2006–2026).",
                ),
                class_name="text-base text-[#3E6A5E] mb-6 max-w-3xl",
            ),
        ),
        _active_stage(lang),
        rx.el.div(
            rx.el.h2(
                t(lang, "Catalog", "Catálogo"),
                class_name="text-2xl font-bold text-[#1F3D36] mb-4",
            ),
            _filter_bar(lang),
            rx.cond(
                S.filtered_count > 0,
                rx.el.div(
                    *[_presentation_card(pres, lang) for pres in PRESENTATIONS],
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4",
                    id="presentations-grid",
                ),
                rx.el.p(
                    t(
                        lang,
                        "No presentations match the selected filters.",
                        "Ninguna presentación coincide con los filtros seleccionados.",
                    ),
                    class_name="text-sm text-[#3E6A5E] italic py-6",
                ),
            ),
        ),
        class_name="w-full",
    )
