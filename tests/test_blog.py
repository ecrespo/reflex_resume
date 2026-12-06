"""Tests for blog parsing, localization, previews, feeds, and content parity."""

import xml.etree.ElementTree as ET
from pathlib import Path

from web.blog.blog import DEFAULT_PREVIEW_IMAGE, SITE, post_body, post_preview
from web.blog.paths import (
    POSTS_EN_PATH,
    POSTS_PATH,
    BlogPost,
    blog_data,
    get_posts_page,
    parse_date,
    parse_pelican_metadata,
    sanitize_slug,
    sorted_posts,
)
from web.blog.rss import build_feed, feed_url
from web.blog.terms import category_in, tag_in


def test_parse_pelican_metadata():
    raw = (
        "Title: My Post: Part 1\n"
        "Date: 2026-11-29 10:00\n"
        "Category: Tutorial Python\n"
        "Tags: Python, Reflex\n"
        "Slug: my-post\n"
        "\n"
        "Hello **world**."
    )
    meta, body = parse_pelican_metadata(raw)
    assert meta["title"] == "My Post: Part 1"
    assert meta["date"] == "2026-11-29 10:00"
    assert meta["category"] == "Tutorial Python"
    assert meta["tags"] == "Python, Reflex"
    assert meta["slug"] == "my-post"
    assert body == "Hello **world**."


def test_parse_date_formats():
    assert parse_date("2026-11-29 14:30") is not None
    assert parse_date("2026-11-29") is not None
    assert parse_date("2026/11/29 14:30") is not None
    assert parse_date("2026/11/29") is not None
    assert parse_date("not-a-date") is None


def test_sanitize_slug():
    assert sanitize_slug("Introducción a Python 3!") == "introduccion-a-python-3"
    assert sanitize_slug("  a---b_c  ") == "a-b_c"
    assert sanitize_slug("!!!") == "untitled"


def test_blog_post_translation_and_fallback():
    post = BlogPost(
        "content/posts/20261129-demo-post.md",
        {
            "title": "Título original",
            "date": "2026-11-29 09:00",
            "category": "Tutorial Python",
            "tags": "Python, Pruebas unitarias",
            "summary": "Resumen en español",
        },
        "Cuerpo en español.",
    )
    assert post.slug == "demo-post"
    assert post.author == "Ernesto Crespo"

    # Without English translation, English falls back to Spanish content and marks lang="es".
    fallback = post.to_dict("en")
    assert fallback["title"] == "Título original"
    assert fallback["lang"] == "es"
    assert fallback["category"] == "Python tutorial"
    assert fallback["tags"] == ["Python", "Unit testing"]

    # With English translation attached, English renders translated fields with lang="en".
    post.en = {
        "title": "Original Title",
        "summary": "English summary",
        "content": "English body.",
    }
    en_dict = post.to_dict("en")
    es_dict = post.to_dict("es")
    assert en_dict["title"] == "Original Title"
    assert en_dict["content"] == "English body."
    assert en_dict["lang"] == "en"
    assert es_dict["title"] == "Título original"
    assert es_dict["category"] == "Tutorial Python"
    assert es_dict["tags"] == ["Python", "Pruebas unitarias"]
    assert es_dict["lang"] == "es"


def test_terms_translation():
    assert category_in("Tutorial de Docker", "en") == "Docker tutorial"
    assert category_in("Tutorial de Docker", "es") == "Tutorial de Docker"
    assert category_in("", "es") == "General"
    assert category_in("", "en") == "General"
    assert tag_in("Seguridad", "en") == "Security"
    assert tag_in("Python", "en") == "Python"
    assert tag_in("Seguridad", "es") == "Seguridad"


def test_post_body_rewrites_images_links_and_duplicate_heading():
    post_data = {
        "title": "Silverpoint",
        "content": (
            "# Silverpoint\n\n"
            "![diagram](./images/chart.png)\n\n"
            "See [previous](/blog/intro) and [home](/blog).\n"
        ),
    }
    en_body = post_body(post_data, lang="en")
    es_body = post_body(post_data, lang="es")

    assert not en_body.startswith("# Silverpoint")
    assert "![diagram](/blog/images/chart.png)" in en_body
    assert "[previous](/blog/intro)" in en_body
    assert "[previous](/es/blog/intro)" in es_body
    assert "[home](/es/blog)" in es_body


def test_post_preview_with_and_without_image():
    with_img = post_preview(
        {
            "title": "Post A",
            "summary": "Short summary",
            "content": "Intro ![cover](./images/cover.png)",
        },
        "/blog/post-a",
    )
    assert with_img["description"] == "Short summary"
    assert with_img["image"] == f"{SITE}/blog/images/cover.png"
    assert {"name": "twitter:card", "content": "summary_large_image"} in with_img["meta"]
    assert {"property": "og:description", "content": "Short summary"} in with_img["meta"]

    without_img = post_preview(
        {"title": "Post B", "summary": "", "content": "No image here"},
        "/es/blog/post-b",
    )
    assert without_img["description"] is None
    assert without_img["image"] == DEFAULT_PREVIEW_IMAGE
    assert {"name": "twitter:card", "content": "summary"} in without_img["meta"]
    assert all(tag.get("property") != "og:description" for tag in without_img["meta"])


def test_blog_posts_loaded_sorted_and_bilingual_parity():
    assert len(blog_data) > 0
    assert len(sorted_posts) == len(blog_data)

    dates = [p.date for p in sorted_posts]
    assert dates == sorted(dates, reverse=True)

    es_files = {p.name for p in Path(POSTS_PATH).glob("*.md")}
    en_files = {p.name for p in Path(POSTS_EN_PATH).glob("*.md")}
    assert es_files == en_files

    page_1, total_pages = get_posts_page(page=1, per_page=10)
    assert len(page_1) == 10
    assert total_pages >= 1


def test_atom_feeds_are_valid_xml():
    assert feed_url("en") == "/feed.xml"
    assert feed_url("es") == "/es/feed.xml"

    atom_ns = {"atom": "http://www.w3.org/2005/Atom"}
    for lang, expected_prefix in [("en", f"{SITE}/blog/"), ("es", f"{SITE}/es/blog/")]:
        raw = build_feed(lang)
        root = ET.fromstring(raw)
        entries = root.findall("atom:entry", atom_ns)
        assert len(entries) == len(sorted_posts)
        first_id = entries[0].findtext("atom:id", namespaces=atom_ns)
        assert first_id is not None and first_id.startswith(expected_prefix)
