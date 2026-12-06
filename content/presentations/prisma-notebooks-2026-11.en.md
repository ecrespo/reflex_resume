---
paginate: true
footer: prisma-notebooks · Nov 2026 · Ernesto Crespo
---

<!-- _class: lead -->

# prisma-notebooks

84 runnable notebooks for prismal-ai 3.22.1, across 14 levels: from core concepts to the October wave.
v0.2.0
Jupyter
prismal-ai 3.22.1
14 levels

---

## Where it fits in the ecosystem

- Front-ends
- dashboard · webchat
- tui · chatbot
- prismal-sdk
- Python client
- sync + async
- prismal-server
- FastAPI host
- REST · SSE · WS · A2A
- prismal

<!-- multi-agent engine | built on LangGraph | prisma-notebooks | imports prismal directly | Does not go through the server or the SDK: notebooks import prismal directly. | 81 follow the engine's examples/ directory; the October wave notebooks are generated with tools/notebook_builder. | Levels 10 to 14 run without API keys, using injected fakes. -->

---

## How it is organized

- 00_index.ipynb
- Browsable index with the suggested order.
- patterns/ · subgraphs/
- 9 pattern notebooks and 12 subgraph notebooks.
- rag/
- 10 RAG engine notebooks.
- multimodal/ · extension/
- 5 multimodal notebooks with mocks and 4 for the extension surface.
- data/
- 3 real datasets: arXiv (106), GitHub issues (60,001), MedQuAD (60,049).

<!-- tools/notebook_builder/ | Generates and runs the 2026-10 wave notebooks, with committed outputs. -->

---

## Learning path

- Levels
- Content
- Keys
- 1–2
- Framework basics and simple patterns
- level 1 without keys
- 3–4
- Multimodal with mocks and RAG fundamentals
- level 3 without keys
- 5–6

<!-- Advanced patterns and advanced RAG | with API key | 7–9 | Simple subgraphs, advanced subgraphs, and hierarchical orchestrators | with API key | 10–11 | Supervisor, multi-agent, specialized agents, and memory | without keys | 12–13 | Kokoro, Skynet, budget, A2A, infrastructure, and hardening | without keys | Wave 2026-10: tokens, gateways, decisions, routing, AG-UI, memory | without keys -->

---

## Setting up the environment

- README.md · Setup
- git clone https://github.com/prismal-ai/prisma-notebooks
- cd prisma-notebooks
- uv venv && uv pip install -e .
- # .env at the root
- ANTHROPIC_API_KEY=sk-ant-... # primary
- OPENAI_API_KEY=sk-... # optional (Whisper, fallback)
- PRISMAL_HIERARCHICAL_MODE=true # orchestrators (level 9)
- uv run jupyter lab
- # open notebooks/00_index.ipynb

<!-- What it shows | Python 3.13 and uv at minimum; also works with venv and pip. | Without keys you can run levels 1, 3, and 10 through 14. | Notebooks that read CSVs locate data/ automatically from any subdirectory. -->

---

## Level 14: typed decisions with fakes

- notebooks/typed_decisions.ipynb (from examples/typed_decisions.py)
- question = build_route_question(ROUTES)
- preds, examples = [], []
- for i in range(600):
- probs = {r: (0.99 if r == "coder" else 0.01 / 3)
- for r in question.labels()}
- preds.append(Decision.from_probabilities(
- question, probs, backend= "laya" , model= "laya-m" ))
- label = "coder" if i % 33 else "planner"
- examples.append(LabeledExample(

<!-- { "user" : str(i)}, ROUTE_DECISION_ID, label, "es" )) | record = build_calibration_record( | preds, examples, decision_id=ROUTE_DECISION_ID, | model= "laya-m" , method= "temperature" , | target_precision=0.95, floor=0.90, version= "demo-v1" , | questions={ROUTE_DECISION_ID: question}, | ) | print(f "ECE {record.ece_before:.3f} -&gt; {record.ece_after:.3f}" ) | What it shows | An overconfident backend (predicts 0.99, achieves 97%) is calibrated via temperature scaling. | The calibration record lowers the ECE and sets the threshold to accept without an LLM. | Subsequent steps in the notebook show the cascade and how an injection escalates instead of being accepted. -->

---

## Regenerating and running the notebooks

- README.md · Regenerate
- # Level 14 (2026-10 wave): each notebook is built from
- # tools/notebook_builder/cells/&lt;name&gt;.py
- uv run python tools/notebook_builder/build.py
- uv run python tools/notebook_builder/build.py --execute
- # Per-notebook conventions
- # cell 0 markdown: name, dataset, expected result
- # cell 1 nest_asyncio to use await in cells
- # alternating markdown / code cells
- # end # await main() ready to uncomment

<!-- # Level 14 notebooks are committed with their outputs | What it shows | Notebooks are generated, not edited by hand: the source of truth is the Python cell file. | execute runs them and saves the outputs so they render on GitHub without running anything. | The original generator lived in the engine; the 2026-10 wave generator lives here. -->

---

## Notebooks in the 2026-10 wave (level 14)

- Notebook
- What it teaches
- token_efficiency · observation_masking
- Cache accounting, stable prompt, per-tool budgets, masking, and read_artifact
- gateways_openrouter · _opencode · _omniroute
- gw: references, privacy, per-model protocols, startup gate
- typed_decisions · decisions_hitl_gate
- Calibration, cascade, taint-based escalation, and human review gate
- adaptive_routing
- Tier map, affinity cascade, risk floors, and batch assignment

<!-- agui_translate | LangGraph astream to AG-UI SSE frames with the 12 consumption keys | agentic_memory | Typed writes, taint, consolidation, budgeted recall, and forgetting -->

---

## Conventions

- Keyless whenever possible
- Levels 10 to 14 use injected fakes and run offline.
- Reproducible
- Small datasets are embedded; large ones live in data/ with documented sizes.
- Aligned with the engine
- Pinned to prismal-ai 3.22.1; regenerated from examples/ or notebook_builder.
- Visible outputs
- Level 14 notebooks are committed already executed so they can be read without running them.

---

## Status and pending items

- notebooks for prismal-ai 3.22.1
- No separate specs: their tasks live in the engine's specs
- The GW and DEC notebooks close GW6-07 and DEC6-05
- Pending
- Merge feat/wave-2026-10-notebooks into main.
- Tag v0.2.0.
- Keep a single main branch: both main and master currently exist.
- Re-run once DEC3-07 or TKE11 changes land.

---

## Getting started

- git clone https://github.com/prismal-ai/prisma-notebooks
- cd prisma-notebooks
- uv venv && uv pip install -e .
- uv run jupyter lab
- uv run python tools/notebook_builder/build.py --execute
- Documentation
- README.md
- notebooks/00_index.ipynb
- docs/
- tools/notebook_builder/
