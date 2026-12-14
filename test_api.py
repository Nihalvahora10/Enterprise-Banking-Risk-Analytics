from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_ingest_and_fetch_loan():
    Base.metadata.create_all(bind=engine)
    payload = {"loan_id":"LN-TEST-001","customer_id":"C-TEST","loan_amount":100000,
               "annual_income":80000,"credit_score":720,"interest_rate":7.2,
               "term_months":180,"days_past_due":0}
    created = client.post("/api/v1/loans/ingest", json=payload)
    assert created.status_code == 200
    fetched = client.get("/api/v1/loans/LN-TEST-001")
    assert fetched.status_code == 200
    assert fetched.json()["risk_band"] == "LOW"
