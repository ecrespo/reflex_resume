"""Content of the home page (`/`): the profile summary and the main projects.

Text that differs by language is a `{"en": …, "es": …}` value (see `web/i18n.py`).

Every figure comes from the GitHub EDA behind `/dev-dashboard-stats` (bare
clones of `ecrespo` and `prismal-ai`, hand-written commits only, as of
`DATA_AS_OF`); every career fact comes from `web/resume_data.py`.
"""

from .dev_dashboard_data import DATA_AS_OF
from .packages_data import count

GITHUB_URL = "https://github.com/ecrespo"

# --------------------------------------------------------------------------- #
# Profile
# --------------------------------------------------------------------------- #

PROFILE_ROLE = {
    "en": "Software engineer · Python, data and AI agents",
    "es": "Ingeniero de software · Python, datos y agentes de IA",
}

PROFILE_SUMMARY = [
    {
        "en": (
            "Electrical engineer (Carabobo University, 2001) and backend developer, currently "
            "Software Engineer III at Asistensi Global Insurance. Two decades of Python across "
            "oil and gas, cloud and data engineering, business intelligence and insurtech."
        ),
        "es": (
            "Ingeniero electricista (Universidad de Carabobo, 2001) y desarrollador backend, "
            "actualmente Software Engineer III en Asistensi Global Insurance. Dos décadas de "
            "Python en petróleo y gas, ingeniería cloud y de datos, inteligencia de negocios e "
            "insurtech."
        ),
    },
    {
        "en": (
            "Today most of my work is agentic AI, developer tools and data visualization: a "
            "multi-agent framework on LangGraph, an agentic terminal in Go, a Markdown-to-video "
            "renderer with MCP and TTS (framedown), silverpoint (a charting library for React, "
            "Vue, Angular, Reflex and twelve hosts such as Power BI, Tableau and Jupyter), and "
            "Reflex components that bring React libraries to Python."
        ),
        "es": (
            "Hoy la mayor parte de mi trabajo es IA agéntica, herramientas de desarrollo y "
            "visualización de datos: un framework multiagente sobre LangGraph, una terminal "
            "agéntica en Go, un generador de video desde Markdown con MCP y TTS (framedown), "
            "silverpoint (una librería de gráficos para React, Vue, Angular, Reflex y doce hosts "
            "como Power BI, Tableau y Jupyter) y componentes de Reflex que llevan librerías de "
            "React a Python."
        ),
    },
]

PROFILE_STATS = [
    {
        "label": {"en": "Years of commits", "es": "Años de commits"},
        "value": {"en": "20.9", "es": "20,9"},
    },
    {
        "label": {"en": "Hand-written commits", "es": "Commits escritos a mano"},
        "value": {"en": "4,365", "es": "4.365"},
    },
    {"label": {"en": "Packages on PyPI", "es": "Paquetes en PyPI"}, "value": str(count("pypi"))},
    {"label": {"en": "Packages on npm", "es": "Paquetes en npm"}, "value": str(count("npm"))},
    {"label": {"en": "Certifications", "es": "Certificaciones"}, "value": "178"},
    {"label": {"en": "Notebooks", "es": "Notebooks"}, "value": "104"},
]

# --------------------------------------------------------------------------- #
# Main projects
# --------------------------------------------------------------------------- #

