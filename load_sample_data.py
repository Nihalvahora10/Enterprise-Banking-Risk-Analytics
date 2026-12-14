from app.cli import ingest_csv
from pathlib import Path

if __name__ == "__main__":
    count = ingest_csv(str(Path(__file__).resolve().parents[1] / "data" / "loans.csv"))
    print(f"Loaded {count} sample loan records")
