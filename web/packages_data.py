"""Packages shown on the Portfolio page's "Packages" section (`/portfolio#packages`).

`web/data/packages.json` is written by `utils/fetch_packages.py` from PyPI (user `seraph13`), npm
(maintainer `ecrespo`, the `@silverpoint` organisation included) and the GitHub releases of the
packages that are on no registry. It is loaded at import time: no registry is called at render
time. The English summary is the registry's own (`SUMMARIES_EN` overrides a few); the Spanish one
is `SUMMARIES_ES`, keyed by `registry:name`.
"""

import json
from pathlib import Path

_DATA = json.loads((Path(__file__).resolve().parent / "data" / "packages.json").read_text())

DATA_AS_OF: str = _DATA["as_of"]

REGISTRIES = [
    {
        "id": "pypi",
        "title": "PyPI",
        "account": "seraph13",
        "url": "https://pypi.org/user/seraph13/",
    },
    {
        "id": "npm",
        "title": "npm",
        "account": "ecrespo · @silverpoint",
        "url": "https://www.npmjs.com/~ecrespo",
    },
    {
        "id": "github",
        "title": {"en": "GitHub releases", "es": "Releases de GitHub"},
        "account": "ecrespo",
        "url": "https://github.com/ecrespo",
    },
]

# Families, in display order: what a package belongs to.
FAMILIES = {
    "silverpoint": {"en": "silverpoint", "es": "silverpoint"},
    "prismal": {"en": "Prismal", "es": "Prismal"},
    "apps": {"en": "Apps & tools", "es": "Apps y herramientas"},
    "reflex": {"en": "Reflex component", "es": "Componente de Reflex"},
}

_APPS = {
    "framedown",
    "framedown-kokoro",
    "vigia-eew",
    "skills",
    "reflex-agentkit",
    "reflex-mcphost",
    "reflex-chatbot",
}


def family(package: dict) -> str:
    name = package["name"]
    if "silverpoint" in name and name != "reflex-silverpoint-react":
        return "silverpoint"
    if name.startswith("prismal"):
        return "prismal"
    if name in _APPS:
        return "apps"
    return "reflex"


def _order(package: dict) -> tuple:
    # By family, then the most recently released first.
    return (list(FAMILIES).index(family(package)), -int(package["released"].replace("-", "")))


PACKAGES: list[dict] = sorted(_DATA["packages"], key=_order)

# Registry summaries that are missing or not in English.
SUMMARIES_EN = {
    "github:skills": (
        "Seven Agent Skills for software-engineering workflows: architecture evaluation, "
        "scaffolding, reviews and more."
    ),
}

