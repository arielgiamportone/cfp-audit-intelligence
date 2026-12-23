<img src="assets/banner.webp" width="100%" alt="cfp-audit-intelligence banner"/>

<p align="center"><a href="README.md">Español</a> · <b>English</b></p>

# CFP Audit Intelligence Platform

**Intelligent Audit Platform for Argentina's Federal Fisheries Council (Consejo Federal Pesquero, CFP)**

> Extracts, processes and analyses with AI 25+ years of public CFP minutes in order to audit decisions on Argentina's fisheries resources and compare them with the scientific recommendations of INIDEP.

[![CI](https://github.com/arielgiamportone/cfp-audit-intelligence/actions/workflows/tests.yml/badge.svg)](https://github.com/arielgiamportone/cfp-audit-intelligence/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests: 1003](https://img.shields.io/badge/tests-1003%20passing-brightgreen.svg)](#tests)

---

## 🎓 Master's Final Project (TFM)

This project is submitted as the **Final Project of the _Master's in AI Development_** (campus.thebigschool.com).

> **A long-running project:** `cfp-audit-intelligence` is a personal initiative started **before** the master's programme that has kept **evolving during it**, directly applying what was learned: **software architecture** (layers + ADRs 001–012), **good practices and testing** (1003 tests, CI/CD), **generative AI and RAG** (multi-provider LLM + ChromaDB), **MLOps** and **responsible AI** (Model Card, Datasheet, ethical limits). The TFM is therefore the consolidation of that journey to the master's standards.

> **Author's motivation:** my professional background is in **Data Analytics and Data Science**.
> This master's in AI Development brings me great value to **extend my skills towards
> development (DEV)** —architecture, good practices, testing, deployment— and **strengthen my profile**,
> turning my analysis projects into **maintainable software in production**. This TFM embodies
> that **Data Science → DEV** leap.

🔗 **Live app:** https://cfp-audit-intelligence-um5xi4fkkiyq2gtuownvuz.streamlit.app

### Deliverables

| # | Deliverable | Link |
|---|-----------|--------|
| 1 | Source code (public GitHub repo) | https://github.com/arielgiamportone/cfp-audit-intelligence |
| 2 | Documentation (this README + `docs/`) | [`docs/`](docs/) |
| 3 | Working deployment (URL) | **[Live app ↗](https://cfp-audit-intelligence-um5xi4fkkiyq2gtuownvuz.streamlit.app)** |
| 4 | Presentation slides | **[View deck ↗](https://arielgiamportone.github.io/cfp-audit-intelligence/slides.html)** · [source](docs/slides.html) |
| 5 | Explanatory video (screen recording) | **[Watch video ↗](https://youtu.be/Vfm4etySz3E)** |

**Access to the application:** the app is **public and requires no login** (there is no test username/password). The AI audit features require the LLM provider key (`ANTHROPIC_API_KEY` or `OPENAI_API_KEY`) to be configured as a deployment secret (see [Environment Variables](#environment-variables)).

### Where to find each required documentation item
1. **General description** → [Objective](#objective)
2. **Tech stack** → [Tech stack](#tech-stack)
3. **Installation and running** → [Quick Start](#quick-start)
4. **Project structure** → [Project structure](#project-structure)
5. **Main features** → [Modules](#modules) and [Project Status](#project-status-v05)
6. **Test credentials** → not applicable (application without login, see above)

---

## Tech stack

| Layer | Technologies |
|------|-------------|
| Language | Python 3.10+ |
| Interface | Streamlit (18-page dashboard, section-based navigation with `st.navigation`) |
| API | FastAPI + OpenAPI |
| AI / LLM | **Multi-provider** (DIP): Anthropic (Claude, with *prompt caching*) or any OpenAI-compatible API — OpenAI, Groq, Gemini — configurable via `.env` |
| RAG / Vector store | ChromaDB + `paraphrase-multilingual-MiniLM-L12-v2` embeddings |
| NLP | spaCy (fisheries NER: EntityRuler) |
| PDF extraction / OCR | pdfplumber · PyMuPDF · Tesseract |
| Analysis / graphs | NetworkX · pyvis · pandas · scikit-learn |
| Reports | reportlab (executive PDF) |
| Persistence | SQLite (catalogue + data model) |
| Infra / quality | Docker · docker-compose · GitHub Actions (CI) · pytest (1003 tests) · ruff |

---

## Project structure

```
cfp-audit-intelligence/
├── src/
│   ├── acquisition/     # Scrapers: CFP, INIDEP, SIPA, FAO, CONICET, geoviewer, CONAE
│   ├── processing/      # PDF extraction (cascade), minutes parser, fisheries NER
│   ├── knowledge_base/  # ChromaDB + multilingual embeddings
│   ├── analysis/        # audit_engine (Claude), CBA/CMP comparator (biologically acceptable catch vs maximum permissible catch), alerts, graphs, reports
│   ├── api/             # FastAPI (5 routers + OpenAPI)
│   ├── dashboard/       # Streamlit app (18 pages, st.navigation router) — entrypoint: app.py
│   └── evaluation/      # Metrics and evaluation
├── scripts/             # run_full_pipeline.py, scrapers, utilities
├── docs/                # ARCHITECTURE, DATA_PIPELINE, MODEL_CARD, DATASHEET, ADRs 001–012, bibliography
├── notebooks/           # Exploration and analysis
├── tests/               # 1003 tests (pytest)
├── data/                # Pipeline data (SQLite, PDFs, artefacts)
├── config/              # Configuration
├── Dockerfile · docker-compose.yml · Makefile
├── requirements.txt · requirements-deploy.txt · pyproject.toml
└── README.md
```

---

## Objective

Build a complete **knowledge base** of the CFP (1998–present) and apply analytics + AI to:

1. **Audit** 25 years of decisions on fisheries and aquaculture resources
2. **Detect patterns** that threaten the sustainability of Argentine fisheries
3. **Compare** CFP quotas against INIDEP's scientific recommendations (Law 24.922, Art. 9)
4. **Generate** reproducible technical evidence for public debate and fisheries policy

---

## Technical Documentation

| Document | Content |
|-----------|-----------|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Complete architecture: layers, modules, data contracts, end-to-end flow, tech stack |
| [`docs/DATA_PIPELINE.md`](docs/DATA_PIPELINE.md) | Data handling and integrity: PDF cascade, structural parsing, SHA256 hashing, idempotency, provenance chain |
| [`docs/ANALYSIS_METHODOLOGY.md`](docs/ANALYSIS_METHODOLOGY.md) | Technical foundations: CBA·CMP·Catch triangle, thresholds with citations, HHI+chi², groundedness, kappa, sensitivity |
| [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md) | Model Card (Mitchell 2019): audit_engine + predictive model |
| [`docs/DATASHEET.md`](docs/DATASHEET.md) | Datasheet for Datasets (Gebru 2021): composition, processing, limitations |
| [`docs/bibliography.md`](docs/bibliography.md) | Verified academic bibliography (30+ refs with DOI) |
| [`docs/adr/`](docs/adr/) | ADR 001–012: architecture decisions with context and rationale |
| [`docs/REQUISITOS.md`](docs/REQUISITOS.md) | Functional/non-functional requirements, user stories (Given-When-Then), MoSCoW and requirement → module traceability |
| [`docs/specs/`](docs/specs/) | Spec-Driven Development (Spec-First) feature specifications |
| [`docs/IA_RESPONSABLE.md`](docs/IA_RESPONSABLE.md) | Responsible AI: 4 pillars (Fairness · Safety · Explainability · Accountability) mapped to the code |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                      CFP AUDIT INTELLIGENCE v0.5                     │
├────────────┬───────────────┬──────────────┬──────────────────────────┤
│ ACQUISITION│  PROCESSING   │  KNOWLEDGE   │      ANALYSIS + AI       │
│            │               │    BASE      │                          │
│ • CFP PDFs │ • pdfplumber  │ • ChromaDB   │ • LLM (Claude/OpenAI)    │
│ • INIDEP   │ • PyMuPDF     │ • SQLite     │ • CBA vs CMP comparator  │
│   492 ITOs │ • Tess. OCR   │ • Multiling. │ • Alerts (4 levels)      │
│ • SIPA     │ • spaCy NER   │   embeddings │ • Relationship graph     │
│ • FAO FIRMS│ • CFP parser  │              │ • Executive PDF report   │
│ • CONICET  │               │              │ • HHI pattern detector   │
└────────────┴───────────────┴──────────────┴──────────────────────────┘
                                    │
              ┌─────────────────────▼─────────────────────────┐
              │           STREAMLIT DASHBOARD (18 pages)         │
              │  Acquisition │ KB │ Audit │ INIDEP │ FAO         │
              │  Timeline │ Graph │ Alerts │ Report │ CONICET    │
              │  Catches │ Research │ Evaluation │ Conflicts     │
              │  SERE Geoviewer │ CONAE Satellite                 │
              └──────────────────────────────────────────────────┘
                                    │
              ┌─────────────────────▼─────────────────────────┐
              │              FastAPI REST API                     │
              │  /actas  /resoluciones  /search  /alertas        │
              │  /inidep/evaluaciones  /comparacion  /entidades  │
              └──────────────────────────────────────────────────┘
```

---

## Modules

### Acquisition

| Module | Source | Description |
|--------|--------|-------------|
| `src/acquisition/batch_scraper.py` | cfp.gob.ar | Bulk scraping + PDF download with retry |
| `src/acquisition/catalog_manager.py` | SQLite | Catalogue with full pipeline traceability |
| `src/acquisition/inidep_scraper.py` | INIDEP Mar Abierto | DSpace 7 API → 492 ITOs, CBA extraction |
| `src/acquisition/sipa_scraper.py` | SAGPyA/SIPA | Actual catches by species and year |
| `src/acquisition/fao_firms_scraper.py` | FAO FIRMS | Global catches + global stock status |
| `src/acquisition/conicet_scraper.py` | CONICET/INIDEP | Scientific publications by species |
| `src/acquisition/inidep_geovisor_scraper.py` | SERE Geoviewer (INIDEP) | Geospatial closures: resolution number + link to the official PDF (WFS GeoServer) |
| `src/acquisition/conae_marine_scraper.py` | CONAE Marine Geoportal | GFW AIS fishing effort + SST + Chlorophyll-a (WMS GetFeatureInfo) — 4th vertex |

### Processing

| Module | Description |
|--------|-------------|
| `src/processing/pdf_extractor.py` | Cascade: pdfplumber → PyMuPDF → Tesseract OCR |
| `src/processing/document_parser.py` | CFP minutes parser: resolutions, votes, quorum |
| `src/processing/ner_pesquero.py` | spaCy EntityRuler: ESPECIE, EMPRESA, PERSONA_CFP, ZONA, BUQUE |

### Analysis

| Module | Description |
|--------|-------------|
| `src/analysis/audit_engine.py` | Multi-provider LLM audit (Anthropic/OpenAI); *prompt caching* with Claude |
| `src/analysis/pattern_detector.py` | HHI concentration, voting, statistical reversals |
| `src/analysis/inidep_comparator.py` | CBA (INIDEP) vs CMP (CFP): 4 alert levels |
| `src/analysis/geovisor_cross_validator.py` | Cross-check of SERE geoviewer closures vs. citations in the corpus (ADR-009) + satellite compliance verification via CONAE GFW AIS (ADR-010) |
| `src/analysis/alert_engine.py` | 4 configurable alert types |
| `src/analysis/graph_builder.py` | NetworkX + pyvis: companies–resolutions–members network |
| `src/analysis/report_generator.py` | Executive PDF report with reportlab |

### Knowledge Base and API

| Module | Description |
|--------|-------------|
| `src/knowledge_base/vector_store.py` | ChromaDB + `paraphrase-multilingual-MiniLM-L12-v2` |
| `src/api/` | FastAPI with 5 routers + OpenAPI documentation |

---

## Quick Start

### Installation

```bash
git clone https://github.com/arielgiamportone/cfp-audit-intelligence.git
cd cfp-audit-intelligence
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download es_core_news_sm
cp .env.example .env   # choose the LLM provider and its API key
```

### Pipeline

```bash
# Full end-to-end
python scripts/run_full_pipeline.py --years 1998-2025

# Individual stages
python scripts/run_full_pipeline.py --step download --years 2020-2025
python scripts/run_full_pipeline.py --step process
python scripts/run_full_pipeline.py --step knowledge_base
python scripts/run_full_pipeline.py --step audit --limit 50
python scripts/run_full_pipeline.py --step inidep          # scraping of 492 INIDEP ITOs
python scripts/run_full_pipeline.py --step inidep --enrich-pdf  # + extraction from PDFs
python scripts/run_full_pipeline.py --step geovisor        # SERE geospatial closures (INIDEP)
python scripts/run_full_pipeline.py --step conae           # satellite effort GFW + SST + Chlorophyll
```

### Dashboard

```bash
streamlit run src/dashboard/app.py
```

### REST API

```bash
uvicorn src.api.main:app --reload
# Documentation: http://localhost:8000/docs
```

### Docker

```bash
docker-compose up --build
# api: http://localhost:8000 | dashboard: http://localhost:8501
```

---

## Tests

```bash
pytest                    # 1003 tests, all green
pytest -k "inidep" -v     # INIDEP subset
make test                 # via Makefile
```

CI on GitHub Actions runs lint (ruff) + tests (Python 3.10 and 3.11) + docker build.

---

## Audit Triangle

The core module cross-checks three sources to detect quota over-allocation:

```
INIDEP (scientific CBA)
        │
        ▼
   Does the CFP approve more?  →  SIPA (actual catch)
        │                       │
        └──── alert level ──────┘
```

### Alert system (CFP vs. INIDEP comparator)

| Level | Criterion | Suggested action |
|-------|----------|-----------------|
| 🟢 Green | CMP ≤ 100% CBA | Within the scientific limit |
| 🟡 Yellow | CMP 101–115% CBA | Monitor closely |
| 🔴 Red | CMP 116–130% CBA | Significant over-allocation |
| ⚫ Critical | CMP > 130% CBA | Critical sustainability risk |

Verified data available for: **hake** (ITO 36-37/2024), **southern king crab** (ITO 31/2025), **pink cusk-eel**, **southern blue whiting**, **Argentine red shrimp**, **Illex squid**, **Patagonian toothfish**.

### Analysis engine alerts

- `cuota_supera_cba` — CFP approved more than the scientific limit
- `empresa_recurrente` — same company benefiting from multiple resolutions
- `veda_revertida` — closure decision reversed in a later session
- `quorum_minimo` — decisions taken with minimum quorum

---

## Data Model

```sql
-- CFP pipeline
actas(id, year, nombre, url, filename, is_anexo, local_path, file_hash,
      download_status, text_extracted, text_path, embedded, analyzed)

resoluciones(id, acta_id, numero, tipo, fecha, texto_completo, texto_resumen,
             votos_favor, votos_contra, abstenciones, quorum,
             riesgo_score, categoria, analisis_ia)

entidades(id, tipo, nombre, nombre_norm)
menciones(id, resolucion_id, entidad_id, contexto, sentimiento)
analisis_sesiones(id, acta_id, tipo_analisis, resultado, modelo_ia, tokens_usados,
                  prompt_hash, input_hash, temperatura, created_at)

-- Audit triangle
inidep_evaluaciones(id, especie, especie_code, zona, year,
                    cba_recomendada_tn, cba_alternativa_tn,
                    estado_stock, numero_ito, fuente_url, notas, created_at)

cfp_cuotas(id, especie, especie_code, zona, year, cmp_aprobada_tn,
           tipo_decision, acta_referencia, resolucion_cfp)

comparacion_cfp_inidep(id, especie_code, zona, year,
                       cba_inidep_tn, cmp_cfp_tn, captura_real_tn, diferencia_tn,
                       ratio_sobreasignacion, nivel_alerta, created_at)

-- External sources
fao_capturas(id, especie_code, year, pais, captura_tn, fuente, created_at)
fao_stock_status(id, especie_code, year, estado, descripcion, fuente, created_at)
conicet_publicaciones(id, titulo, autores, año, revista, doi, especie_code, resumen)
sipa_capturas(id, especie_code, year, captura_tn, buques, fuente, created_at)

vedas_geoespaciales(id, capa, especie, especie_code, area, fecha_inicio, fecha_fin,
                    resolucion_numero, resolucion_fuente, resolucion_url,
                    geometry_type, fuente, created_at)

-- 4th vertex: independent satellite verification (CONAE, ADR-010)
esfuerzo_satelital(id, zona, especie_code, fecha, lon, lat,
                   sst, sst_noche, clorofila, clorofila_8d,
                   esfuerzo_gfw, luces_noche, fuente, created_at)
```

---

## Project Status (v0.5)

### Completed

- [x] CFP pipeline: scraping, PDF, parsing, embeddings, AI audit
- [x] **Real 2024–25 corpus populated**: 68 minutes · 754 resolutions · **474 AI analyses**
- [x] **Multi-provider** AI audit engine (Anthropic / OpenAI-compatible: OpenAI, Groq, Gemini)
- [x] Specialised fisheries NER — 6 entity categories (spaCy)
- [x] CBA vs CMP comparator with 4 alert levels
- [x] Complete scraping of 492 INIDEP Mar Abierto ITOs (DSpace 7 API)
- [x] Interactive timeline of historical quotas 1998–2025
- [x] Companies–CFP–decisions relationship graph (NetworkX + pyvis)
- [x] Configurable alert system (4 types)
- [x] FastAPI REST API with 5 routers and OpenAPI documentation
- [x] Automatic executive PDF report (reportlab)
- [x] Multi-stage Docker + GitHub Actions CI (Python 3.10/3.11)
- [x] FAO FIRMS integration (global catches, stock status)
- [x] CONICET/INIDEP scientific publications by species
- [x] 18-page Streamlit dashboard (section-based navigation + Executive Report)
- [x] CONAE Marine Geoportal integration — 4th satellite vertex (GFW AIS + SST + Chlorophyll, ADR-010)
- [x] Deployment on Streamlit Community Cloud (public URL)
- [x] **1003 tests passing**

### Pending / roadmap

- [ ] Extend the corpus to the complete 1998–2025 historical series
- [ ] Expert-annotated gold set for real P/R/F1/kappa metrics
- [ ] Parser improvements (exact date per resolution, dissenting votes by name)
- [ ] Open dataset on HuggingFace / Zenodo

---

## Scalability and future work

The project is designed to scale from **demo mode** (TFM submission) to **production mode** without changing the architecture:

| Dimension | Demo mode (current, cost ~0) | Production mode (future) |
|-----------|------------------------------|--------------------------|
| **Data** | Real 2024–25 corpus (68 minutes · 754 resolutions) + auto-seeded context (FAO, CONICET, catches, 492 INIDEP ITOs) | Complete 1998–2025 historical series (hundreds of minutes) |
| **AI audit** | 474 real analyses already run (multi-provider LLM) | Bulk audit with *prompt caching* over the whole corpus |
| **Hosting** | Streamlit Community Cloud (free, read-only over SQLite) | Dedicated VPS / container (Docker already provided) with more RAM/CPU |
| **Vector store** | Local ChromaDB | Persistent ChromaDB / managed service for RAG at scale |
| **Cost** | Minimal (auditing the sample ≈ cents) | API budget sized to the corpus volume |

The layered architecture, data contracts, idempotent pipeline (SHA256 hashing, *provenance chain*) and `docker-compose` allow this transition **without rewriting**: it only requires providing infrastructure and API budget. The demo↔production design is deliberate and part of the project's strategy.


**Integration with other projects.** CFP Audit Intelligence is the governance module of the Fisheries Data Portal, a proposal in preparation, together with MarArg and Trawl Design Lab. [`portal.yaml`](portal.yaml) states the version, the stable endpoints and the species shared with MarArg's common catalog; a test checks it against the code.

---

## Environment Variables

The AI layer is **provider-agnostic**; it is selected via `.env` (see `.env.example`):

```env
# Option A — Anthropic (Claude)
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-...

# Option B — any OpenAI-compatible API (OpenAI, Groq, Gemini…)
LLM_PROVIDER=openai
OPENAI_API_KEY=...
OPENAI_BASE_URL=              # empty for OpenAI; e.g. https://api.groq.com/openai/v1 for Groq
LLM_MODEL=gpt-4o-mini
```

---

## Legal and Ethical Framework

It works exclusively with **public documents** of the CFP, a collegiate body created by the **Federal Fisheries Law No. 24.922**.

- Primary source: [cfp.gob.ar/actas-cfp](https://cfp.gob.ar/actas-cfp)
- Scientific source: [marabierto.inidep.edu.ar](https://marabierto.inidep.edu.ar)
- The analysis is **descriptive** — findings do not constitute a legal accusation
- All results are marked as "require verification"
- Reproducible methodology and open-source code
- Complete, citable ethical framework: [`docs/adr/007-limites-eticos.md`](docs/adr/007-limites-eticos.md)

---

## Bibliographic foundations

The project's verified academic bibliography (Argentine fisheries governance,
science–policy gap, regulatory NLP, corporate concentration and responsible AI) is in
[`docs/bibliography.md`](docs/bibliography.md).

Essential minimum references:

| Reference | Relevance |
|-----------|-----------|
| Da Rocha, Villasante & Trelles González (2013) — *Ambio* | Theoretical framework for the CBA→CMP gap |
| Froese et al. (2025) — *Science* | European "overfishing ratchet"; equivalent of the central finding |
| Gualdoni, Pagani & Bertolotti (2014) — *FACES* | Institutional analysis of the Argentine CITC |
| Bertolotti et al. (2015) — UNMdP | Empirical performance of the CITC (hypothesis to be validated 2010–2025) |
| Villasante et al. (2015) — *Sea Around Us* | Argentina IUU reconstruction, 55% under-reported |
| Österblom et al. (2015) — *PLOS ONE* | Keystone actors; methodological basis for the graph analysis |
| Coglianese & Lehr (2017) — *Georgetown Law Journal* | AI in administrative regulation |
| Mitchell et al. (2019) — *FAT\* '19* | Model Cards (`docs/MODEL_CARD.md`) |
| Gebru et al. (2021) — *CACM* | Datasheets for Datasets (`docs/DATASHEET.md`) |
| INIDEP ITOs 32/2024 and 34/2024 | Primary source for the current CBA |


---

## Authorship and AI Assistance Statement

**Author:** Ariel L. Giamportone (Fisheries Engineer | Data Scientist)

**Human contributions:** The methodological design, the choice and justification of thresholds
(115%/130% CBA), the selection of bibliographic sources, the interpretation of findings,
all architecture decisions (documented in `docs/adr/`), and the supervision of
development are the author's responsibility. The author operated the pipeline, validated the results
against primary documents (INIDEP ITOs, public CFP minutes) and made all design decisions
relevant to scientific validity.

**AI assistance:** Claude (Anthropic) was used as an assistance tool for
code implementation, technical documentation writing and test review, under
the author's continuous supervision and direction. All methodological and
interpretative decisions are human. The audit_engine uses Claude as an analytical tool over
public documents, with groundedness safeguards and `[BAJA_EVIDENCIA]` tagging for
findings without sufficient textual anchoring (see `docs/adr/007-limites-eticos.md`).

**OSF recommendation:** Pre-register the analysis plan for each ALG deliverable on the Open
Science Framework *before* re-running with real pipeline data, to prevent
criticism of post-hoc fitting (see ADR-007).

**GPG:** Significant commits should be signed with the author's GPG identity for
verifiable attribution in peer review.

---

**For the sovereignty and sustainability of Argentina's fisheries resources**
