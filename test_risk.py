from app.services.risk import assess_risk

def test_low_risk_profile():
    result = assess_risk(credit_score=780, annual_income=100000, loan_amount=100000,
                         days_past_due=0, interest_rate=6.0)
    assert result.band == "LOW"
    assert result.score == 0

def test_high_risk_profile():
    result = assess_risk(credit_score=520, annual_income=50000, loan_amount=350000,
                         days_past_due=120, interest_rate=18.0)
    assert result.band == "HIGH"
    assert result.score == 100
    assert "SEVERE_DELINQUENCY" in result.reasons
