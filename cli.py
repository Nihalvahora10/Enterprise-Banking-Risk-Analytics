import argparse
import pandas as pd
from app.database import Base, engine, SessionLocal
from app.main import build_record
from app.repositories import upsert_loan

REQUIRED = {"loan_id", "customer_id", "loan_amount", "annual_income", "credit_score",
            "interest_rate", "term_months", "days_past_due"}

def ingest_csv(path: str) -> int:
    frame = pd.read_csv(path)
    missing = REQUIRED - set(frame.columns)
    if missing:
        raise ValueError(f"CSV missing required columns: {sorted(missing)}")
    Base.metadata.create_all(bind=engine)
    count = 0
    with SessionLocal() as db:
        for row in frame.to_dict(orient="records"):
            record = build_record(row, str(row["loan_id"]))
            upsert_loan(db, record)
            count += 1
    return count

def main():
    parser = argparse.ArgumentParser(description="Banking analytics ingestion CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest")
    ingest.add_argument("csv_path")
    args = parser.parse_args()
    if args.command == "ingest":
        print(f"Successfully ingested {ingest_csv(args.csv_path)} records")

if __name__ == "__main__":
    main()