SUMMARIES_ES = {
    # PyPI
    "pypi:collective.silverpoint": (
        "Gráficos de silverpoint como contenido de Plone: un tipo Chart con una vista para "
        "Classic UI."
    ),
    "pypi:framedown": (
        "Escribe Markdown, renderiza video: escenas estilo Marp a MP4/WebM/GIF con animación, "
        "narración TTS, subtítulos multilingües y servidor MCP."
    ),
    "pypi:framedown-kokoro": "Motor de síntesis de voz Kokoro TTS para framedown.",
    "pypi:prismal-ai": (
        "Framework de orquestación multiagente inspirado en un prisma, construido sobre "
        "LangGraph: la seguridad primero, agnóstico del proveedor y componible."
    ),
    "pypi:prismal-ai-sdk": "Cliente tipado en Python (REST + SSE, JSON-RPC A2A) para prismal-server.",
    "pypi:prismal-server": (
        "Host de referencia del motor de agentes prismal: un proceso FastAPI/ASGI ligero que "
        "sirve prismal por REST/SSE."
    ),
    "pypi:prismal-tui": (
        "Interfaz de terminal (Textual) para prismal-server, construida solo sobre prismal-sdk."
    ),
    "pypi:prismal-webchat": "Chat web embebible (BFF en Reflex) para el ecosistema prismal.",
    "pypi:reflex-agentkit": (
        "La capa de interfaz de producción para agentes de IA en Python, construida sobre "
        "Reflex y el protocolo AG-UI."
    ),
    "pypi:reflex-ant-design": "Componentes React de Ant Design (antd) como componentes de Reflex.",
    "pypi:reflex-assistant-ui": (
        "Componentes de chat de assistant-ui para Reflex: hilos en streaming, markdown, "
        "llamadas a herramientas, ramas y varias conversaciones."
    ),
    "pypi:reflex-blossom-carousel": (
        "Blossom Carousel para Reflex: un carrusel con desplazamiento nativo y arrastre con el "
        "puntero."
    ),
    "pypi:reflex-charts": "Chart.js (vía react-chartjs-2) como componente de Reflex, desde Python puro.",
    "pypi:reflex-chatbot": (
        "Chatbot en Reflex (reflex-assistant-ui) para Ollama, LM Studio, llama.cpp, OpenRouter "
        "y OmniRoute."
    ),
    "pypi:reflex-google-analytics-reactjs": (
        "Google Analytics 4 para Reflex con react-ga4: archivo de configuración, páginas vistas "
        "automáticas y modo de consentimiento v2."
    ),
    "pypi:reflex-gravityui-graph": (
        "@gravity-ui/graph para Reflex: grafos, diagramas de flujo y editores de nodos de alto "
        "rendimiento en canvas."
    ),
    "pypi:reflex-hairline": (
        "Las treinta y tres figuras isométricas de líneas de Hairline, que responden al puntero, "
        "como componentes de Reflex."
    ),
    "pypi:reflex-icd11ect": (
        "Herramientas de clasificación integradas CIE-11 de la OMS para Reflex: búsqueda y "
        "codificación de diagnósticos."
    ),
    "pypi:reflex-jupyter-renderer-react": (
        "Componente de Reflex que muestra notebooks de Jupyter (.ipynb) con jupyter-renderer-react, "
        "desde Python puro."
    ),
    "pypi:reflex-knightlab-timeline": (
        "TimelineJS de Knight Lab para Reflex: líneas de tiempo interactivas para contar "
        "historias, desde Python puro."
    ),
    "pypi:reflex-map3d": (
        "Genera una ciudad 3D real a partir de OpenStreetMap en Reflex: un port de "
        "cartesiancs/map3d a React Three Fiber."
    ),
    "pypi:reflex-mapcn": (
        "Mapas de mapcn (MapLibre GL) para Reflex: marcadores, popups, controles, rutas, arcos y "
        "capas GeoJSON."
    ),
    "pypi:reflex-mapgl-maplibre": (
        "react-map-gl (MapLibre) para Reflex: mapas interactivos de MapLibre GL JS en Python puro."
    ),
    "pypi:reflex-mcphost": (
        "Un host MCP abierto hecho con Reflex: conecta servidores MCP, explora e invoca sus "
        "herramientas, recursos y prompts."
    ),
    "pypi:reflex-mermaidjs": (
        "Mermaid para Reflex: diagramas de flujo, de secuencia, de clases, ER, Gantt, mapas "
        "mentales y más de 30 tipos."
    ),
    "pypi:reflex-monocharts": (
        "Tarjetas de gráficos monocromáticas y redondeadas para Reflex: un port en Python del "
        "sistema de diseño Monocharts."
    ),
    "pypi:reflex-niivue": (
        "NiiVue para Reflex: el visor WebGL2 de imágenes médicas (NIfTI, NRRD, DICOM, mallas, "
        "tractografía)."
    ),
    "pypi:reflex-nivo": (
        "Todos los gráficos de nivo (barras, líneas, sectores, sankey, treemap, coropletas…, 51 "
        "componentes) para Reflex."
    ),
    "pypi:reflex-nninteractive-viewer": (
        "El visor WebGL2 de imágenes médicas del agente nnInteractive (cortes de NiiVue y vista "
        "3D) para Reflex."
    ),
    "pypi:reflex-ohif-viewer": "Componentes de visualización DICOM de OHIF Viewer y Cornerstone3D para Reflex.",
    "pypi:reflex-pdfslick": (
        "PDFSlick (PDF.js + Zustand) para Reflex: visualiza documentos PDF e interactúa con "
        "ellos desde Python puro."
    ),
    "pypi:reflex-perspective": (
        "Perspective para Reflex: un visor analítico en WebAssembly (tabla + gráficos WebGL) "
        "para datos grandes y en streaming."
    ),
    "pypi:reflex-plasma-ui": (
        "Plasma UI para Reflex: paneles líquidos en WebGL que se fusionan al tocarse y refractan "
        "lo que tienen detrás."
    ),
    "pypi:reflex-pragmatic-drag-and-drop": (
        "Pragmatic drag and drop de Atlassian para Reflex: listas ordenables y tableros Kanban "
        "en Python puro."
    ),
    "pypi:reflex-react-github-calendar": (
        "react-github-calendar v5 para Reflex: el mapa de calor de contribuciones de GitHub, con "
        "temas y tamaños."
    ),
    "pypi:reflex-react-globe-gl": (
        "react-globe.gl para Reflex: datos sobre un globo 3D (puntos, arcos, polígonos, rutas, "
        "mapas de calor y hexágonos)."
    ),
    "pypi:reflex-react-joyride": (
        "react-joyride para Reflex: recorridos guiados y tutoriales de bienvenida para tus "
        "aplicaciones."
    ),
    "pypi:reflex-react-player": (
        "react-player v3 para Reflex: YouTube, Vimeo, Wistia, HLS, DASH, Mux, Spotify, Twitch y "
        "más."
    ),
    "pypi:reflex-reactbits": (
        "React Bits para Reflex: más de 200 efectos de texto animado, fondos, componentes y "
        "microinteracciones."
    ),
    "pypi:reflex-resium": (
        "Resium (Cesium para React) en Reflex: globos y mapas 3D, entidades y 3D Tiles en Python "
        "puro."
    ),
    "pypi:reflex-rosencharts": (
        "Port de la librería de gráficos rosencharts (D3.js + Tailwind) a Reflex, desde Python "
        "puro."
    ),
    "pypi:reflex-schedule-x": (
        "El calendario de eventos Schedule-X para Reflex: vistas de día, semana, mes y lista, "
        "con plugins."
    ),
    "pypi:reflex-silverpoint-react": (
        "Los 60 gráficos de silverpoint, el Dashboard, 38 componentes de interfaz, paletas y una "
        "línea de tiempo para Reflex."
    ),
    "pypi:reflex-tanstack-charts": (
        "TanStack Charts para Reflex: una gramática de gráficos SVG tipada y modular."
    ),
    "pypi:reflex-threejs": "React Three Fiber y drei (three.js) como componentes de Reflex.",
    "pypi:reflex-vercel-analytics": (
        "Vercel Web Analytics para Reflex con @vercel/analytics: archivo de configuración y "
        "páginas vistas automáticas por ruta."
    ),
    "pypi:reflex-xtermjs": (
        "El emulador de terminal xterm.js como componente de Reflex, con addons y un backend PTY "
        "por WebSocket opcional."
    ),
    "pypi:reflex-xyflow": (
        "xyflow / React Flow (@xyflow/react) para Reflex: interfaces de nodos, diagramas de flujo "
        "y editores."
    ),
    "pypi:silverpoint": (
        "Gráficos de silverpoint desde Python: notebooks, Flask, Django y HTML estático, "
        "dibujados por el archivo autónomo de la librería."
    ),
    "pypi:vigia-eew": (
        "Agente de escritorio de alerta sísmica en tiempo real, imposible de ignorar (avisos del "
        "EMSC con respaldo del USGS)."
    ),
    # npm
    "npm:@silverpoint/angular": (
        "Adaptador de silverpoint para Angular: componentes standalone, con signal inputs y "
        "OnPush, en Angular Package Format."
    ),
    "npm:@silverpoint/core": (
        "Geometría, escalas, interacción y la interfaz Inker de silverpoint. Sin DOM ni framework."
    ),
    "npm:@silverpoint/embed": (
        "Gráficos de silverpoint para hosts: cualquier gráfico a partir de una especificación "
        "JSON, en servidor, en una página o en una herramienta de BI."
    ),
    "npm:@silverpoint/fonts": (
        "Opcional. EB Garamond autoalojada (400, 500 y 400 cursiva, subconjunto latino) y sus "
        "reglas @font-face."
    ),
    "npm:@silverpoint/grounds": (
        "Los estilos base declarativos de silverpoint: tokens, entintadores y la hoja de estilos."
    ),
    "npm:@silverpoint/marp": (
        "Presentaciones en Markdown de Marp/Marpit con el estilo de silverpoint: el motor, el "
        "tema y los gráficos."
    ),
    "npm:@silverpoint/mcp": (
        "Un servidor MCP para silverpoint: el catálogo como herramientas y recursos, un "
        "recomendador de gráficos y generación de código."
    ),
    "npm:@silverpoint/react": (
        "Adaptador de silverpoint para React: traduce la geometría del núcleo a JSX, y nada más."
    ),
    "npm:@silverpoint/tailwind": (
        "Opcional. Un preset de Tailwind 4 que nombra las variables públicas --sp- de "
        "silverpoint como tokens del tema."
    ),
    "npm:@silverpoint/vue": (
        "Adaptador de silverpoint para Vue 3: componentes con <script setup> que traducen la "
        "geometría del núcleo."
    ),
    "npm:n8n-nodes-silverpoint": (
        "Nodo de la comunidad para n8n que dibuja gráficos de silverpoint a partir de los "
        "elementos de un flujo, como SVG o HTML."
    ),
    "npm:superset-plugin-chart-silverpoint": (
        "Plugins de Apache Superset que dibujan gráficos de silverpoint: un tipo de "
        "visualización por gráfico."
    ),
    "npm:volto-silverpoint": (
        "Un bloque de Volto que dibuja gráficos de silverpoint a partir de una tabla pegada, "
        "subida o referenciada."
    ),
    # GitHub releases
    "github:silverpoint-powerbi": (
        "Visual personalizado de Power BI que dibuja gráficos de silverpoint a partir de los "
        "campos del informe."
    ),
    "github:silverpoint-tableau": (
        "Extensiones de visualización de Tableau que dibujan gráficos de silverpoint en una hoja."
    ),
    "github:silverpoint-knime": (
        "Extensión de KNIME Analytics Platform: nodos de vista que dibujan gráficos de "
        "silverpoint a partir de una tabla."
    ),
    "github:skills": (
        "Siete Agent Skills para flujos de ingeniería de software: evaluación de arquitectura, "
        "scaffolding, revisiones y más."
    ),
}

# What a GitHub-only package ships, in Spanish (the English text is the JSON's `kind`).
KINDS_ES = {
    "Power BI custom visual (.pbiviz)": "Visual personalizado de Power BI (.pbiviz)",
    "Tableau viz extensions (.trex)": "Extensiones de visualización de Tableau (.trex)",
    "KNIME extension (update site)": "Extensión de KNIME (sitio de actualización)",
    "Agent Skills (.skill)": "Agent Skills (.skill)",
}


def key(package: dict) -> str:
    return f"{package['registry']}:{package['name']}"


def summary(package: dict, lang: str) -> str:
    texts = SUMMARIES_ES if lang == "es" else SUMMARIES_EN
    return texts.get(key(package)) or package["summary"]


def count(registry: str) -> int:
    return sum(p["registry"] == registry for p in PACKAGES)
