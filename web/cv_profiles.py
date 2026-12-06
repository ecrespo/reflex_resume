"""Role definitions for the dynamic, role-tailored CV generator (`specs/dynamic-cv-generator.md`).

Each profile maps a URL/filename slug to a canonical Dev Dashboard profile,
bilingual headline and executive summary, prioritized skill categories,
highlighted packages/projects, and section budgets.
"""

from __future__ import annotations

OPTIONAL_SECTIONS: tuple[str, ...] = (
    "summary",
    "evidence",
    "skills",
    "experience",
    "projects",
    "packages",
    "certifications",
    "education",
    "publications",
)

# Default sections keep every role within a crisp 2-page ATS budget.
DEFAULT_SECTIONS: tuple[str, ...] = (
    "summary",
    "evidence",
    "skills",
    "experience",
    "projects",
    "packages",
    "certifications",
    "education",
)

SECTION_LABELS: dict[str, dict[str, str]] = {
    "summary": {"en": "Professional Summary", "es": "Resumen profesional"},
    "evidence": {"en": "Engineering Evidence", "es": "Evidencia de ingeniería"},
    "skills": {"en": "Technical Skills", "es": "Habilidades técnicas"},
    "experience": {"en": "Professional Experience", "es": "Experiencia profesional"},
    "projects": {
        "en": "Selected Projects & Open Source",
        "es": "Proyectos destacados y código abierto",
    },
    "packages": {"en": "Published Packages", "es": "Paquetes publicados"},
    "certifications": {"en": "Selected Certifications", "es": "Certificaciones destacadas"},
    "education": {"en": "Education & Languages", "es": "Educación e idiomas"},
    "publications": {"en": "Selected Technical Writing", "es": "Publicaciones técnicas"},
}

