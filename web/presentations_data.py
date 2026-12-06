"""Bilingual catalog of technical presentations, slide decks, and videos.

Supports three native browser viewers:
- ``marp``: Silverpoint Marp Markdown decks (`sp_deck` / `@silverpoint/marp`)
  loaded from `content/presentations/*.md` at import time.
- ``pdf``: Static PDF slide decks (`reflex-pdfslick`) served from
  `assets/presentations/*.pdf`.
- ``video``: YouTube talks and local MP4 demos (`reflex-react-player`).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Literal

MediaKind = Literal["pdf", "marp", "video"]
BilingualText = dict[str, str]

ROOT_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT_DIR / "content" / "presentations"


@dataclass(frozen=True)
class VideoChapter:
    seconds: int
    label: BilingualText


@dataclass(frozen=True)
class MediaAsset:
    media_id: str
    kind: MediaKind
    label: BilingualText
    source: str | BilingualText
    poster: str | BilingualText | None = None
    chapters: tuple[VideoChapter, ...] = ()
    download_filename: str | None = None


@dataclass(frozen=True)
class Presentation:
    slug: str
    title: BilingualText
    summary: BilingualText
    date: str  # YYYY-MM-DD (original presentation date)
    venue: BilingualText
    language: Literal["en", "es", "bilingual"]
    tags: tuple[str, ...]
    media: tuple[MediaAsset, ...]
    featured: bool = False
    blog_slug: str | None = None
    repo_url: str | None = None


PRESENTATIONS: tuple[Presentation, ...] = (
    Presentation(
        slug="silverpoint-live-decks",
        title={
            "en": "Live Markdown Decks with Silverpoint",
            "es": "Presentaciones vivas en Markdown con Silverpoint",
        },
        summary={
            "en": (
                "Interactive Marp slide deck running inside Reflex with hydrated "
                "Silverpoint charts, keyboard navigation, fragments, and presenter notes."
            ),
            "es": (
                "Presentación interactiva en Marp dentro de Reflex con gráficos "
                "Silverpoint vivos, navegación por teclado, fragmentos y notas del presentador."
            ),
        },
        date="2026-12-06",
        venue={"en": "Silverpoint Series", "es": "Serie Silverpoint"},
        language="bilingual",
        tags=("Silverpoint", "Marp", "Data Visualization", "Reflex"),
        media=(
            MediaAsset(
                media_id="marp-silverpoint-live-decks",
                kind="marp",
                label={"en": "Interactive Deck (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "silverpoint-live-decks.en.md",
                    "es": "silverpoint-live-decks.es.md",
                },
            ),
        ),
        featured=True,
        blog_slug="silverpoint_serie_22",
        repo_url="https://github.com/ecrespo/silverpoint",
    ),
    Presentation(
        slug="framedown-markdown-to-video",
        title={
            "en": "From Markdown to Video using Framedown",
            "es": "De Markdown a video con Framedown",
        },
        summary={
            "en": (
                "Walkthrough of Framedown: authoring narrated technical videos directly "
                "from Markdown with headless rendering and local Kokoro TTS."
            ),
            "es": (
                "Recorrido por Framedown: creación de videos técnicos narrados desde "
                "Markdown con renderizado headless y síntesis de voz local Kokoro TTS."
            ),
        },
        date="2026-12-01",
        venue={"en": "Product Demo · YouTube", "es": "Demo de producto · YouTube"},
        language="bilingual",
        tags=("AI Agents", "Python", "Video", "Open Source"),
        media=(
            MediaAsset(
                media_id="video-framedown-youtube",
                kind="video",
                label={"en": "YouTube Demo", "es": "Demo en YouTube"},
                source="https://www.youtube.com/watch?v=CE6PUsOilYc",
                poster="https://i.ytimg.com/vi/CE6PUsOilYc/hqdefault.jpg",
            ),
            MediaAsset(
                media_id="video-framedown-tour-mp4",
                kind="video",
                label={"en": "Local Tour (MP4)", "es": "Recorrido local (MP4)"},
                source={
                    "en": "/blog/video/framedown-tour.en.mp4",
                    "es": "/blog/video/framedown-tour.es.mp4",
                },
                poster={
                    "en": "/blog/video/framedown-tour.en.jpg",
                    "es": "/blog/video/framedown-tour.es.jpg",
                },
            ),
        ),
        featured=True,
        repo_url="https://github.com/ecrespo/framedown",
    ),
    Presentation(
        slug="n8n-nodes-silverpoint-demo",
        title={
            "en": "Silverpoint Charts inside n8n Workflows",
            "es": "Gráficos Silverpoint dentro de flujos n8n",
        },
        summary={
            "en": (
                "End-to-end demonstration of generating publication-quality Silverpoint "
                "visualizations directly from automated n8n workflows."
            ),
            "es": (
                "Demostración completa de generación de visualizaciones Silverpoint "
                "directamente desde flujos automatizados en n8n."
            ),
        },
        date="2026-11-28",
        venue={"en": "Product Demo", "es": "Demo de producto"},
        language="bilingual",
        tags=("Silverpoint", "Data Visualization", "Automation"),
        media=(
            MediaAsset(
                media_id="video-n8n-silverpoint-mp4",
                kind="video",
                label={"en": "Demo Video (MP4)", "es": "Video demo (MP4)"},
                source="/blog/video/n8n-nodes-silverpoint-demo.mp4",
                poster="/blog/video/n8n-nodes-silverpoint-demo.jpg",
            ),
        ),
        repo_url="https://github.com/ecrespo/n8n-nodes-silverpoint",
    ),
    Presentation(
        slug="prismal-ai-estado-proyecto",
        title={
            "en": "prismal-ai — Project Status & Architecture",
            "es": "prismal-ai — Estado del proyecto",
        },
        summary={
            "en": (
                "Status review of the prismal-ai multi-agent engine on LangGraph (core 3.22.1, "
                "FastAPI host 0.3.0, SDK, and four front-ends)."
            ),
            "es": (
                "Revisión del estado de prismal-ai: motor multi-agente sobre LangGraph "
                "(core 3.22.1, servidor FastAPI 0.3.0, SDK y cuatro front-ends)."
            ),
        },
        date="2026-11-03",
        venue={"en": "Technical Review", "es": "Revisión técnica"},
        language="es",
        tags=("AI Agents", "LangGraph", "Python", "Architecture"),
        media=(
            MediaAsset(
                media_id="pdf-prismal-ai-estado-2026-11",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/prismal-ai-estado-proyecto-2026-11.pdf",
                download_filename="prismal-ai-estado-proyecto-2026-11.pdf",
            ),
        ),
        featured=True,
    ),
    Presentation(
        slug="prisma-notebooks",
        title={
            "en": "prisma-notebooks — Technical Presentation",
            "es": "prisma-notebooks — Presentación técnica",
        },
        summary={
            "en": (
                "84 executable Jupyter notebooks for prismal-ai 3.22.1 organized across 14 "
                "learning levels, from RAG and subgraphs to zero-API-key multi-agent patterns."
            ),
            "es": (
                "84 notebooks ejecutables de prismal-ai 3.22.1 organizados en 14 niveles: "
                "desde RAG y subgrafos hasta patrones multi-agente sin API keys."
            ),
        },
        date="2026-11-03",
        venue={"en": "Technical Presentation", "es": "Presentación técnica"},
        language="bilingual",
        tags=("AI Agents", "LangGraph", "Python", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-prisma-notebooks-2026-11",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "prisma-notebooks-2026-11.en.md",
                    "es": "prisma-notebooks-2026-11.es.md",
                },
            ),
            MediaAsset(
                media_id="pdf-prisma-notebooks-2026-11",
                kind="pdf",
                label={"en": "Original Slides (PDF)", "es": "Original (PDF)"},
                source="/presentations/prisma-notebooks-2026-11.pdf",
                download_filename="prisma-notebooks-2026-11.pdf",
            ),
        ),
        featured=True,
    ),
    Presentation(
        slug="prismal-ai-hoja-ruta-2026-10",
        title={
            "en": "prismal-ai — Ecosystem Analysis & Roadmap (2026-10)",
            "es": "prismal-ai — Estado y hoja de ruta 2026-10",
        },
        summary={
            "en": (
                "Analysis of eight repositories and the October 2026 specification wave: "
                "LLM gateways, token budgeting, adaptive routing, and agentic memory."
            ),
            "es": (
                "Análisis de ocho repositorios y nueva ola de especificaciones: gateways LLM, "
                "ahorro de tokens, routing adaptativo, protocolos 2026 y memoria agéntica."
            ),
        },
        date="2026-10-04",
        venue={"en": "Ecosystem Roadmap", "es": "Hoja de ruta del ecosistema"},
        language="es",
        tags=("AI Agents", "LangGraph", "Architecture"),
        media=(
            MediaAsset(
                media_id="pdf-prismal-ai-hoja-ruta-2026-10",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/prismal-ai-hoja-ruta-2026-10.pdf",
                download_filename="prismal-ai-hoja-ruta-2026-10.pdf",
            ),
        ),
    ),
    Presentation(
        slug="radiografia-repositorios",
        title={
            "en": "Complete Repository X-Ray (Evidence-Driven Skills)",
            "es": "Radiografía Completa de Repositorios",
        },
        summary={
            "en": (
                "An agent skills ecosystem to document, diagnose, specify, and rebuild "
                "brownfield systems grounded in verifiable repository evidence."
            ),
            "es": (
                "Un ecosistema de skills para documentar, diagnosticar, especificar y "
                "reconstruir sistemas existentes con evidencia verificable."
            ),
        },
        date="2026-07-31",
        venue={"en": "Engineering Talk", "es": "Charla técnica"},
        language="es",
        tags=("AI Agents", "Architecture", "Python"),
        media=(
            MediaAsset(
                media_id="pdf-radiografia-repositorios-2026-07",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/radiografia-repositorios-2026-07.pdf",
                download_filename="radiografia-repositorios-2026-07.pdf",
            ),
        ),
    ),
    Presentation(
        slug="vigia-eew",
        title={
            "en": "VIGÍA-EEW — Unignorable Real-Time Earthquake Alerts",
            "es": "VIGÍA-EEW — Alertas sísmicas en tiempo real",
        },
        summary={
            "en": (
                "Cross-platform desktop agent (Linux, Windows, macOS) designed to deliver "
                "earthquake early warnings that bypass silent notification modes."
            ),
            "es": (
                "Agente de escritorio multiplataforma (Linux, Windows, macOS) para alertas "
                "sísmicas tempranas imposibles de ignorar."
            ),
        },
        date="2026-07-17",
        venue={"en": "Product Presentation", "es": "Presentación de producto"},
        language="es",
        tags=("Architecture", "Python", "Open Source"),
        media=(
            MediaAsset(
                media_id="pdf-vigia-eew-2026-07",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/vigia-eew-2026-07.pdf",
                download_filename="vigia-eew-2026-07.pdf",
            ),
        ),
    ),
    Presentation(
        slug="arquitectura-agentes-ia-langgraph",
        title={
            "en": "AI Agent Architectures with LangGraph (16 Patterns)",
            "es": "Arquitecturas de Agentes IA con LangGraph",
        },
        summary={
            "en": (
                "Reference guide covering 16 production AI agent architectural patterns "
                "built with LangGraph 0.3+, delivered for Grupo Venemergencia."
            ),
            "es": (
                "Guía de referencia con 16 patrones de arquitectura para agentes de IA "
                "con LangGraph 0.3+, presentada para Grupo Venemergencia."
            ),
        },
        date="2026-05-25",
        venue={"en": "Grupo Venemergencia", "es": "Grupo Venemergencia"},
        language="es",
        tags=("AI Agents", "LangGraph", "Architecture", "Python"),
        media=(
            MediaAsset(
                media_id="pdf-langgraph-v4-2026-05",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/arquitectura-agentes-ia-langgraph-2026-05.pdf",
                download_filename="arquitectura-agentes-ia-langgraph-2026-05.pdf",
            ),
        ),
        featured=True,
    ),
    Presentation(
        slug="matematicas-aplicadas-python",
        title={
            "en": "Applied Mathematics using Python (IMYCA 2024)",
            "es": "Matemáticas aplicadas usando Python (IMYCA 2024)",
        },
        summary={
            "en": (
                "61-slide keynote at the 1st IMYCA 2024 Lecture Series showcasing numerical "
                "computing, symbolic math, and scientific visualization in Python."
            ),
            "es": (
                "Ponencia de 61 láminas en el Primer Ciclo de Ponencias IMYCA 2024 sobre "
                "cálculo numérico, matemática simbólica y visualización científica con Python."
            ),
        },
        date="2024-05-03",
        venue={"en": "IMYCA 2024", "es": "Primer ciclo de ponencias IMYCA 2024"},
        language="bilingual",
        tags=("Python", "Data Visualization", "Marp"),
        media=(
            MediaAsset(
                media_id="pdf-matematicas-python-2024-05",
                kind="pdf",
                label={"en": "Slides with Figures (PDF)", "es": "Diapositivas con figuras (PDF)"},
                source="/presentations/matematicas-aplicadas-python-2024-05.pdf",
                download_filename="matematicas-aplicadas-python-2024-05.pdf",
            ),
            MediaAsset(
                media_id="marp-matematicas-python-2024-05",
                kind="marp",
                label={"en": "Interactive Slides (Marp)", "es": "Guion interactivo (Marp)"},
                source={
                    "en": "matematicas-aplicadas-python-2024-05.en.md",
                    "es": "matematicas-aplicadas-python-2024-05.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="streamlit-intro-tutorial",
        title={
            "en": "Introductory Streamlit Tutorial (Python)",
            "es": "Tutorial introductorio de Streamlit",
        },
        summary={
            "en": (
                "Hands-on video walkthrough building interactive Python data apps with "
                "Streamlit widgets, charts, and media components."
            ),
            "es": (
                "Video tutorial práctico para construir aplicaciones interactivas de datos "
                "en Python con Streamlit, widgets y gráficos."
            ),
        },
        date="2020-10-31",
        venue={"en": "YouTube Tutorial", "es": "Video tutorial · YouTube"},
        language="es",
        tags=("Python", "Data Visualization", "Video"),
        media=(
            MediaAsset(
                media_id="video-streamlit-intro-youtube",
                kind="video",
                label={"en": "YouTube Video", "es": "Video en YouTube"},
                source="https://www.youtube.com/watch?v=FdbbT8G2UEM",
                poster="https://i.ytimg.com/vi/FdbbT8G2UEM/hqdefault.jpg",
            ),
        ),
        blog_slug="python-tutorial-streamlit",
    ),
    Presentation(
        slug="streamlit-magnetic-field",
        title={
            "en": "Magnetic Field Visualization using Streamlit",
            "es": "Visualización de campo magnético usando Streamlit",
        },
        summary={
            "en": (
                "Interactive physics simulation and vector-field visualization built in "
                "Python with Streamlit and Matplotlib."
            ),
            "es": (
                "Simulación física interactiva y visualización de campos vectoriales "
                "construida en Python con Streamlit y Matplotlib."
            ),
        },
        date="2020-10-25",
        venue={"en": "YouTube Demo", "es": "Demo en YouTube"},
        language="es",
        tags=("Python", "Data Visualization", "Video"),
        media=(
            MediaAsset(
                media_id="video-streamlit-magnetic-youtube",
                kind="video",
                label={"en": "YouTube Video", "es": "Video en YouTube"},
                source="https://www.youtube.com/watch?v=uRDO3trlSG8",
                poster="https://i.ytimg.com/vi/uRDO3trlSG8/hqdefault.jpg",
            ),
        ),
        blog_slug="python-streamlit-magnetic-field",
    ),
    Presentation(
        slug="internet-de-las-cosas",
        title={
            "en": "Internet of Things (IoT) Overview",
            "es": "Internet de las Cosas (IoT)",
        },
        summary={
            "en": (
                "Architecture, protocols, hardware platforms, and real-world applications "
                "of connected IoT devices."
            ),
            "es": (
                "Arquitectura, protocolos, plataformas de hardware y aplicaciones prácticas "
                "del Internet de las Cosas."
            ),
        },
        date="2016-07-10",
        venue={"en": "Community Talk", "es": "Charla comunitaria"},
        language="bilingual",
        tags=("IoT", "Architecture", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-iot-2016-07",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "internet-de-las-cosas-2016-07.en.md",
                    "es": "internet-de-las-cosas-2016-07.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="django-docker-pytatuy",
        title={
            "en": "Using Docker with Django (#PyTatuy2016)",
            "es": "Usando Docker con Django (#PyTatuy2016)",
        },
        summary={
            "en": (
                "Containerizing Django applications with Docker and Docker Compose, "
                "presented at PyTatuy 2016 in Mérida."
            ),
            "es": (
                "Contenerización de aplicaciones Django con Docker y Docker Compose, "
                "presentada en PyTatuy 2016 en Mérida."
            ),
        },
        date="2016-02-12",
        venue={"en": "#PyTatuy2016 · Mérida", "es": "#PyTatuy2016 · Mérida"},
        language="es",
        tags=("Python", "Docker", "Linux"),
        media=(
            MediaAsset(
                media_id="pdf-django-docker-2016-02",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/django-docker-pytatuy-2016-02.pdf",
                download_filename="django-docker-pytatuy-2016-02.pdf",
            ),
        ),
    ),
    Presentation(
        slug="python-kivy-merida",
        title={
            "en": "Cross-Platform Apps with Python & Kivy",
            "es": "Desarrollo de aplicaciones multiplataforma con Python y Kivy",
        },
        summary={
            "en": (
                "Building touch-enabled desktop and mobile apps in pure Python using the "
                "Kivy framework, presented at #MéridaTechMeetup."
            ),
            "es": (
                "Desarrollo de aplicaciones móviles y de escritorio en Python con Kivy, "
                "presentada en #MéridaTechMeetup."
            ),
        },
        date="2015-02-01",
        venue={"en": "#MéridaTechMeetup", "es": "#MéridaTechMeetup"},
        language="bilingual",
        tags=("Python", "Mobile", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-python-kivy-2015-02",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "python-kivy-merida-2015-02.en.md",
                    "es": "python-kivy-merida-2015-02.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="webscraping-python-merida",
        title={
            "en": "Data Extraction with Python (Web Scraping)",
            "es": "Extracción de datos con Python (Webscraping)",
        },
        summary={
            "en": (
                "Open data, open government, and practical web scraping pipelines with "
                "Python libraries at #MéridaTechMeetup."
            ),
            "es": (
                "Datos abiertos, gobierno abierto y extracción práctica de datos web con "
                "Python en #MéridaTechMeetup."
            ),
        },
        date="2015-01-25",
        venue={"en": "#MéridaTechMeetup", "es": "#MéridaTechMeetup"},
        language="bilingual",
        tags=("Python", "Open Source", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-webscraping-python-2015-01",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "webscraping-python-merida-2015-01.en.md",
                    "es": "webscraping-python-merida-2015-01.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="ley-infogobierno",
        title={
            "en": "Infogobierno Law: History, Status & Outlook",
            "es": "Ley de Infogobierno: antecedentes, situación actual y futuro",
        },
        summary={
            "en": (
                "Talk on Venezuela's Infogobierno Law and free-software public policy at "
                "the 1st Venezuelan Encounter on Free Knowledge, Community & Democracy."
            ),
            "es": (
                "Ponencia sobre la Ley de Infogobierno y software libre en el I Encuentro "
                "Venezolano de Conocimiento Libre, Comunidad y Democracia."
            ),
        },
        date="2014-09-17",
        venue={
            "en": "1st Free Knowledge Encounter",
            "es": "I Encuentro Venezolano de Conocimiento Libre",
        },
        language="es",
        tags=("Open Source", "Linux"),
        media=(
            MediaAsset(
                media_id="pdf-ley-infogobierno-2014-09",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/ley-infogobierno-2014-09.pdf",
                download_filename="ley-infogobierno-2014-09.pdf",
            ),
        ),
    ),
    Presentation(
        slug="colaborar-debian-20-anos",
        title={
            "en": "Contributing to Debian (20 Years of Debian)",
            "es": "Colaborar en Debian (20 años de Debian)",
        },
        summary={
            "en": (
                "Commemorative Debian Day talk covering community structure, packaging, "
                "translations, and ways to contribute to Debian."
            ),
            "es": (
                "Charla conmemorativa por los 20 años de Debian sobre comunidad, "
                "empaquetado, traducciones y cómo contribuir al proyecto."
            ),
        },
        date="2013-08-16",
        venue={"en": "Debian Day 2013 · Venezuela", "es": "Día Debian 2013 · Venezuela"},
        language="bilingual",
        tags=("Debian", "Linux", "Open Source", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-colaborar-debian-2013-08",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "colaborar-debian-20-anos-2013-08.en.md",
                    "es": "colaborar-debian-20-anos-2013-08.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="python-en-android-fudcon",
        title={
            "en": "Python on Android (FUDCon Latam 2012)",
            "es": "Python en Android (FUDCon Latam 2012)",
        },
        summary={
            "en": (
                "Updated 59-slide talk at FUDCon Latam Valencia 2012 demonstrating SL4A "
                "and Python scripting on Android devices."
            ),
            "es": (
                "Charla actualizada de 59 láminas en FUDCon Latam Valencia 2012 sobre "
                "SL4A y desarrollo con Python en dispositivos Android."
            ),
        },
        date="2012-08-22",
        venue={"en": "FUDCon Latam · Valencia 2012", "es": "FUDCon Latam · Valencia 2012"},
        language="bilingual",
        tags=("Python", "Mobile", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-python-android-2012-08",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "python-en-android-fudcon-2012-08.en.md",
                    "es": "python-en-android-fudcon-2012-08.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="zeromq-python-fudcon",
        title={
            "en": "Message Queuing Systems with ZeroMQ & Python",
            "es": "Sistema de Mensajería de Colas con ZeroMQ y Python",
        },
        summary={
            "en": (
                "Distributed messaging patterns (Request/Reply, Pub/Sub, Push/Pull) with "
                "ZeroMQ and PyZMQ at FUDCon Latam Valencia 2012."
            ),
            "es": (
                "Patrones de mensajería distribuida (Request/Reply, Pub/Sub, Push/Pull) "
                "con ZeroMQ y PyZMQ en FUDCon Latam Valencia 2012."
            ),
        },
        date="2012-08-22",
        venue={"en": "FUDCon Latam · Valencia 2012", "es": "FUDCon Latam · Valencia 2012"},
        language="bilingual",
        tags=("Python", "Architecture", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-zeromq-python-2012-08",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "zeromq-python-fudcon-2012-08.en.md",
                    "es": "zeromq-python-fudcon-2012-08.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="empaquetado-debian-canaima",
        title={
            "en": "Packaging for Debian & Canaima (v3.0)",
            "es": "Empaquetado para Debian y Canaima (v3.0)",
        },
        summary={
            "en": (
                "Comprehensive 116-slide workshop manual covering Debian Policy, debhelper, "
                "quilt patches, and package maintenance for Debian and Canaima GNU/Linux."
            ),
            "es": (
                "Taller completo de 116 láminas sobre políticas de Debian, debhelper, "
                "parches quilt y mantenimiento de paquetes para Debian y Canaima."
            ),
        },
        date="2012-05-09",
        venue={"en": "VI Cayapa Canaima · Barinas", "es": "VI Cayapa Canaima · Barinas"},
        language="es",
        tags=("Debian", "Linux", "Open Source"),
        media=(
            MediaAsset(
                media_id="pdf-empaquetado-debian-2012-05",
                kind="pdf",
                label={"en": "Workshop Deck (PDF)", "es": "Taller completo (PDF)"},
                source="/presentations/empaquetado-debian-canaima-2012-05.pdf",
                download_filename="empaquetado-debian-canaima-2012-05.pdf",
            ),
        ),
    ),
    Presentation(
        slug="gestion-configuracion-canaima",
        title={
            "en": "Distributed Configuration Management for Canaima",
            "es": "Gestión de configuración distribuida para Canaima",
        },
        summary={
            "en": (
                "Tracking and auditing Linux `/etc` configuration changes with etckeeper "
                "and Mercurial at VI Cayapa Canaima Barinas 2012."
            ),
            "es": (
                "Control de versiones distribuido de archivos de configuración con "
                "etckeeper y Mercurial en la VI Cayapa Canaima Barinas 2012."
            ),
        },
        date="2012-05-08",
        venue={"en": "VI Cayapa Canaima · Barinas", "es": "VI Cayapa Canaima · Barinas"},
        language="bilingual",
        tags=("Linux", "Debian", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-canaima-etckeeper-2012-05",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "gestion-configuracion-canaima-2012-05.en.md",
                    "es": "gestion-configuracion-canaima-2012-05.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="como-colaborar-debian-2011",
        title={
            "en": "How to Contribute to Debian (2011 Edition)",
            "es": "¿Cómo colaborar en Debian? (Edición 2011)",
        },
        summary={
            "en": (
                "Debian Venezuela talk explaining the Debian Social Contract, DFSG, "
                "package adoption workflow, and community teams."
            ),
            "es": (
                "Charla de Debian Venezuela sobre el Contrato Social, las DFSG, "
                "adopción de paquetes y equipos de la comunidad."
            ),
        },
        date="2011-08-26",
        venue={"en": "Debian Venezuela · 2011", "es": "Debian Venezuela · 2011"},
        language="bilingual",
        tags=("Debian", "Linux", "Open Source", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-colaborar-debian-2011-08",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "como-colaborar-debian-2011-08.en.md",
                    "es": "como-colaborar-debian-2011-08.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="etckeeper-mercurial",
        title={
            "en": "Managing /etc Configuration with etckeeper & Mercurial",
            "es": "Gestionar /etc con etckeeper y Mercurial",
        },
        summary={
            "en": (
                "Practical Linux sysadmin guide to versioning `/etc` automatically across "
                "apt upgrades using etckeeper and Mercurial."
            ),
            "es": (
                "Guía práctica de administración Linux para versionar `/etc` con "
                "etckeeper y Mercurial en Debian Venezuela."
            ),
        },
        date="2011-08-26",
        venue={"en": "Debian Venezuela · 2011", "es": "Debian Venezuela · 2011"},
        language="bilingual",
        tags=("Linux", "Debian", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-etckeeper-mercurial-2011-08",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "etckeeper-mercurial-2011-08.en.md",
                    "es": "etckeeper-mercurial-2011-08.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="python-en-android-flisol",
        title={
            "en": "Python on Android (FLISOL 2011 Barquisimeto)",
            "es": "Python en Android (FLISOL 2011 Barquisimeto)",
        },
        summary={
            "en": (
                "Introduction to running Python scripts and building mobile utilities on "
                "Android via SL4A at FLISOL 2011 Barquisimeto."
            ),
            "es": (
                "Introducción a la ejecución de scripts y utilidades móviles en Python "
                "sobre Android con SL4A en FLISOL 2011 Barquisimeto."
            ),
        },
        date="2011-04-04",
        venue={"en": "FLISOL 2011 · Barquisimeto", "es": "FLISOL 2011 · Barquisimeto"},
        language="bilingual",
        tags=("Python", "Mobile", "Marp"),
        media=(
            MediaAsset(
                media_id="marp-python-android-2011-04",
                kind="marp",
                label={"en": "Slides (Marp)", "es": "Diapositivas (Marp)"},
                source={
                    "en": "python-en-android-flisol-2011-04.en.md",
                    "es": "python-en-android-flisol-2011-04.es.md",
                },
            ),
        ),
    ),
    Presentation(
        slug="empaquetar-mercurial-debian",
        title={
            "en": "Debian Packaging with Mercurial (Debian Day 2010)",
            "es": "Empaquetado Debian con Mercurial (Día Debian 2010)",
        },
        summary={
            "en": (
                "Using `mercurial-buildpackage` and DVCS workflows to build and maintain "
                "Debian packages, presented at Día Debian Barquisimeto."
            ),
            "es": (
                "Uso de `mercurial-buildpackage` y flujos distribuidos para mantener "
                "paquetes Debian, presentada en el Día Debian Barquisimeto."
            ),
        },
        date="2010-08-24",
        venue={"en": "Debian Day 2010 · Barquisimeto", "es": "Día Debian 2010 · Barquisimeto"},
        language="es",
        tags=("Debian", "Linux", "Open Source"),
        media=(
            MediaAsset(
                media_id="pdf-empaquetar-mercurial-2010-08",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/empaquetar-mercurial-debian-2010-08.pdf",
                download_filename="empaquetar-mercurial-debian-2010-08.pdf",
            ),
        ),
    ),
    Presentation(
        slug="como-colaborar-debian-minidebconf",
        title={
            "en": "How to Contribute to Debian (MiniDebConf Venezuela 2006)",
            "es": "¿Cómo colaborar en Debian? (MiniDebConf Venezuela 2006)",
        },
        summary={
            "en": (
                "Early community talk at MiniDebConf Venezuela introducing Debian's "
                "Social Contract, organizational structure, and packaging tools."
            ),
            "es": (
                "Charla histórica en MiniDebConf Venezuela sobre el Contrato Social de "
                "Debian, su organización y herramientas de empaquetado."
            ),
        },
        date="2006-10-26",
        venue={"en": "MiniDebConf Venezuela · 2006", "es": "MiniDebConf Venezuela · 2006"},
        language="es",
        tags=("Debian", "Linux", "Open Source"),
        media=(
            MediaAsset(
                media_id="pdf-colaborar-debian-2006-10",
                kind="pdf",
                label={"en": "Slides (PDF)", "es": "Diapositivas (PDF)"},
                source="/presentations/como-colaborar-debian-minidebconf-2006-10.pdf",
                download_filename="como-colaborar-debian-minidebconf-2006-10.pdf",
            ),
        ),
    ),
)

_BY_SLUG: dict[str, Presentation] = {p.slug: p for p in PRESENTATIONS}
DEFAULT_SLUG: str = PRESENTATIONS[0].slug
ALL_TAGS: tuple[str, ...] = tuple(sorted({tag for p in PRESENTATIONS for tag in p.tags}))


def get_presentation(slug: str) -> Presentation:
    """Return the presentation matching ``slug`` or raise ``ValueError``."""
    pres = _BY_SLUG.get(slug)
    if pres is None:
        raise ValueError(f"Unknown presentation slug: {slug!r}")
    return pres


def resolve_media_source(asset: MediaAsset, lang: str = "en") -> str:
    """Resolve a media asset's language-appropriate source string."""
    if isinstance(asset.source, dict):
        return asset.source.get(lang) or asset.source.get("en") or next(iter(asset.source.values()))
    return asset.source


