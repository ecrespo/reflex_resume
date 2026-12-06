"""On-demand dynamic CV PDF endpoint (`GET /api/cv.pdf`) mounted on Reflex's Starlette API.

Compiles role- and section-customized PDFs in memory via Typst (LRU-cached in
`web.cv_builder.render_cv_pdf`) with strict input validation.
"""

from __future__ import annotations

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.routing import Route

from .cv_builder import cv_filename, render_cv_pdf


async def cv_pdf_endpoint(request: Request) -> Response:
    """Serve a dynamically compiled CV PDF for `?role=...&lang=...&sections=...`."""
    role = request.query_params.get("role", "general").strip()
    lang = request.query_params.get("lang", "en").strip().lower()
    sections = request.query_params.get("sections")
    download = request.query_params.get("download", "").lower() in ("1", "true", "yes")

    try:
        pdf_bytes = render_cv_pdf(role, lang=lang, sections=sections)
        filename = cv_filename(role, lang)
    except ValueError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)

    disposition = "attachment" if download else "inline"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'{disposition}; filename="{filename}"',
            "Cache-Control": "public, max-age=3600",
        },
    )


def create_cv_api() -> Starlette:
    """Starlette sub-app mounted via `app.api_transformer` in `web/web.py`."""
    return Starlette(
        routes=[
            Route("/api/cv.pdf", cv_pdf_endpoint, methods=["GET"]),
        ]
    )