PROJECTS = [
    {
        "name": "Umbral",
        "tagline": {
            "en": "A local-first agentic terminal in Go.",
            "es": "Una terminal agéntica local-first en Go.",
        },
        "tags": ["Go", "MCP", "Anthropic SDK", "OpenAI SDK", "SQLite"],
        "facts": [
            {
                "en": "452 commits in 86 days (September–December 2026), 294 touching tests",
                "es": "452 commits en 86 días (septiembre–diciembre de 2026), 294 con cambios en pruebas",
            },
            {
                "en": "190 merge commits: every change lands through a branch",
                "es": "190 commits de merge: cada cambio entra por una rama",
            },
            {
                "en": "Speaks MCP and both the Anthropic and OpenAI SDKs; v0.1.0 release candidates tagged",
                "es": "Habla MCP y los SDK de Anthropic y de OpenAI; candidatos a versión v0.1.0 etiquetados",
            },
        ],
        "links": [("GitHub", f"{GITHUB_URL}/umbral")],
    },
    {
        "name": "Prismal AI",
        "tagline": {
            "en": "Prism-inspired multi-agent orchestration framework built on LangGraph. Security-first.",
            "es": "Framework de orquestación multiagente inspirado en un prisma, construido sobre LangGraph. La seguridad primero.",
        },
        "tags": ["Python", "LangGraph", "LangChain", "MCP", "FastAPI", "Polars", "DuckDB"],
        "facts": [
            {
                "en": "Eight repositories: core, server, SDK, TUI, webchat, dashboard, chatbot, notebooks",
                "es": "Ocho repositorios: núcleo, servidor, SDK, TUI, webchat, dashboard, chatbot, notebooks",
            },
            {
                "en": "635 commits since February 2026, 393 of them touching tests",
                "es": "635 commits desde febrero de 2026, 393 de ellos con cambios en pruebas",
            },
            {
                "en": "32 tagged releases, five packages on PyPI and 74 example notebooks",
                "es": "32 versiones etiquetadas, cinco paquetes en PyPI y 74 notebooks de ejemplo",
            },
        ],
        "links": [
            ("GitHub", "https://github.com/prismal-ai"),
            ("PyPI", "https://pypi.org/project/prismal-ai/"),
        ],
    },
    {
        "name": "Vigia EEW",
        "tagline": {
            "en": "Real-time earthquake early-warning desktop agent for Linux, Windows and macOS.",
            "es": "Agente de escritorio de alerta sísmica temprana en tiempo real para Linux, Windows y macOS.",
        },
        "tags": ["Python", "WebSocket", "REST", "Pydantic", "PyInstaller"],
        "facts": [
            {
                "en": "WebSocket push from EMSC with a REST fallback to USGS; alerts that cannot be dismissed",
                "es": "Avisos por WebSocket del EMSC con respaldo REST del USGS; alertas que no se pueden descartar",
            },
            {
                "en": "133 commits, 14 tagged releases, 91 commits touching tests",
                "es": "133 commits, 14 versiones etiquetadas, 91 commits con cambios en pruebas",
            },
            {
                "en": "Version 1.1.0 on PyPI, with .deb, .rpm, AppImage, .dmg and .exe installers",
                "es": "Versión 1.1.0 en PyPI, con instaladores .deb, .rpm, AppImage, .dmg y .exe",
            },
        ],
        "links": [
            ("GitHub", f"{GITHUB_URL}/vigia-eew"),
            ("PyPI", "https://pypi.org/project/vigia-eew/"),
        ],
    },
    {
        "name": "Silverpoint",
        "tagline": {
            "en": "Charts for React, Vue, Angular and Reflex drawn in the manner of a Renaissance silverpoint drawing, embeddable in twelve hosts.",
            "es": "Gráficos para React, Vue, Angular y Reflex trazados a la manera de un dibujo renacentista a punta de plata, embebibles en doce hosts.",
        },
        "tags": ["TypeScript", "React", "Vue", "Angular", "Reflex", "MCP"],
        "facts": [
            {
                "en": "367 commits in 78 days across ten repositories (September–November 2026)",
                "es": "367 commits en 78 días en diez repositorios (septiembre–noviembre de 2026)",
            },
            {
                "en": "Ten npm packages under @silverpoint, version 0.11.2, with an MCP server for AI assistants",
                "es": "Diez paquetes de npm bajo @silverpoint, versión 0.11.2, con un servidor MCP para asistentes de IA",
            },
            {
                "en": "Hosts: Python, Jupyter, Databricks, Flask, Django, KNIME, n8n, Superset, Plone, Power BI and Tableau",
                "es": "Hosts: Python, Jupyter, Databricks, Flask, Django, KNIME, n8n, Superset, Plone, Power BI y Tableau",
            },
        ],
        "links": [
            ({"en": "Site", "es": "Sitio"}, "https://silverpointweb.vercel.app/"),
            ("GitHub", "https://github.com/ecrespo/silverpoint"),
            ("npm", "https://www.npmjs.com/org/silverpoint"),
        ],
    },
    {
        "name": "Framedown",
        "tagline": {
            "en": "Write Markdown, render video: Marp-style scenes with animation, TTS narration and multilingual subtitles.",
            "es": "Escribe Markdown, renderiza video: escenas estilo Marp con animación, narración TTS y subtítulos multilingües.",
        },
        "tags": ["Python", "Markdown", "MCP", "Pydantic", "Textual", "Docker"],
        "facts": [
            {
                "en": "250 commits in 8 days (November–December 2026), 157 of them touching tests",
                "es": "250 commits en 8 días (noviembre–diciembre de 2026), 157 de ellos con cambios en pruebas",
            },
            {
                "en": "Two packages on PyPI (framedown and framedown-kokoro, v0.1.1) and 2 tagged releases",
                "es": "Dos paquetes en PyPI (framedown y framedown-kokoro, v0.1.1) y 2 versiones etiquetadas",
            },
            {
                "en": "Ships an MCP server and agent skill for automated video generation",
                "es": "Incluye un servidor MCP y una agent skill para generación automatizada de video",
            },
        ],
        "links": [
            ("GitHub", f"{GITHUB_URL}/framedown"),
            ("PyPI", "https://pypi.org/project/framedown/"),
        ],
    },
    {
        "name": "Reflex agent stack",
        "tagline": {
            "en": "AI agents in pure Python with Reflex: the UI, the MCP host and the observability.",
            "es": "Agentes de IA en Python puro con Reflex: la interfaz, el host MCP y la observabilidad.",
        },
        "tags": ["Python", "Reflex", "AG-UI", "MCP", "LangGraph", "OpenTelemetry"],
        "facts": [
            {
                "en": "reflex-agentkit: an AG-UI client with streaming chat, tool-call cards and human-in-the-loop approval",
                "es": "reflex-agentkit: un cliente AG-UI con chat en streaming, tarjetas de herramientas y aprobación humana",
            },
            {
                "en": "reflex-mcphost: an open MCP host; reflex-agentlens: self-hosted tracing for agents",
                "es": "reflex-mcphost: un host MCP abierto; reflex-agentlens: trazas autoalojadas para agentes",
            },
            {
                "en": "409 commits (October–November 2026), 249 of them touching tests",
                "es": "409 commits (octubre–noviembre de 2026), 249 de ellos con cambios en pruebas",
            },
        ],
        "links": [
            ("GitHub", f"{GITHUB_URL}/reflex-agentkit"),
            ("PyPI", "https://pypi.org/project/reflex-agentkit/"),
        ],
    },
    {
        "name": "LangChain",
        "tagline": {
            "en": "LLM applications with LangChain: local models, agents and APIs.",
            "es": "Aplicaciones de LLM con LangChain: modelos locales, agentes y APIs.",
        },
        "tags": ["LangChain", "Ollama", "CrewAI", "FastAPI"],
        "facts": [
            {
                "en": "langchain_tutorials: hands-on LangChain exercises",
                "es": "langchain_tutorials: ejercicios prácticos de LangChain",
            },
            {
                "en": "fastapi_ollama_langchain: an LLM service on FastAPI and Ollama",
                "es": "fastapi_ollama_langchain: un servicio de LLM con FastAPI y Ollama",
            },
            {
                "en": "crewai_ollama_langchain: CrewAI agents on local models",
                "es": "crewai_ollama_langchain: agentes de CrewAI con modelos locales",
            },
        ],
        "links": [("GitHub", f"{GITHUB_URL}?tab=repositories&q=langchain")],
    },
    {
        "name": "LangGraph",
        "tagline": {
            "en": "Stateful agents and graphs with LangGraph, from notebooks to apps.",
            "es": "Agentes y grafos con estado en LangGraph, de los notebooks a las aplicaciones.",
        },
        "tags": ["LangGraph", "MCP", "Reflex", "Jupyter"],
        "facts": [
            {"en": "Langgraph_tutorials: 30 notebooks", "es": "Langgraph_tutorials: 30 notebooks"},
            {
                "en": "recruitment_agency: a LangGraph app that screens candidates by profile, with a Reflex UI",
                "es": "recruitment_agency: una app de LangGraph que evalúa candidatos por perfil, con interfaz en Reflex",
            },
            {
                "en": "onlyVans: a data-analysis agent with a Reflex chatbot; demo_mcp_agent: a LangGraph agent over MCP",
                "es": "onlyVans: un agente de análisis de datos con un chatbot en Reflex; demo_mcp_agent: un agente de LangGraph sobre MCP",
            },
        ],
        "links": [("GitHub", f"{GITHUB_URL}/Langgraph_tutorials")],
    },
]

