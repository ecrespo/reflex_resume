"""Generate static role-tailored CV PDFs into `assets/cv/`.

    uv run python utils/build_cvs.py
    uv run python utils/build_cvs.py --check

Compiles every `(role × lang)` combination (6 roles × 2 languages = 12 PDFs)
into `assets/cv/Ernesto_Crespo_<role>_<lang>.pdf` and refreshes the legacy alias
`assets/Resume_Ernesto_Crespo_software.pdf` from `general` (`en`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from web.cv_builder import cv_filename, render_cv_pdf  # noqa: E402
from web.cv_profiles import CV_PROFILE_SLUGS  # noqa: E402
from web.i18n import LANGS  # noqa: E402

OUT_DIR = ROOT / "assets" / "cv"
LEGACY_PDF = ROOT / "assets" / "Resume_Ernesto_Crespo_software.pdf"
_PDF_PAGE_RE = re.compile(rb"/Type\s*/Page\b")


def count_pdf_pages(pdf_bytes: bytes) -> int:
    """Count pages in a Typst-generated PDF without extra PDF libraries."""
    return len(_PDF_PAGE_RE.findall(pdf_bytes))


def build_all(phone: str | None = None, check_only: bool = False) -> int:
    if not check_only:
        OUT_DIR.mkdir(parents=True, exist_ok=True)

    errors = 0
    for role_slug in CV_PROFILE_SLUGS:
        for lang in LANGS:
            pdf_bytes = render_cv_pdf(role_slug, lang=lang, phone=phone)
            pages = count_pdf_pages(pdf_bytes)
            name = cv_filename(role_slug, lang)
            ok = pdf_bytes.startswith(b"%PDF-") and 1 <= pages <= 2
            status = "OK" if ok else "FAIL"
            print(f"[{status}] {name:48s} {len(pdf_bytes) // 1024:3d} KB  ({pages}p)")
            if not ok:
                errors += 1
                continue
            if not check_only:
                (OUT_DIR / name).write_bytes(pdf_bytes)
                if role_slug == "general" and lang == "en":
                    LEGACY_PDF.write_bytes(pdf_bytes)

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--phone", default=None, help="Optional phone number (else $CV_PHONE)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate all PDFs compile within 2 pages without writing files",
    )
    args = parser.parse_args()
    errors = build_all(phone=args.phone, check_only=args.check)
    if errors:
        raise SystemExit(f"{errors} CV PDF(s) failed validation")


if __name__ == "__main__":
    main()
