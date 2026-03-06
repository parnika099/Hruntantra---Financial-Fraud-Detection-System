## R̥ṇaTantra (ऋणतंत्र) – Graph-Native Fintech Intelligence Platform

R̥ṇaTantra is a research-grade, graph-native financial intelligence and fraud detection platform for **banks, fintech companies, NBFCs, and regulators**. It combines:

- **Graph-based financial knowledge graphs (Neo4j)**
- **AI-driven anomaly detection and risk scoring**
- **Explainable AI (Graph RAG) for transparent decisions**
- **Security monitoring and audit logging (SIEM-style)**
- **Modern analyst workflows and investigation dashboards**

This repository is a **monorepo** containing the frontend dashboard, backend APIs, ML/risk engines, and database schemas.

---

## High-Level Architecture

**User & Analyst UI (Next.js, Tailwind, ShadCN)**  
↓  
**Backend API (FastAPI)** – auth, RBAC, risk APIs, alerting, audit logs  
↓  
**Risk & Graph Intelligence Engine (Python)** – anomaly detection, risk scoring, graph analytics  
↓  
**Databases**  
- **Neo4j** – financial knowledge graph (Users, Accounts, Transactions, Devices, Locations)  
- **PostgreSQL/Supabase** – users, roles, alerts, investigations, audit logs, system metadata  
↓  
**LLM Explainability Layer (Graph RAG)** – converts graph context into human-readable risk explanations  

---

## Monorepo Structure

```text
runa-tantra/
  frontend/          # Next.js + Tailwind + ShadCN-style UI
  backend/           # FastAPI app + services
  ml/                # Anomaly detection, risk scoring, graph analysis
  database/          # Neo4j and Postgres schemas & migrations
  scripts/           # Data ingestion and utilities
  docs/              # Architecture and design docs
```

Planned substructure:

- `frontend/app` – app router pages (`/dashboard`, `/alerts`, `/investigation`, `/graph`, `/logs`, `/admin`)
- `frontend/components` – shared UI components (cards, tables, graph viewers, layout)
- `backend/app/api` – route modules (`auth`, `transactions`, `graph`, `alerts`, `explain`, `audit`, `admin`)
- `backend/app/models` – Pydantic schemas & ORM models
- `backend/app/services` – domain services for transactions, risk, alerts, investigations
- `backend/app/fraud_engine` – orchestration of ML and graph features
- `backend/app/graph_engine` – Neo4j access layer and graph queries
- `backend/app/rag_engine` – Graph RAG explainability pipeline
- `backend/app/auth` – authentication, RBAC, permission checks
- `ml/anomaly_detection` – graph/network anomaly detection logic
- `ml/risk_scoring` – feature engineering and risk score computation
- `ml/graph_analysis` – graph algorithms and embeddings
- `database/neo4j` – Cypher schema and example constraints
- `database/postgres` – SQL schema for relational entities
- `scripts/data_ingestion` – ingestion of transactions and entities into Neo4j/Postgres

---

## Core Concepts

- **Financial Knowledge Graph** – Neo4j graph where we model:
  - Nodes: `User`, `Account`, `Transaction`, `Device`, `Location`
  - Relationships:
    - `(:User)-[:OWNS]->(:Account)`
    - `(:Account)-[:SENDS]->(:Transaction)`
    - `(:Transaction)-[:TO]->(:Account)`
    - `(:User)-[:USES]->(:Device)`
    - `(:Device)-[:LOCATED_IN]->(:Location)`

- **Graph Anomaly Detection**
  - Detect fraud rings, circular flows, synthetic identities, and unusual clusters
  - Implemented with `networkx`, `scikit-learn`, and optionally `pytorch`

- **Risk Scoring Engine**
  - Aggregates features such as:
    - Transaction frequency and amounts
    - Connections to suspicious accounts
    - Device reuse and shared devices
    - Geographic anomalies and velocity
  - Produces a normalized risk score (0–100) with contributing factors

- **Explainable AI (Graph RAG)**
  - Retrieves relevant graph neighborhoods around risky entities
  - Converts relationships into textual context
  - Uses an LLM (via LangChain or LlamaIndex) to generate auditable explanations

