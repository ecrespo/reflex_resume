"""TDD tests for the bilingual presentations catalog (`web/presentations_data.py`)."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from web.presentations_data import (
    ALL_TAGS,
    CONTENT_DIR,
    DEFAULT_SLUG,
    PRESENTATIONS,
    filter_presentations,
    get_presentation,
    load_marp_markdown,
    resolve_media_source,
    resolve_poster,
)

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SILVERPOINT_FENCE_RE = re.compile(r"```silverpoint\s*\n(.*?)\n```", re.DOTALL)


def test_catalog_has_all_expected_entries_and_is_sorted_newest_first():
    assert len(PRESENTATIONS) >= 25
    dates = [p.date for p in PRESENTATIONS]
    assert all(DATE_RE.match(d) for d in dates), f"Invalid date format in {dates}"
    assert dates == sorted(dates, reverse=True), "PRESENTATIONS must be ordered newest-first"
    assert DEFAULT_SLUG in {p.slug for p in PRESENTATIONS}


def test_slugs_and_media_ids_are_unique():
    slugs = [p.slug for p in PRESENTATIONS]
    assert len(slugs) == len(set(slugs))

    media_ids = [asset.media_id for p in PRESENTATIONS for asset in p.media]
    assert len(media_ids) == len(set(media_ids))


def test_bilingual_fields_are_complete():
    for pres in PRESENTATIONS:
        for field in (pres.title, pres.summary, pres.venue):
            assert field.get("en", "").strip(), f"Missing EN field on {pres.slug}"
            assert field.get("es", "").strip(), f"Missing ES field on {pres.slug}"
        assert pres.media, f"{pres.slug} must have at least one MediaAsset"
        for asset in pres.media:
            assert asset.kind in ("pdf", "marp", "video")
            assert asset.label.get("en", "").strip()
            assert asset.label.get("es", "").strip()
            for ch in asset.chapters:
                assert ch.seconds >= 0
                assert ch.label.get("en", "").strip()
                assert ch.label.get("es", "").strip()


def test_all_referenced_assets_exist_and_no_orphan_presentation_files():
    referenced_pdfs: set[str] = set()
    referenced_mds: set[str] = set()

    for pres in PRESENTATIONS:
        for asset in pres.media:
            for lang in ("en", "es"):
                src = resolve_media_source(asset, lang)
                if asset.kind == "pdf":
                    assert src.startswith("/presentations/"), f"Bad PDF path: {src}"
                    pdf_path = ASSETS_DIR / src.lstrip("/")
                    assert pdf_path.is_file(), f"Missing PDF asset: {pdf_path}"
                    assert pdf_path.read_bytes().startswith(b"%PDF-")
                    referenced_pdfs.add(pdf_path.name)
                elif asset.kind == "marp":
                    md_path = CONTENT_DIR / src
                    assert md_path.is_file(), f"Missing Marp deck: {md_path}"
                    referenced_mds.add(md_path.name)
                elif asset.kind == "video":
                    if src.startswith("/"):
                        vid_path = ASSETS_DIR / src.lstrip("/")
                        assert vid_path.is_file(), f"Missing local video: {vid_path}"
                    else:
                        assert src.startswith("https://"), f"Video URL must be HTTPS: {src}"
                poster = resolve_poster(asset, lang)
                if poster and poster.startswith("/"):
                    poster_path = ASSETS_DIR / poster.lstrip("/")
                    assert poster_path.is_file(), f"Missing poster: {poster_path}"

    disk_pdfs = {p.name for p in (ASSETS_DIR / "presentations").glob("*.pdf")}
    assert disk_pdfs == referenced_pdfs, f"Orphan PDFs: {disk_pdfs - referenced_pdfs}"

    disk_mds = {p.name for p in CONTENT_DIR.glob("*.md")}
    assert disk_mds == referenced_mds, f"Orphan Marp decks: {disk_mds - referenced_mds}"


def test_shared_youtube_videos_are_present():
    all_sources = {
        resolve_media_source(asset, lang)
        for p in PRESENTATIONS
        for asset in p.media
        if asset.kind == "video"
        for lang in ("en", "es")
    }
    for vid_id in ("CE6PUsOilYc", "FdbbT8G2UEM", "uRDO3trlSG8"):
        assert any(vid_id in src for src in all_sources), f"Missing YouTube video {vid_id}"


def test_marp_decks_respect_sp029_limits_and_have_valid_silverpoint_json():
    silverpoint_chart_count = 0
    for pres in PRESENTATIONS:
        for asset in pres.media:
            if asset.kind != "marp":
                continue
            src_en = resolve_media_source(asset, "en")
            src_es = resolve_media_source(asset, "es")
            assert src_en.endswith(".en.md"), f"Expected .en.md for {asset.media_id}, got {src_en}"
            assert src_es.endswith(".es.md"), f"Expected .es.md for {asset.media_id}, got {src_es}"
            assert src_en != src_es, f"Marp deck {asset.media_id} must have distinct EN/ES files"
            for lang in ("en", "es"):
                md = load_marp_markdown(asset, lang)
                assert md.strip(), f"Empty Marp deck: {asset.media_id}"
                assert len(md.encode("utf-8")) <= 512 * 1024
                assert md.count("\n---\n") <= 300
                fences = SILVERPOINT_FENCE_RE.findall(md)
                assert len(fences) <= 60
                for raw_json in fences:
                    parsed = json.loads(raw_json)
                    assert "chart" in parsed and "data" in parsed
                    silverpoint_chart_count += 1
    assert silverpoint_chart_count >= 4, "Expected live silverpoint chart fences in showcase deck"


def test_filter_and_lookup_helpers():
    assert get_presentation(DEFAULT_SLUG).slug == DEFAULT_SLUG
    with pytest.raises(ValueError):
        get_presentation("non-existent-presentation-slug")

    assert len(filter_presentations("all")) == len(PRESENTATIONS)
    assert len(filter_presentations("pdf")) >= 11
    assert len(filter_presentations("marp")) >= 13
    assert len(filter_presentations("video")) >= 4
    assert all(any(a.kind == "video" for a in p.media) for p in filter_presentations("video"))
    assert ALL_TAGS
    sample_tag = ALL_TAGS[0]
    tagged = filter_presentations("all", tag=sample_tag)
    assert tagged and all(sample_tag in p.tags for p in tagged)


def test_multi_asset_presentations_exist():
    multi = [p for p in PRESENTATIONS if len(p.media) > 1]
    slugs = {p.slug for p in multi}
    assert "prisma-notebooks" in slugs
    assert "matematicas-aplicadas-python" in slugs
    assert "framedown-markdown-to-video" in slugs
