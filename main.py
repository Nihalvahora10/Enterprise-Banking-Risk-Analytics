import logging
import uuid
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session
from app.config import settings
from app.database import Base, engine, get_db
from app.models import Loan
from app.schemas import LoanCreate, LoanInput, LoanRead
from app.repositories import list_loans, upsert_loan
from app.services.risk import assess_risk
from app.services.portfolio import portfolio_summary

logging.basicConfig(level=settings.log_level, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("banking_analytics")
Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="1.0.0", description="Demo banking portfolio analytics API")

def build_record(payload: dict, loan_id: str) -> dict:
    assessment = assess_risk(
        credit_score=payload["credit_score"], annual_income=payload["annual_income"],
        loan_amount=payload["loan_amount"], days_past_due=payload["days_past_due"],
        interest_rate=payload["interest_rate"])
    return {**payload, "loan_id": loan_id, "risk_score": assessment.score,
            "risk_band": assessment.band, "risk_reasons": ",".join(assessment.reasons)}

@app.get("/health")
def health():
    return {"status": "healthy", "service": "banking-analytics"}

@app.post("/api/v1/loans", response_model=LoanRead, status_code=201)
def create_loan(payload: LoanCreate, db: Session = Depends(get_db)):
    loan_id = f"LN-{uuid.uuid4().hex[:12].upper()}"
    record = build_record(payload.model_dump(), loan_id)
    return upsert_loan(db, record)

@app.post("/api/v1/loans/ingest", response_model=LoanRead)
def ingest_loan(payload: LoanInput, db: Session = Depends(get_db)):
    record = build_record(payload.model_dump(exclude={"loan_id"}), payload.loan_id)
    logger.info("Ingesting loan_id=%s", payload.loan_id)
    return upsert_loan(db, record)

@app.get("/api/v1/loans", response_model=list[LoanRead])
def get_loans(risk_band: str | None = Query(default=None, pattern="^(LOW|MEDIUM|HIGH)$"),
              limit: int = Query(default=100, ge=1, le=500),
              offset: int = Query(default=0, ge=0), db: Session = Depends(get_db)):
    return list_loans(db, risk_band=risk_band, limit=limit, offset=offset)

@app.get("/api/v1/loans/{loan_id}", response_model=LoanRead)
def get_loan(loan_id: str, db: Session = Depends(get_db)):
    loan = db.get(Loan, loan_id)
    if loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    return loan

@app.get("/api/v1/portfolio/summary")
def get_portfolio_summary(db: Session = Depends(get_db)):
    return portfolio_summary(db)