# Shown in order of impact on Dev Dashboard Stats.
_ORDER = [
    "Prismal AI",
    "Umbral",
    "Silverpoint",
    "Framedown",
    "Reflex agent stack",
    "Vigia EEW",
    "LangChain",
    "LangGraph",
]
PROJECTS.sort(key=lambda project: _ORDER.index(project["name"]))

# --------------------------------------------------------------------------- #
# Activity of the main projects — sparkline_rows: [{"name", "readout", "points"}]
# Hand-written commits per month, January 2024 to December 2026.
# --------------------------------------------------------------------------- #

_MONTHLY = {
    "Prismal AI": [0] * 25 + [92, 119, 52, 59, 102, 44, 0, 0, 85, 82, 0],
    "Umbral": [0] * 32 + [99, 177, 60, 116],
    "Silverpoint": [0] * 32 + [134, 115, 118, 0],
    "Framedown": [0] * 34 + [236, 14],
    "Reflex agent stack": [0] * 33 + [298, 111, 0],
    "Vigia EEW": [0] * 29 + [7, 40, 0, 64, 6, 16, 0],
    "LangChain": [0, 0, 8] + [0] * 15 + [1] + [0] * 7 + [6, 2] + [0] * 8,
    "LangGraph": [0] * 24 + [9, 2, 0, 2, 7, 0, 0, 0, 0, 0, 0, 0],
}

PROJECT_ACTIVITY = [
    {"name": name, "readout": f"{sum(points):,} commits", "points": points}
    for name, points in _MONTHLY.items()
]

ACTIVITY_SPAN = {"en": "January 2024 – December 2026", "es": "enero de 2024 – diciembre de 2026"}

__all__ = [
    "ACTIVITY_SPAN",
    "DATA_AS_OF",
    "GITHUB_URL",
    "PROFILE_ROLE",
    "PROFILE_STATS",
    "PROFILE_SUMMARY",
    "PROJECT_ACTIVITY",
    "PROJECTS",
]
