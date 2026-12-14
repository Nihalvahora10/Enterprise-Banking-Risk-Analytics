from collections import Counter
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Loan

def portfolio_summary(db: Session) -> dict:
    loans = list(db.scalars(select(Loan)).all())
    count = len(loans)
    exposure = sum(x.loan_amount for x in loans)
    weighted_rate = (sum(x.loan_amount * x.interest_rate for x in loans) / exposure) if exposure else 0.0
    delinquent = [x for x in loans if x.days_past_due >= 30]
    npl = [x for x in loans if x.days_past_due >= 90]
    bands = Counter(x.risk_band for x in loans)
    return {
        "loan_count": count,
        "total_exposure": round(exposure, 2),
        "weighted_average_interest_rate": round(weighted_rate, 3),
        "delinquency_rate": round(len(delinquent) / count, 4) if count else 0.0,
        "npl_ratio": round(len(npl) / count, 4) if count else 0.0,
        "risk_band_distribution": dict(bands),
    }
