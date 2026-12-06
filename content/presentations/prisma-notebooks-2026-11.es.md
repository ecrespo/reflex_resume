---
paginate: true
footer: prisma-notebooks · Nov 2026 · Ernesto Crespo
---

<!-- _class: lead -->

# prisma-notebooks

84 notebooks ejecutables de prismal-ai 3.22.1, en 14 niveles: de los conceptos básicos a la ola de octubre.
v0.2.0
Jupyter
prismal-ai 3.22.1
14 niveles

---

## Dónde encaja en el ecosistema

- Front-ends
- dashboard · webchat
- tui · chatbot
- prismal-sdk
- cliente Python
- sync + async
- prismal-server
- host FastAPI
- REST · SSE · WS · A2A
- prismal

<!-- motor multi-agente | sobre LangGraph | prisma-notebooks | importa prismal directo | No pasa por el server ni por el SDK: los notebooks importan prismal directamente. | 81 siguen el directorio examples/ del motor; los de la ola de octubre se generan con tools/notebook_builder. | Los niveles 10 a 14 corren sin API keys, con fakes inyectados. -->

---

## Cómo está organizado

- 00_index.ipynb
- Índice navegable con el orden sugerido.
- patterns/ · subgraphs/
- 9 notebooks de patrones y 12 de subgrafos.
- rag/
- 10 notebooks de motores RAG.
- multimodal/ · extension/
- 5 multimodales con mocks y 4 de la superficie de extensión.
- data/
- 3 datasets reales: arXiv (106), GitHub issues (60.001), MedQuAD (60.049).

<!-- tools/notebook_builder/ | Genera y ejecuta los notebooks de la ola 2026-10, con salidas commiteadas. -->

---

## Ruta de aprendizaje

- Niveles
- Contenido
- Claves
- 1–2
- Bases del framework y patrones simples
- nivel 1 sin claves
- 3–4
- Multimodal con mocks y fundamentos de RAG
- nivel 3 sin claves
- 5–6

<!-- Patrones avanzados y RAG avanzado | con API key | 7–9 | Subgrafos simples, avanzados y orquestadores jerárquicos | con API key | 10–11 | Supervisor, multi-agente, agentes especializados y memoria | sin claves | 12–13 | Kokoro, Skynet, presupuesto, A2A, infraestructura y hardening | sin claves | Ola 2026-10: tokens, gateways, decisiones, routing, AG-UI, memoria | sin claves -->

---

## Preparar el entorno

- README.md · Setup
- git clone https://github.com/prismal-ai/prisma-notebooks
- cd prisma-notebooks
- uv venv && uv pip install -e .
- # .env en la raíz
- ANTHROPIC_API_KEY=sk-ant-... # principal
- OPENAI_API_KEY=sk-... # opcional (Whisper, fallback)
- PRISMAL_HIERARCHICAL_MODE=true # orquestadores (nivel 9)
- uv run jupyter lab
- # abrir notebooks/00_index.ipynb

<!-- Qué muestra | Python 3.13 y uv como mínimo; también funciona con venv y pip. | Sin claves se pueden recorrer los niveles 1, 3 y del 10 al 14. | Los notebooks que leen CSV encuentran data/ solos, desde cualquier subdirectorio. -->

---

## Nivel 14: decisiones tipadas con fakes

- notebooks/typed_decisions.ipynb (de examples/typed_decisions.py)
- question = build_route_question(ROUTES)
- preds, examples = [], []
- for i in range(600):
- probs = {r: (0.99 if r == "coder" else 0.01 / 3)
- for r in question.labels()}
- preds.append(Decision.from_probabilities(
- question, probs, backend= "laya" , model= "laya-m" ))
- label = "coder" if i % 33 else "planner"
- examples.append(LabeledExample(

<!-- { "user" : str(i)}, ROUTE_DECISION_ID, label, "es" )) | record = build_calibration_record( | preds, examples, decision_id=ROUTE_DECISION_ID, | model= "laya-m" , method= "temperature" , | target_precision=0.95, floor=0.90, version= "demo-v1" , | questions={ROUTE_DECISION_ID: question}, | ) | print(f "ECE {record.ece_before:.3f} -&gt; {record.ece_after:.3f}" ) | Qué muestra | Un backend sobreconfiado (dice 0,99, acierta 97 %) se calibra por temperatura. | El registro de calibración baja el ECE y fija el umbral para aceptar sin LLM. | Los pasos siguientes del notebook muestran la cascada y cómo una inyección escala en vez de aceptarse. -->

---

## Regenerar y ejecutar los notebooks

- README.md · Regenerate
- # Nivel 14 (ola 2026-10): cada notebook se arma desde
- # tools/notebook_builder/cells/&lt;nombre&gt;.py
- uv run python tools/notebook_builder/build.py
- uv run python tools/notebook_builder/build.py --execute
- # Convenciones por notebook
- # celda 0 markdown: nombre, dataset, resultado esperado
- # celda 1 nest_asyncio para usar await en celdas
- # celdas markdown / código alternados
- # final # await main() listo para descomentar

<!-- # Los del nivel 14 se commitean con sus salidas | Qué muestra | Los notebooks se generan, no se editan a mano: el código fuente es la celda en Python. | execute los corre y guarda las salidas, así se ven en GitHub sin ejecutar nada. | El generador original vivía en el motor; el de la ola 2026-10 vive aquí. -->

---

## Notebooks de la ola 2026-10 (nivel 14)

- Notebook
- Qué enseña
- token_efficiency · observation_masking
- Contabilidad de caché, prompt estable, presupuestos por tool, masking y read_artifact
- gateways_openrouter · _opencode · _omniroute
- Referencias gw:, privacidad, protocolos por modelo, gate de arranque
- typed_decisions · decisions_hitl_gate
- Calibración, cascada, escalado por taint y gate de revisión humana
- adaptive_routing
- Tier map, cascada con afinidad, pisos de riesgo y asignación por lote

<!-- agui_translate | astream de LangGraph a frames SSE de AG-UI con las 12 claves de consumo | agentic_memory | Escrituras tipadas, taint, consolidación, recall con presupuesto y olvido -->

---

## Convenciones

- Sin claves cuando se puede
- Los niveles 10 a 14 usan fakes inyectados y corren offline.
- Reproducibles
- Los datasets pequeños vienen embebidos; los grandes están en data/ con su tamaño documentado.
- Alineados con el motor
- Fijados a prismal-ai 3.22.1; se regeneran desde examples/ o desde notebook_builder.
- Salidas visibles
- Los del nivel 14 se commitean ejecutados para leerlos sin correrlos.

---

## Estado y pendientes

- notebooks para prismal-ai 3.22.1
- Sin specs propios: sus tareas viven en los specs del motor
- Los notebooks de GW y DEC cierran GW6-07 y DEC6-05
- Pendiente
- Merge de feat/wave-2026-10-notebooks a main.
- Tag v0.2.0.
- Dejar una sola rama principal: hoy existen main y master.
- Volver a ejecutar cuando salgan los cambios de DEC3-07 o TKE11.

---

## Para empezar

- git clone https://github.com/prismal-ai/prisma-notebooks
- cd prisma-notebooks
- uv venv && uv pip install -e .
- uv run jupyter lab
- uv run python tools/notebook_builder/build.py --execute
- Documentación
- README.md
- notebooks/00_index.ipynb
- docs/
- tools/notebook_builder/
