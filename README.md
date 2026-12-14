# Enterprise Banking Risk & Loan Portfolio Analytics Platform

A production-style Python portfolio project demonstrating senior-level engineering practices for a fictional retail/commercial bank. It ingests loan applications and account snapshots, validates records, calculates credit-risk indicators, exposes REST APIs, and produces portfolio analytics.

> **Important:** This is a portfolio/demo system. It is not a credit-decision engine and must not be used for real lending decisions without legal, compliance, model-risk, security, and data-governance review.

## Business capabilities
- Loan application and portfolio data validation
- Risk segmentation using transparent, configurable rules
- Portfolio KPIs: exposure, weighted average interest rate, delinquency rate, NPL ratio, and risk-band distribution
- FastAPI endpoints with pagination and filtering
- CSV ingestion CLI and reproducible sample data
- Unit and API tests, Docker, GitHub Actions, structured logging, and configuration via environment variables

## Architecture
```text
CSV / upstream core-banking feed
            |
            v
    Ingestion + validation
            |
            v
    Domain services (risk + portfolio metrics)
            |
            v
    FastAPI application ----> API consumers / dashboards
            |
            v
    SQLAlchemy repository --> SQLite demo DB (swap for PostgreSQL)
```

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/load_sample_data.py
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## API examples
```bash
curl http://127.0.0.1:8000/health
curl "http://127.0.0.1:8000/api/v1/loans?risk_band=HIGH"
curl http://127.0.0.1:8000/api/v1/portfolio/summary
curl -X POST http://127.0.0.1:8000/api/v1/loans/ingest \
  -H "Content-Type: application/json" \
  -d '{"customer_id":"C1001","loan_amount":250000,"annual_income":90000,"credit_score":710,"interest_rate":7.25,"term_months":360,"days_past_due":0}'
```

## Run tests
```bash
pytest -q
```

## Ingest a CSV
```bash
python -m app.cli ingest data/loans.csv
```

## Senior-engineering discussion points
1. **Boundaries:** API, domain services, persistence, and ingestion are separated.
2. **Risk explainability:** the baseline score is deterministic and reason-coded; no opaque ML model is used.
3. **Data quality:** invalid or missing financial values are rejected at the boundary.
4. **Idempotency:** loan records use a stable `loan_id`; ingestion upserts existing records.
5. **Operational readiness:** health endpoint, structured logs, environment configuration, container build, CI tests.
6. **Scale path:** replace SQLite with PostgreSQL, add Alembic migrations, message queue ingestion, object storage, secrets manager, observability, and role-based authorization.
7. **Governance:** add fairness testing, model validation, audit trails, explainability review, retention policies, and approval workflows before any production credit use.

## Suggested GitHub presentation
Repository name: `enterprise-banking-risk-analytics`

Suggested description:
"Enterprise-style Python platform for loan data ingestion, explainable credit-risk segmentation, and banking portfolio analytics using FastAPI, SQLAlchemy, Pandas, and Pytest."

Suggested topics: `python`, `fastapi`, `banking`, `credit-risk`, `fintech`, `sqlalchemy`, `pandas`, `pytest`, `data-engineering`, `rest-api`.

## Project structure
See `docs/PROJECT_STRUCTURE.md` and `docs/ARCHITECTURE.md`.
