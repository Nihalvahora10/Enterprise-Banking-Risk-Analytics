from dataclasses import dataclass

@dataclass(frozen=True)
class RiskAssessment:
    score: int
    band: str
    reasons: tuple[str, ...]

def assess_risk(*, credit_score: int, annual_income: float, loan_amount: float,
                days_past_due: int, interest_rate: float) -> RiskAssessment:
    """Transparent illustrative rules. Higher score means higher risk."""
    score = 0
    reasons = []
    if credit_score < 580:
        score += 40; reasons.append("LOW_CREDIT_SCORE")
    elif credit_score < 670:
        score += 20; reasons.append("FAIR_CREDIT_SCORE")
    if loan_amount / annual_income > 5:
        score += 25; reasons.append("HIGH_DEBT_TO_INCOME_PROXY")
    elif loan_amount / annual_income > 3:
        score += 12; reasons.append("ELEVATED_DEBT_TO_INCOME_PROXY")
    if days_past_due >= 90:
        score += 35; reasons.append("SEVERE_DELINQUENCY")
    elif days_past_due >= 30:
        score += 20; reasons.append("DELINQUENCY")
    if interest_rate >= 15:
        score += 10; reasons.append("HIGH_INTEREST_RATE")
    score = min(score, 100)
    band = "HIGH" if score >= 60 else "MEDIUM" if score >= 25 else "LOW"
    if not reasons:
        reasons.append("NO_BASELINE_RULES_TRIGGERED")
    return RiskAssessment(score=score, band=band, reasons=tuple(reasons))