def resolve_poster(asset: MediaAsset, lang: str = "en") -> str | None:
    """Resolve an optional poster URL for a video asset."""
    if asset.poster is None:
        return None
    if isinstance(asset.poster, dict):
        return asset.poster.get(lang) or asset.poster.get("en")
    return asset.poster


@lru_cache(maxsize=64)
def _read_marp_file(filename: str) -> str:
    return (CONTENT_DIR / filename).read_text(encoding="utf-8")


def load_marp_markdown(asset: MediaAsset, lang: str = "en") -> str:
    """Read a Marp Markdown deck from ``content/presentations/``."""
    if asset.kind != "marp":
        raise ValueError(f"Asset {asset.media_id!r} is kind {asset.kind!r}, not 'marp'")
    filename = resolve_media_source(asset, lang)
    return _read_marp_file(filename)


def filter_presentations(
    kind_filter: str = "all",
    *,
    tag: str = "",
) -> list[Presentation]:
    """Filter presentations by media kind (``all|pdf|marp|video``) and optional tag."""
    results: list[Presentation] = []
    for pres in PRESENTATIONS:
        if kind_filter != "all" and not any(a.kind == kind_filter for a in pres.media):
            continue
        if tag and tag not in pres.tags:
            continue
        results.append(pres)
    return results


def catalog_counts() -> dict[str, int]:
    """Return total and per-format counts for filter badges."""
    return {
        "all": len(PRESENTATIONS),
        "marp": len(filter_presentations("marp")),
        "pdf": len(filter_presentations("pdf")),
        "video": len(filter_presentations("video")),
    }
