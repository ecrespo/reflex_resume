"""Convert local PPTX and ODP slide decks into Silverpoint-ready Marp Markdown.

Reads OpenXML (`.pptx`) and OpenDocument Presentation (`.odp`) archives using
only the Python standard library and emits clean Marp Markdown slides compatible
with `reflex_silverpoint_react.sp_deck` (`@silverpoint/marp`).
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET  # nosec B405 - offline CLI on local author decks
import zipfile
from pathlib import Path

_MAX_SLIDES = 250
_MAX_BYTES = 512 * 1024
_BULLET_PREFIX = re.compile(r"^[●•▪◦‣–—\-\*\u2022\u25cf\u25aa]+\s*")
_SLIDE_NUM_ONLY = re.compile(r"^\d{1,3}$")


def _clean_line(text: str) -> str:
    """Normalize whitespace and escape raw angle brackets for Marpit safety."""
    line = re.sub(r"\s+", " ", text).strip()
    if not line:
        return ""
    # Marpit ignores raw HTML; escaping angle brackets preserves literal text safely.
    return line.replace("<", "&lt;").replace(">", "&gt;")


def _normalize_slide_lines(raw_lines: list[str]) -> tuple[str, list[str]]:
    """Split a slide's extracted text lines into (heading, body_lines)."""
    cleaned: list[str] = []
    for raw in raw_lines:
        line = _clean_line(raw)
        if not line or _SLIDE_NUM_ONLY.match(line):
            continue
        # Strip pure bullet glyph lines
        stripped = _BULLET_PREFIX.sub("", line).strip()
        if not stripped:
            continue
        # Avoid consecutive duplicates produced by overlapping text boxes
        if cleaned and cleaned[-1] == stripped:
            continue
        cleaned.append(stripped)

    if not cleaned:
        return ("", [])
    return (cleaned[0], cleaned[1:])


def _extract_pptx_slides(path: Path) -> list[tuple[str, list[str]]]:
    """Extract ordered (title, body_lines) tuples from a .pptx archive."""
    slides: list[tuple[str, list[str]]] = []
    with zipfile.ZipFile(path) as zf:
        slide_names = sorted(
            (n for n in zf.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)),
            key=lambda s: int(re.search(r"(\d+)", s).group(1)),  # type: ignore[union-attr]
        )
        for sn in slide_names:
            root = ET.fromstring(zf.read(sn))  # nosec B314 - local author deck
            paragraphs: list[str] = []
            for p_el in root.iter():
                if not p_el.tag.endswith("}p"):
                    continue
                runs = [t_el.text for t_el in p_el.iter() if t_el.tag.endswith("}t") and t_el.text]
                para = " ".join(r.strip() for r in runs if r.strip())
                if para:
                    paragraphs.append(para)
            title, body = _normalize_slide_lines(paragraphs)
            if title or body:
                slides.append((title, body))
    return slides


def _extract_odp_slides(path: Path) -> list[tuple[str, list[str]]]:
    """Extract ordered (title, body_lines) tuples from a .odp archive."""
    slides: list[tuple[str, list[str]]] = []
    with zipfile.ZipFile(path) as zf:
        if "content.xml" not in zf.namelist():
            return slides
        root = ET.fromstring(zf.read("content.xml"))  # nosec B314 - local author deck
        for page in root.iter():
            if not page.tag.endswith("}page"):
                continue
            paragraphs: list[str] = []
            for el in page.iter():
                if el.tag.endswith("}p") or el.tag.endswith("}h"):
                    para = " ".join(t.strip() for t in el.itertext() if t.strip())
                    if para:
                        paragraphs.append(para)
            title, body = _normalize_slide_lines(paragraphs)
            if title or body:
                slides.append((title, body))
    return slides


def _yaml_escape(value: str) -> str:
    """Keep YAML front matter valid when footer text contains colons or quotes."""
    if any(ch in value for ch in (":", "#", '"', "'", "{", "}", "[", "]")):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def render_marp_deck(
    slides: list[tuple[str, list[str]]],
    *,
    footer: str,
    max_body_items: int = 10,
) -> str:
    """Render `(title, body_lines)` tuples into Silverpoint Marp Markdown."""
    safe_slides = slides[:_MAX_SLIDES]
    front_matter = f"---\npaginate: true\nfooter: {_yaml_escape(footer)}\n---\n"
    blocks: list[str] = []

    for idx, (raw_title, raw_body) in enumerate(safe_slides):
        title = _clean_line(raw_title)
        body = [_clean_line(b) for b in raw_body if _clean_line(b)]
        if not title and not body:
            continue

        if idx == 0:
            lines = ["<!-- _class: lead -->", ""]
            if title:
                lines.append(f"# {title}")
            if body:
                lines.append("")
                for sub in body[:6]:
                    lines.append(sub)
            blocks.append("\n".join(lines))
        else:
            lines = []
            if title:
                lines.append(f"## {title}")
            if body:
                lines.append("")
                for item in body[:max_body_items]:
                    lines.append(f"- {item}")
                if len(body) > max_body_items:
                    extra_note = " | ".join(body[max_body_items:]).replace("-->", "- ->")
                    lines.append("")
                    lines.append(f"<!-- {extra_note} -->")
            blocks.append("\n".join(lines))

    deck = front_matter + "\n" + "\n\n---\n\n".join(blocks) + "\n"
    encoded = deck.encode("utf-8")
    if len(encoded) > _MAX_BYTES:
        deck = encoded[: _MAX_BYTES - 16].decode("utf-8", errors="ignore").rstrip() + "\n"
    return deck


def convert_pptx_to_marp(path: Path, *, footer: str) -> str:
    """Convert a `.pptx` file into Silverpoint Marp Markdown."""
    slides = _extract_pptx_slides(path)
    return render_marp_deck(slides, footer=footer)


def convert_odp_to_marp(path: Path, *, footer: str) -> str:
    """Convert a `.odp` file into Silverpoint Marp Markdown."""
    slides = _extract_odp_slides(path)
    return render_marp_deck(slides, footer=footer)
