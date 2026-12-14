import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Enterprise Banking Risk Analytics")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./banking_analytics.db")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
