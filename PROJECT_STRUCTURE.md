# Project structure

```text
enterprise_banking_analytics/
├── app/
│   ├── services/       # Risk and portfolio domain services
│   ├── cli.py          # CSV batch ingestion
│   ├── config.py       # Environment-driven settings
│   ├── database.py     # SQLAlchemy engine/session
│   ├── main.py         # FastAPI routes
│   ├── models.py       # Loan persistence model
│   ├── repositories.py # Data access
│   └── schemas.py      # Pydantic contracts
├── data/loans.csv
├── docs/
├── scripts/load_sample_data.py
├── tests/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
