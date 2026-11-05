<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:10151C,45:182C36,100:2E665F&height=230&section=header&text=AURA&fontSize=94&fontColor=F1F4EC&fontAlignY=40&desc=MEMORY%20%C2%B7%20REASONING%20%C2%B7%20CONTINUITY&descSize=17&descColor=A8D8C8&descAlignY=68" width="100%" alt="AURA — Memory, reasoning, continuity" />

<br/>

### A persistent cognitive substrate for KIO.

AURA — **Autonomous Unified Reasoning Architecture** — is the cognitive backend behind the KIO ecosystem. It brings memory, retrieval, knowledge processing, event-driven services, and reasoning capabilities into a persistent service layer.

<br/>

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Memory-7C5CFC?style=for-the-badge)](https://www.trychroma.com)
[![Status](https://img.shields.io/badge/Status-Active%20Development-C69B55?style=for-the-badge)](#project-status)

<br/>

[Architecture](#architecture) · [Cognitive loop](#the-cognitive-loop) · [Memory](#memory--retrieval) · [Run locally](#run-locally) · [API](#api-surface)

</div>

---

## 01 / Why AURA exists

A model call ends. A useful cognitive system should not.

AURA is the persistence and cognition layer that gives KIO a durable context across interactions. It stores observations, classifies memories, retrieves relevant context, enriches information, and exposes backend capabilities through service APIs.

It is deliberately separate from KIO's execution kernel:

- **KIO** coordinates capabilities and controls execution.
- **AURA** maintains cognitive context and supports reasoning over time.

They are connected systems with different responsibilities — not two names for the same runtime.

## 02 / Architecture

```mermaid
flowchart TB
    K[KIO / Client] --> API[FastAPI Service]
    API --> OBS[Observation & Event Layer]
    API --> MEM[Memory Pipeline]
    MEM --> CLASS[Classification & Deduplication]
    CLASS --> STORE[Persistent Memory Store]
    CLASS --> VEC[Embedding Provider]
    VEC --> CHROMA[(ChromaDB)]
    API --> RET[Retrieval & Context Builder]
    RET --> CHROMA
    RET --> KNOW[Knowledge / Query Processing]
    API --> REDIS[(Redis Services)]
    API --> EXT[Browser WebSocket]
    EXT <--> B[Browser Extension]
    API --> EVENTS[Event Bus & Metrics]
```

The repository includes a FastAPI backend, cognitive and memory modules, provider adapters, a Chrome Manifest V3 extension, and a Docker Compose environment for supporting services.

## 03 / The cognitive loop

AURA's design is organized around a continuous flow:

| Stage | Responsibility |
|---|---|
| **Observe** | Convert incoming messages and signals into structured observations |
| **Know** | Retrieve relevant memories and enrich the current context |
| **Believe** | Maintain evidence-aware representations of information |
| **Reason** | Process the current context and derive candidate conclusions |
| **Plan** | Organize the next steps toward a goal |
| **Act** | Emit execution intent for the external execution layer |
| **Reflect** | Record outcomes and feed useful evidence back into the system |

The loop is an architectural direction, not a claim that every stage is fully autonomous or production-complete. AURA's real capability surface is defined by the code and enabled integrations in the current checkout.

## 04 / Memory & retrieval

AURA's memory pipeline is designed to make stored context useful rather than merely persistent.

- **Observation records** capture source, actor, summary, and payload.
- **Memory classification** assigns a memory type and importance.
- **Deduplication** uses normalized content hashes to avoid repeated storage.
- **Embedding providers** convert content and queries into vectors.
- **ChromaDB** supports semantic similarity retrieval.
- **Hybrid retrieval and context building** assemble bounded context with citations.
- **Metrics and events** record memory operations and retrieval activity.

The backend exposes memory storage, statistics, semantic query, and context-building routes. Persistent storage and vector indexing are separate concerns; the service coordinates both.

## 05 / System components

| Component | Current repository role |
|---|---|
| **FastAPI backend** | API surface, lifecycle, dependency wiring |
| **Memory subsystem** | Classification, storage, deduplication, retrieval |
| **Knowledge subsystem** | Processing and enrichment of stored memories |
| **Provider layer** | Embedding and model-provider adapters |
| **Event system** | Publish and observe significant runtime transitions |
| **Redis services** | Supporting cache/state operations |
| **ChromaDB** | Vector storage and similarity search |
| **Browser extension** | Browser command channel over WebSocket |
| **Docker Compose** | Local service orchestration |

The Compose file also provisions PostgreSQL, Neo4j, and n8n. A service being present in Compose does not imply that every subsystem is fully wired to it in every execution path.

## 06 / API surface

The backend exposes these primary route groups:

| Route | Purpose |
|---|---|
| `POST /memory/store` | Classify and persist a memory |
| `GET /memory/stats` | Inspect memory statistics |
| `POST /retrieval/query` | Run semantic retrieval |
| `POST /retrieval/context` | Build a context bundle with citations |
| `POST /ingestion/start` | Start an ingestion job |
| `GET /ingestion/status` | Inspect ingestion progress |
| Health routes | Service health and readiness checks |

Interactive API documentation is available at `/docs` when the backend is running and its OpenAPI docs are enabled.

## 07 / Run locally

### Requirements

- Python 3.14 (as declared by `backend/pyproject.toml`)
- Docker and Docker Compose
- Provider credentials for the embedding/model provider you configure

### Start supporting services

From the repository root:

```bash
docker compose up -d postgres redis neo4j chromadb
```

### Configure environment

Create a local `.env` file for the backend configuration. Supply only the credentials and service settings required by the providers you intend to use. Never commit secrets.

### Start the backend

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

Open `http://localhost:8001/docs` to inspect the API.

### Load the browser extension

1. Start the backend and confirm its browser WebSocket endpoint is available.
2. Open `chrome://extensions`.
3. Enable **Developer mode**.
4. Select **Load unpacked** and choose the repository's `extension/` directory.
5. Open the extension popup and verify its connection status.

The extension uses a Manifest V3 service worker and communicates with the backend over WebSocket. The protocol and supported browser actions are documented in [AGENTS.md](./AGENTS.md).

## 08 / Configuration & security

- Keep provider keys and service credentials in local environment configuration.
- Do not commit `.env`, database files, vector-store data, browser profiles, or runtime state.
- Bind development services to trusted interfaces; do not expose unauthenticated development endpoints publicly.
- Use explicit configuration for provider selection and service hosts.
- Treat browser commands as external side effects and keep authorization in the execution layer.

## 09 / Project status

AURA is under active development. The repository contains working backend routes and supporting modules for memory, retrieval, ingestion, providers, events, and browser integration. The architecture is evolving; not every planned cognitive subsystem or infrastructure service should be assumed complete or production-ready.

The README describes the repository's implemented surfaces and intended boundaries. For exact behaviour, inspect the backend source and run the tests in the current branch.

## 10 / Repository map

```text
AURA/
├── backend/
│   ├── app/
│   │   ├── api/             # Health, memory, retrieval, ingestion, reasoning...
│   │   ├── memory/          # Memory models and storage
│   │   ├── observation/    # Structured observations
│   │   ├── knowledge/      # Knowledge processing
│   │   ├── intelligence/   # Retrieval, context, metrics and reasoning
│   │   ├── providers/      # Model / embedding providers
│   │   ├── runtime/        # Runtime and browser transport
│   │   └── services/       # ChromaDB, Redis and service adapters
│   ├── Dockerfile
│   └── requirements.txt
├── extension/               # Chrome Manifest V3 extension
├── docker-compose.yml       # Supporting infrastructure
├── docs/                    # Architecture and project documentation
└── tests/                   # Automated tests
```

## 11 / Relationship to KIO

```mermaid
flowchart LR
    U[User] --> K[KIO<br/>Cognitive Kernel & Execution]
    K <--> A[AURA<br/>Memory & Cognitive Services]
    K --> T[Tools / Browser / MCP / Apps]
    A --> S[(Persistent Memory & Knowledge)]
```

KIO decides how capabilities are coordinated and authorized. AURA provides durable context and cognitive services that make those decisions more informed over time. The boundary matters: AURA can form and return execution intent; real-world actions remain subject to KIO's execution controls.

---

<div align="center">

**Memory gives the system continuity. Reasoning gives that continuity direction.**

<sub>Part of the <a href="https://github.com/aspire488/Kio">KIO ecosystem</a> · Built by <a href="https://github.com/aspire488">aspire488</a></sub>

</div>
