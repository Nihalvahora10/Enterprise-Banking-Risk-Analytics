from pydantic import BaseModel, Field, ConfigDict

class LoanInput(BaseModel):
    loan_id: str = Field(min_length=3, max_length=40)
    customer_id: str = Field(min_length=2, max_length=40)
    loan_amount: float = Field(gt=0, le=100_000_000)
    annual_income: float = Field(gt=0, le=100_000_000)
    credit_score: int = Field(ge=300, le=850)
    interest_rate: float = Field(ge=0, le=60)
    term_months: int = Field(ge=1, le=600)
    days_past_due: int = Field(default=0, ge=0, le=3650)

class LoanCreate(BaseModel):
    customer_id: str = Field(min_length=2, max_length=40)
    loan_amount: float = Field(gt=0, le=100_000_000)
    annual_income: float = Field(gt=0, le=100_000_000)
    credit_score: int = Field(ge=300, le=850)
    interest_rate: float = Field(ge=0, le=60)
    term_months: int = Field(ge=1, le=600)
    days_past_due: int = Field(default=0, ge=0, le=3650)

class LoanRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    loan_id: str
    customer_id: str
    loan_amount: float
    annual_income: float
    credit_score: int
    interest_rate: float
    term_months: int
    days_past_due: int
    risk_score: int
    risk_band: str
    risk_reasons: str
