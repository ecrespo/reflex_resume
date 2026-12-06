"""TDD tests for converting PPTX and ODP decks into Silverpoint Marp Markdown."""

from __future__ import annotations

import zipfile
from pathlib import Path

from utils.convert_presentations_to_marp import (
    convert_odp_to_marp,
    convert_pptx_to_marp,
    render_marp_deck,
)


def _make_sample_pptx(path: Path) -> None:
    slide1 = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
        ' xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        "<p:cSld><p:spTree>"
        "<p:sp><p:txBody>"
        "<a:p><a:r><a:t>Mi Charla Python</a:t></a:r></a:p>"
        "<a:p><a:r><a:t>Ernesto Crespo · 2026</a:t></a:r></a:p>"
        "</p:txBody></p:sp>"
        "</p:spTree></p:cSld></p:sld>"
    )
    slide2 = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
        ' xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        "<p:cSld><p:spTree>"
        "<p:sp><p:txBody>"
        "<a:p><a:r><a:t>Agenda</a:t></a:r></a:p>"
        "<a:p><a:r><a:t>● Primer punto</a:t></a:r></a:p>"
        "<a:p><a:r><a:t>● Segundo punto</a:t></a:r></a:p>"
        "<a:p><a:r><a:t>2</a:t></a:r></a:p>"
        "</p:txBody></p:sp>"
        "</p:spTree></p:cSld></p:sld>"
    )
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("ppt/slides/slide1.xml", slide1)
        zf.writestr("ppt/slides/slide2.xml", slide2)


def _make_sample_odp(path: Path) -> None:
    content_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"'
        ' xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"'
        ' xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0">'
        "<office:body><office:presentation>"
        '<draw:page draw:name="page1">'
        "<draw:frame><draw:text-box>"
        "<text:p>ZeroMQ y Python</text:p>"
        "<text:p>FUDCon Latam 2012</text:p>"
        "</draw:text-box></draw:frame>"
        "</draw:page>"
        '<draw:page draw:name="page2">'
        "<draw:frame><draw:text-box>"
        "<text:p>Patrones</text:p>"
        "<text:list>"
        "<text:list-item><text:p>Request / Reply</text:p></text:list-item>"
        "<text:list-item><text:p>Pub / Sub</text:p></text:list-item>"
        "</text:list>"
        "</draw:text-box></draw:frame>"
        "</draw:page>"
        "</office:presentation></office:body>"
        "</office:document-content>"
    )
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("content.xml", content_xml)


def test_convert_pptx_to_marp_produces_valid_silverpoint_deck(tmp_path: Path):
    pptx = tmp_path / "demo.pptx"
    _make_sample_pptx(pptx)

    md = convert_pptx_to_marp(pptx, footer="Mi Charla Python · Ernesto Crespo")

    assert md.startswith("---\npaginate: true\n")
    assert "footer: Mi Charla Python · Ernesto Crespo" in md
    assert "<!-- _class: lead -->" in md
    assert "# Mi Charla Python" in md
    assert "## Agenda" in md
    assert "- Primer punto" in md
    assert "- Segundo punto" in md
    # Standalone slide numbers should be dropped
    assert "\n- 2\n" not in md


def test_convert_odp_to_marp_extracts_titles_and_bullets(tmp_path: Path):
    odp = tmp_path / "zmq.odp"
    _make_sample_odp(odp)

    md = convert_odp_to_marp(odp, footer="ZeroMQ y Python · FUDCon 2012")

    assert "<!-- _class: lead -->" in md
    assert "# ZeroMQ y Python" in md
    assert "FUDCon Latam 2012" in md
    assert "## Patrones" in md
    assert "- Request / Reply" in md
    assert "- Pub / Sub" in md


def test_render_marp_deck_escapes_html_and_respects_sp029_limits():
    slides = [
        ("Título <script>alert(1)</script>", ["Subtítulo & más"]),
        ("Detalle", ["Item A", "Item B"]),
    ]
    md = render_marp_deck(slides, footer="Demo")

    assert "<script>" not in md
    assert len(md.encode("utf-8")) <= 512 * 1024
    assert md.count("\n---\n") >= 2