CV_PROFILES: tuple[dict, ...] = (
    {
        "slug": "forward-deployed-engineer",
        "profile": "Forward Deployed Engineer",
        "priority": "P1",
        "title": {
            "en": "Forward Deployed Engineer · AI Systems & Full-Stack Delivery",
            "es": "Forward Deployed Engineer · Sistemas de IA y entrega end-to-end",
        },
        "short_label": {
            "en": "Forward Deployed Engineer",
            "es": "Forward Deployed Engineer",
        },
        "summary": {
            "en": (
                "Senior Software & Forward Deployed Engineer with 20+ years of experience shipping "
                "end-to-end production systems across InsurTech, cloud/data platforms and agentic AI. "
                "Combines backend APIs (Python/Go), interactive UIs, MCP/LLM integrations and cloud "
                "delivery (AWS, Docker, Vercel, Railway) to take high-ambiguity workflows from "
                "prototype to measurable production impact."
            ),
            "es": (
                "Ingeniero de software sénior y Forward Deployed Engineer con más de 20 años "
                "entregando sistemas en producción de punta a punta en InsurTech, plataformas "
                "cloud/datos e IA agéntica. Combina APIs backend (Python/Go), interfaces interactivas, "
                "integraciones MCP/LLM y despliegue en la nube (AWS, Docker, Vercel, Railway) para "
                "llevar flujos complejos del prototipo a producción con impacto medible."
            ),
        },
        "skill_categories": (
            "IA",
            "Programming",
            "Web development",
            "Developer tooling & QA",
            "Containers",
            "Serverless Development",
            "Database Engine",
        ),
        "package_families": ("prismal", "apps", "silverpoint", "reflex"),
        "featured_packages": (
            "pypi:prismal-ai",
            "pypi:prismal-server",
            "pypi:framedown",
            "pypi:reflex-agentkit",
            "pypi:reflex-mcphost",
            "pypi:vigia-eew",
        ),
        "project_boost": (
            "Prismal ecosystem",
            "umbral",
            "framedown",
            "reflex-agentkit",
            "reflex-mcphost",
            "vigia-eew",
        ),
        "exp_limit": 5,
        "project_limit": 5,
        "cert_limit": 6,
        "blog_keywords": ("framedown", "silverpoint", "docker", "fastapi", "aws", "mcp"),
    },
    {
        "slug": "ai-engineer",
        "profile": "AI Engineer",
        "priority": "P1",
        "title": {
            "en": "Senior AI Engineer · Agentic Systems, LangGraph & MCP",
            "es": "Ingeniero de IA Sénior · Sistemas agénticos, LangGraph y MCP",
        },
        "short_label": {"en": "AI Engineer", "es": "Ingeniero de IA"},
        "summary": {
            "en": (
                "Senior AI & Python Engineer with 20+ years in software engineering, focused on "
                "production multi-agent orchestration (LangGraph, LangChain), Model Context Protocol "
                "(MCP) servers/hosts, GenAI observability (OpenTelemetry) and automated media/RAG "
                "pipelines. Author of Prismal AI, Umbral (Go agentic terminal), Framedown and "
                "pure-Python Reflex agent UI tooling."
            ),
            "es": (
                "Ingeniero de IA y Python sénior con más de 20 años en ingeniería de software, "
                "enfocado en orquestación multiagente en producción (LangGraph, LangChain), "
                "servidores y hosts Model Context Protocol (MCP), observabilidad GenAI "
                "(OpenTelemetry) y pipelines automatizados de RAG y video/TTS. Autor de Prismal AI, "
                "Umbral, Framedown y el stack de agentes para Reflex."
            ),
        },
        "skill_categories": (
            "IA",
            "Programming",
            "Deep Learning",
            "Machine Learning",
            "Developer tooling & QA",
            "Database Engine",
            "Containers",
        ),
        "package_families": ("prismal", "apps", "reflex"),
        "featured_packages": (
            "pypi:prismal-ai",
            "pypi:prismal-server",
            "pypi:prismal-ai-sdk",
            "pypi:framedown",
            "pypi:framedown-kokoro",
            "pypi:reflex-agentkit",
            "pypi:reflex-mcphost",
        ),
        "project_boost": (
            "Prismal ecosystem",
            "umbral",
            "framedown",
            "reflex-agentlens",
            "reflex-agentkit",
            "reflex-mcphost",
        ),
        "exp_limit": 4,
        "project_limit": 5,
        "cert_limit": 6,
        "blog_keywords": ("framedown", "langgraph", "langchain", "ia", "openai", "nlp"),
    },
    {
        "slug": "backend-engineer",
        "profile": "Backend Engineer",
        "priority": "P1",
        "title": {
            "en": "Senior Backend Engineer · Python, Go, FastAPI, Django & AWS",
            "es": "Ingeniero Backend Sénior · Python, Go, FastAPI, Django y AWS",
        },
        "short_label": {"en": "Backend Engineer", "es": "Ingeniero backend"},
        "summary": {
            "en": (
                "Senior Backend Engineer with 20+ years building resilient REST, WebSocket and SSE "
                "APIs, serverless AWS architectures and clean-code Python/Go services. Proven impact "
                "in InsurTech emergency systems (Asistensi), banking/enterprise data lakes "
                "(Escala24x7) and tested open-source servers, SDKs and desktop daemons."
            ),
            "es": (
                "Ingeniero backend sénior con más de 20 años construyendo APIs resilientes REST, "
                "WebSocket y SSE, arquitecturas serverless en AWS y servicios en Python/Go con "
                "código limpio. Impacto demostrado en sistemas médicos de emergencia (Asistensi), "
                "data lakes bancarios (Escala24x7) y servidores, SDKs y agentes open-source."
            ),
        },
        "skill_categories": (
            "Programming",
            "Web development",
            "Database Engine",
            "Developer tooling & QA",
            "Serverless Development",
            "Containers",
            "Model deployment",
        ),
        "package_families": ("prismal", "apps", "reflex"),
        "featured_packages": (
            "pypi:prismal-server",
            "pypi:prismal-ai-sdk",
            "pypi:prismal-ai",
            "pypi:vigia-eew",
            "pypi:framedown",
            "pypi:reflex-mcphost",
        ),
        "project_boost": (
            "Prismal ecosystem",
            "umbral",
            "vigia-eew",
            "framedown",
            "reflex-agentlens",
            "reflex-agentkit",
        ),
        "exp_limit": 6,
        "project_limit": 5,
        "cert_limit": 6,
        "blog_keywords": ("fastapi", "django", "docker", "api", "postgresql", "python"),
    },
    {
        "slug": "full-stack-engineer",
        "profile": "Full-stack Engineer",
        "priority": "P1",
        "title": {
            "en": "Senior Full-Stack Engineer · Python, Reflex, React, TypeScript & Data Viz",
            "es": "Ingeniero Full-Stack Sénior · Python, Reflex, React, TypeScript y visualización",
        },
        "short_label": {"en": "Full-stack Engineer", "es": "Ingeniero full-stack"},
        "summary": {
            "en": (
                "Senior Full-Stack & Visualization Engineer with 20+ years in Python and modern "
                "frontend ecosystems (React, TypeScript, Vue, Angular, Tailwind CSS, Reflex). "
                "Creator of Silverpoint (60-chart library across 12 hosts) and 37+ open-source "
                "Reflex component packages published on PyPI and npm."
            ),
            "es": (
                "Ingeniero full-stack y de visualización sénior con más de 20 años en Python y "
                "ecosistemas frontend modernos (React, TypeScript, Vue, Angular, Tailwind CSS, "
                "Reflex). Creador de Silverpoint (librería de 60 gráficos en 12 hosts) y más de 37 "
                "componentes open-source de Reflex publicados en PyPI y npm."
            ),
        },
        "skill_categories": (
            "Web development",
            "Data visualization",
            "Dashboard",
            "Programming",
            "Developer tooling & QA",
            "Containers",
            "Database Engine",
        ),
        "package_families": ("silverpoint", "reflex", "apps", "prismal"),
        "featured_packages": (
            "npm:@silverpoint/core",
            "npm:@silverpoint/react",
            "npm:@silverpoint/embed",
            "pypi:reflex-silverpoint-react",
            "pypi:reflex-agentkit",
            "pypi:reflex-nivo",
        ),
        "project_boost": (
            "Silverpoint ecosystem",
            "Reflex component suite",
            "reflex-agentkit",
            "reflex_resume",
            "Prismal ecosystem",
        ),
        "exp_limit": 5,
        "project_limit": 5,
        "cert_limit": 6,
        "blog_keywords": ("silverpoint", "reflex", "visualizaci", "framedown", "plotly"),
    },
    {
        "slug": "data-engineer-scientist",
        "profile": "Data Engineer / Scientist",
        "priority": "P2",
        "title": {
            "en": "Senior Data Engineer & Data Scientist · Python, SQL, AWS, Polars & DuckDB",
            "es": "Ingeniero y Científico de Datos Sénior · Python, SQL, AWS, Polars y DuckDB",
        },
        "short_label": {
            "en": "Data Engineer / Scientist",
            "es": "Ingeniero / científico de datos",
        },
        "summary": {
            "en": (
                "Senior Data Engineer & Data Scientist with 20+ years in Python and analytical "
                "engineering across banking, retail BI, InsurTech and energy. Experienced building "
                "AWS data lakes (Athena, Glue, Redshift), Polars/DuckDB/PySpark pipelines, "
                "predictive models and BI visualization extensions for Power BI, Tableau, KNIME "
                "and Databricks."
            ),
            "es": (
                "Ingeniero y científico de datos sénior con más de 20 años en Python e ingeniería "
                "analítica en banca, BI retail, InsurTech y energía. Experiencia construyendo data "
                "lakes en AWS (Athena, Glue, Redshift), pipelines con Polars/DuckDB/PySpark, "
                "modelos predictivos y extensiones de visualización para Power BI, Tableau, KNIME "
                "y Databricks."
            ),
        },
        "skill_categories": (
            "Data processing/wrangling",
            "Data visualization",
            "Database Engine",
            "Machine Learning",
            "Low code tools",
            "Dashboard",
            "Serverless Development",
        ),
        "package_families": ("silverpoint", "prismal", "reflex", "apps"),
        "featured_packages": (
            "pypi:silverpoint",
            "github:silverpoint-powerbi",
            "github:silverpoint-tableau",
            "github:silverpoint-knime",
            "npm:superset-plugin-chart-silverpoint",
            "pypi:reflex-perspective",
        ),
        "project_boost": (
            "Silverpoint ecosystem",
            "Prismal ecosystem",
            "framedown",
            "Reflex component suite",
            "LangChain / LangGraph labs",
        ),
        "exp_limit": 5,
        "project_limit": 5,
        "cert_limit": 7,
        "blog_keywords": ("pandas", "datos", "ciencia", "spark", "silverpoint", "sql"),
    },
    {
        "slug": "general",
        "profile": "All profiles",
        "priority": "Default",
        "title": {
            "en": "Senior Software Engineer · Python, Data & AI Agents",
            "es": "Ingeniero de Software Sénior · Python, datos y agentes de IA",
        },
        "short_label": {"en": "General (Full Profile)", "es": "General (Perfil completo)"},
        "summary": {
            "en": (
                "Electrical Engineer and Senior Software Engineer with 20+ years of Python "
                "experience across InsurTech, AWS cloud/data engineering, BI and oil & gas. "
                "Currently building production multi-agent frameworks (Prismal AI), Go agentic "
                "tooling (Umbral), Markdown-to-video pipelines (Framedown), cross-framework "
                "charting libraries (Silverpoint) and 67 published packages across PyPI, npm and "
                "GitHub Releases."
            ),
            "es": (
                "Ingeniero Electricista e Ingeniero de Software Sénior con más de 20 años de "
                "experiencia en Python en InsurTech, ingeniería cloud y de datos en AWS, BI y "
                "petróleo y gas. Actualmente desarrollando frameworks multiagente (Prismal AI), "
                "herramientas agénticas en Go (Umbral), video desde Markdown (Framedown), "
                "visualización multi-framework (Silverpoint) y 67 paquetes publicados en PyPI, "
                "npm y GitHub Releases."
            ),
        },
        "skill_categories": (
            "Programming",
            "IA",
            "Web development",
            "Data processing/wrangling",
            "Database Engine",
            "Developer tooling & QA",
            "Containers",
        ),
        "package_families": ("prismal", "silverpoint", "apps", "reflex"),
        "featured_packages": (
            "pypi:prismal-ai",
            "pypi:framedown",
            "npm:@silverpoint/core",
            "pypi:reflex-silverpoint-react",
            "pypi:reflex-agentkit",
            "pypi:vigia-eew",
        ),
        "project_boost": (
            "Prismal ecosystem",
            "umbral",
            "Silverpoint ecosystem",
            "framedown",
            "vigia-eew",
        ),
        "exp_limit": 5,
        "project_limit": 5,
        "cert_limit": 7,
        "blog_keywords": ("framedown", "silverpoint", "python", "docker", "fastapi"),
    },
)

CV_PROFILE_MAP: dict[str, dict] = {cfg["slug"]: cfg for cfg in CV_PROFILES}
CV_PROFILE_SLUGS: tuple[str, ...] = tuple(CV_PROFILE_MAP)
