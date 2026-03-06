# R̥ṇaTantra Architecture

## System Overview

R̥ṇaTantra is a full-stack financial intelligence platform with:

1. **Next.js frontend** – analyst dashboard, graph visualization, investigation tools
2. **FastAPI backend** – REST APIs, auth, RBAC
3. **ML modules** – anomaly detection, risk scoring, graph analysis
4. **Neo4j** – financial knowledge graph
5. **PostgreSQL** – users, alerts, investigations, audit logs
6. **Graph RAG** – explainable AI for risk decisions

## Data Flow

```
Transaction Ingestion → Postgres + Neo4j
                    ↓
Risk Engine (ML) ← Graph Queries (Neo4j)
                    ↓
Alerts + Explanations (Graph RAG)
                    ↓
Dashboard UI
```

## API Structure

| Prefix | Purpose |
|--------|---------|
| `/api/auth` | Login, JWT, current user |
| `/api/transactions` | Ingest, list transactions |
| `/api/graph` | Entity neighborhoods, graph queries |
| `/api/alerts` | List, get fraud alerts |
| `/api/explain` | AI risk explanations |
| `/api/audit` | Audit logs |
| `/api/admin` | User/role management |

## RBAC Roles

- **Admin** – full access
- **Fraud Analyst** – alerts, investigations, transactions
- **Auditor** – read-only alerts, audit logs
- **Investigator** – alerts, investigations

## Graph Schema (Neo4j)

- **Nodes**: User, Account, Transaction, Device, Location
- **Edges**: OWNS, SENDS, TO, USES, LOCATED_IN
