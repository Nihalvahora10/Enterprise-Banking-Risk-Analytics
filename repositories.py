from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Loan

def upsert_loan(db: Session, values: dict) -> Loan:
    loan = db.get(Loan, values["loan_id"])
    if loan is None:
        loan = Loan(**values)
        db.add(loan)
    else:
        for key, value in values.items():
            setattr(loan, key, value)
    db.commit()
    db.refresh(loan)
    return loan

def list_loans(db: Session, *, risk_band: str | None = None, limit: int = 100, offset: int = 0):
    stmt = select(Loan)
    if risk_band:
        stmt = stmt.where(Loan.risk_band == risk_band.upper())
    return list(db.scalars(stmt.order_by(Loan.loan_id).limit(limit).offset(offset)).all())