- **Security Monitoring & SIEM-style Logging**
  - Logs: auth events, API access, alerts, model decisions, investigations, admin actions
  - Supports automated alerts for:
    - High risk scores
    - Suspicious transaction clusters
    - Repeated failed logins

---

## Frontend – Analyst & Admin UI

Stack:

- **Next.js (App Router)**
- **TypeScript**
- **Tailwind CSS**
- **ShadCN-style UI components**

Planned pages:

- **Dashboard (`/`)**
  - Summary KPIs: total transactions, open alerts, high-risk accounts
  - Time-series charts of alerts and transaction volumes
  - System health & data freshness
- **Fraud Alerts (`/alerts`)**
  - Paginated alerts table with:
    - Risk score and severity band
    - Entity references (accounts, users, devices)
    - Short explanation snippet
    - Status and assigned analyst
- **Entity Investigation (`/investigation`)**
  - Search and drill-down for users, accounts, transactions, devices
  - Panels for:
    - Entity profile and risk score
    - Relationship list and transaction history
    - AI explanation panel (Graph RAG)
- **Graph Visualization (`/graph`)**
  - Interactive graph view (D3.js or Cytoscape.js)
  - Nodes: User, Account, Transaction, Device, Location
  - Edges: owns, transfers, uses device, located in
- **Audit Logs (`/logs`)**
  - SIEM-style log viewer with filters on event type, actor, and time
- **Admin Panel (`/admin`)**
  - User/role management (Admin, Fraud Analyst, Auditor, Investigator)
  - System settings and model toggles

---

## Backend – FastAPI Services

Backend responsibilities:

- **Authentication & RBAC**
  - JWT-based auth (access/refresh tokens)
  - Role-based permissions for Admin, Fraud Analyst, Auditor, Investigator
- **Transaction Ingestion**
  - APIs and ingestion scripts to push transactions and entities
  - Writes to both Postgres and Neo4j
- **Graph & Risk APIs**
  - Query graph neighborhoods, paths, and related entities
  - Trigger risk scoring and anomaly detection
- **Alert Management**
  - Generate and persist alerts with explainability metadata
  - Expose list/detail/update APIs for the frontend
- **Explainability**
  - Endpoints to run the Graph RAG pipeline and return explanations
- **Audit Logging**
  - Central logging of security and system events

---

## Databases

- **Neo4j**
  - Primary source for entity relationships and graph queries
  - Stores entity nodes and relationship edges for financial behavior
- **PostgreSQL / Supabase**
  - Users, roles, permissions
  - Alerts, investigations, audit logs
  - System configuration and model metadata

---

## Deployment Overview

- **Frontend (Next.js)** – deployable on Vercel
- **Backend (FastAPI)** – Dockerized, deployable to any container-based platform (e.g. AWS ECS, GCP Cloud Run)
- **Databases**
  - Neo4j Aura / Neo4j cluster
  - Managed PostgreSQL (RDS, Cloud SQL) or Supabase

Example (to be refined later):

- `backend/Dockerfile` – container for FastAPI app
- `docker-compose.yml` – optional local stack with backend + Postgres + Neo4j

---

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.11+
- (Optional) Docker for Neo4j + Postgres

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs: [http://localhost:8000/api/docs](http://localhost:8000/api/docs)

### Demo Credentials

| Email | Password | Role |
|-------|----------|------|
| admin@runa-tantra.dev | admin123 | Admin |
| analyst@runa-tantra.dev | analyst123 | Fraud Analyst |

### Docker (Full Stack)

```bash
docker-compose up -d
```

Starts backend, Neo4j, and Postgres. Frontend runs separately with `npm run dev`.

### Database Schemas

- **Neo4j**: Run `database/neo4j/schema.cypher` in Neo4j Browser
- **Postgres**: Run `database/postgres/schema.sql` against your database

---

## Roadmap

- [x] Backend FastAPI skeleton with auth, RBAC, core APIs
- [x] Frontend dashboard (Dashboard, Alerts, Investigation, Graph, Explain, Logs, Admin)
- [x] ML modules (anomaly detection, risk scoring, graph analysis)
- [x] Neo4j and Postgres schemas
- [ ] Full Neo4j/Postgres integration (replace in-memory stores)
- [ ] Graph RAG with real LLM integration
- [ ] Production deployment configs

