"""Certifications timeline data for silverpoint's `sp_timeline` (Knight Lab TimelineJS).

`assets/timeline.json` stays the single source of truth for the certifications
(see `timeline.md` for the entry format). This module loads it once, at import
time, as TimelineJS' own JSON, and gives every slide a deterministic
`unique_id` so the ids reported by `on_change` resolve back to headlines.
"""

import json
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
TIMELINE_JSON = ASSETS / "timeline.json"

# Presentation options passed straight through to `new TL.Timeline(...)`;
# `font` and `theme` are ignored, the silverpoint skin sets both.
certifications_options = {
    "timenav_position": "bottom",
    "timenav_height": 200,
    "timenav_height_percentage": 25,
    "scale_factor": 2,
    "initial_zoom": 2,
    "hash_bookmark": False,
}

_ACCENTS_FROM = "ãàáäâẽèéëêìíïîõòóöôùúüûñç·/_,:;"
_ACCENTS_TO = "aaaaaeeeeeiiiiooooouuuunc------"
_ACCENTS = str.maketrans(_ACCENTS_FROM, _ACCENTS_TO)


def slugify(text: str) -> str:
    """Slug in the style of TimelineJS' `Util.slugify`."""
    slug = str(text).strip().lower().translate(_ACCENTS)
    slug = re.sub(r"[^a-z0-9 -]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    return re.sub(r"^([0-9])", r"_\1", slug)


def _assign_ids(data: dict) -> dict[str, str]:
    """Give every slide without one a unique, headline-based `unique_id`.

    Returns the slide id → headline map used to label the current slide.
    """
    headlines: dict[str, str] = {}
    slides = ([data["title"]] if data.get("title") else []) + data.get("events", [])
    for index, slide in enumerate(slides):
        headline = (slide.get("text") or {}).get("headline") or ""
        slide_id = slide.get("unique_id") or slugify(headline) or f"slide-{index}"
        candidate, counter = slide_id, 2
        while candidate in headlines:
            candidate = f"{slide_id}-{counter}"
            counter += 1
        slide["unique_id"] = candidate
        headlines[candidate] = headline
    return headlines


_DRIVE_FILE = re.compile(r"^https://drive\.google\.com/file/d/([\w-]+)")


def _local_images(data: dict) -> None:
    """Show each Drive certificate from its local copy, linked to the Drive file.

    Drive's preview iframe letterboxes the page on black; the copies in
    `assets/certificates/` come from `utils/fetch_certificates.py`. A slide
    without a local copy keeps the Drive preview.
    """
    for slide in data.get("events", []):
        media = slide.get("media") or {}
        match = _DRIVE_FILE.match(media.get("url", ""))
        if match and (ASSETS / "certificates" / f"{match.group(1)}.jpg").exists():
            media.setdefault("link", media["url"])
            media.setdefault("link_target", "_blank")
            media["url"] = f"/certificates/{match.group(1)}.jpg"


# Certifications, loaded once at import time.
certifications_data: dict = json.loads(TIMELINE_JSON.read_text(encoding="utf-8"))
_local_images(certifications_data)
certification_headlines = _assign_ids(certifications_data)

# --------------------------------------------------------------------------- #
# Deterministic certification classifier by dashboard profile
# --------------------------------------------------------------------------- #

CERTIFICATION_PROFILE_RULES: dict[str, re.Pattern[str]] = {
    "AI Engineer": re.compile(
        r"\b(ai|llms?|llmops|large\s+language\s+models?|rag|agents?|agentic|langchain|langgraph|"
        r"crewai|autogen|beeai|openai|chatgpt|claude|llama|hugging\s*face|prompt|embeddings?|"
        r"vector\s*databases?|pinecone|generative|nlp|natural\s*language|spacy|chatbots?|"
        r"sentiment\s+analysis|multimodal|pytorch|deep\s*learning|tensorflow)\b",
        re.I,
    ),
    "Forward Deployed Engineer": re.compile(
        r"\b(agents?|agentic|rag|claude\s*code|ai-assisted|developing\s+ai|ai\s+systems|"
        r"production|end-to-end|mlops|llmops|ci/cd|docker|cloud|software\s+engineering|"
        r"developing\s+python\s+packages|testing\s+in\s+python|chatbots?)\b",
        re.I,
    ),
    "Backend Engineer": re.compile(
        r"\b(software\s+engineering|developing\s+python\s+packages|testing\s+in\s+python|"
        r"writing\s+functions|working\s+with\s+dates|database\s+design|relational\s+databases|"
        r"postgresql|postresql|sql|snowflake|openai\s+api|docker|containerization|airflow|"
        r"etl|elt|ai-assisted\s+coding|claude\s*code|production|git)\b",
        re.I,
    ),
    "Full-stack Engineer": re.compile(
        r"\b(dashboards?|plotly|dash|visualizations?|visualizing|web\s+scraping|"
        r"developing\s+ai\s+applications|developing\s+llm\s+applications|"
        r"developing\s+applications|claude\s*code|ai-assisted\s+coding|"
        r"software\s+engineering|testing\s+in\s+python)\b",
        re.I,
    ),
    "Data Engineer / Scientist": re.compile(
        r"\b(data\s+(scien\w*|engineer\w*|analy\w*|manipulat\w*|visualiz\w*|warehous\w*|"
        r"model\w*|prepar\w*|clean\w*|ingest\w*|communicat\w*|privacy|driven)|"
        r"analyzing\s+data|cleaning\s+data|importing\s+data|categorical\s+data|"
        r"working\s+with\s+dates|pandas|numpy|pyspark|spark|big\s+data|airflow|"
        r"etl|elt|sql|postgresql|postresql|snowflake|power\s+bi|dax|knime|seaborn|"
        r"matplotlib|statistic\w*|probability|hypothesis|sampling|regression|classifiers?|"
        r"scikit-learn|machine\s+learning|supervised|unsupervised|tree-based|dimensionality|"
        r"recommendation|exploratory|finance|financial|portfolio|julia|mlflow|mlops|"
        r"geospatial|algorithmic\s+trading)\b",
        re.I,
    ),
    "DevOps / Platform": re.compile(
        r"\b(docker|containerization|virtualization|ci/cd|mlops|llmops|cloud\s+computing|"
        r"deployment|monitoring|production|git|mlflow|airflow|testing\s+in\s+python)\b",
        re.I,
    ),
    "Systems & Linux": re.compile(
        r"\b(docker|containerization|virtualization|cloud\s+computing|git|"
        r"software\s+engineering|writing\s+efficient|claude\s*code)\b",
        re.I,
    ),
}

# Boost career-track / flagship credentials over introductory single-topic courses.
_FLAGSHIP_CERT = re.compile(
    r"\b(professional|associate|masterclass|engineer|scientist|autonomous|advanced|"
    r"end-to-end|fully\s+automated|complete|claude\s+code|ibm\s+rag|agentic\s+ai)\b",
    re.I,
)
_INTRO_CERT = re.compile(r"^\s*(introduction\s+to|understanding)\b", re.I)


def classify_certification(headline: str) -> tuple[str, ...]:
    """Canonical dashboard profiles supported by a certification headline."""
    return tuple(
        profile
        for profile, pattern in CERTIFICATION_PROFILE_RULES.items()
        if pattern.search(headline)
    )


def _cert_sort_key(event: dict) -> tuple[int, int, int, str]:
    start = event.get("start_date") or {}
    year = int(start.get("year") or 0)
    month = int(start.get("month") or 0)
    headline = ((event.get("text") or {}).get("headline") or "").strip()
    weight = 2 if _FLAGSHIP_CERT.search(headline) else (0 if _INTRO_CERT.search(headline) else 1)
    return (year, month, weight, headline)


def certifications_for_profile(profile: str | None = None, limit: int = 8) -> list[dict]:
    """Top `limit` most recent and relevant certifications for `profile`.

    Returns lightweight dicts `{unique_id, headline, year, month, profiles, link}`.
    """
    all_profiles = not profile or profile == "All profiles"
    matched: list[tuple[tuple[int, int, int, str], dict]] = []
    seen_titles: set[str] = set()
    for event in certifications_data.get("events", []):
        headline = ((event.get("text") or {}).get("headline") or "").strip()
        if not headline:
            continue
        profiles = classify_certification(headline)
        if not all_profiles and profile not in profiles:
            continue
        norm = headline.lower()
        if norm in seen_titles:
            continue
        seen_titles.add(norm)
        start = event.get("start_date") or {}
        media = event.get("media") or {}
        matched.append(
            (
                _cert_sort_key(event),
                {
                    "unique_id": event.get("unique_id", ""),
                    "headline": headline,
                    "year": int(start.get("year") or 0),
                    "month": int(start.get("month") or 0),
                    "profiles": profiles,
                    "link": media.get("link") or media.get("url") or "",
                },
            )
        )
    matched.sort(key=lambda pair: pair[0], reverse=True)
    return [row for _, row in matched[:limit]]
