# Architecture and design

## Layer responsibilities
- `app/main.py`: HTTP transport, request validation, response serialization.
- `app/schemas.py`: external data contracts and validation constraints.
- `app/services/`: business rules independent of HTTP.
- `app/repositories.py`: persistence operations.
- `app/models.py`: relational persistence model.
- `app/cli.py`: batch ingestion entry point.

## Risk rules
The score is a transparent demonstration rule set (0-100). It combines credit-score bands, a loan-to-income proxy, delinquency age, and interest-rate thresholds. The score is **not** a probability of default and the loan-to-income proxy is not a regulatory debt-to-income calculation.

## Production evolution
- PostgreSQL + Alembic migrations
- OAuth2/OIDC and role-based access control
- PII encryption/tokenization and field-level access
- immutable audit event table and data lineage
- queue-based ingestion (Kafka/Azure Service Bus)
- metrics, tracing, dashboards, alerting
- model-risk governance and fairness evaluation
