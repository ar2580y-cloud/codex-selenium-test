"""Configuration helpers for the Office Station automation."""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Dict


def _load_dotenv(path: Path | None) -> None:
    """Minimal .env loader to avoid external dependencies."""
    target = path if path is not None else Path(".env")
    if not target.exists():
        return
    for line in target.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


@dataclass(frozen=True)
class Settings:
    office_station_id: str
    office_station_password: str
    spreadsheet_id: str
    headless: bool = False


def load_settings(env_path: Path | None = None) -> Settings:
    """Load configuration values from the environment or a .env file."""
    _load_dotenv(env_path)

    required_keys: Dict[str, str] = {
        "OFFICE_STATION_ID": os.getenv("OFFICE_STATION_ID", ""),
        "OFFICE_STATION_PASSWORD": os.getenv("OFFICE_STATION_PASSWORD", ""),
        "TEST_SPREADSHEET_ID": os.getenv("TEST_SPREADSHEET_ID", ""),
    }

    missing = [key for key, value in required_keys.items() if not value]
    if missing:
        missing_csv = ", ".join(missing)
        raise ValueError(f"Missing required environment variables: {missing_csv}")

    headless = os.getenv("SELENIUM_HEADLESS", "false").lower() in {"1", "true", "yes"}

    return Settings(
        office_station_id=required_keys["OFFICE_STATION_ID"],
        office_station_password=required_keys["OFFICE_STATION_PASSWORD"],
        spreadsheet_id=required_keys["TEST_SPREADSHEET_ID"],
        headless=headless,
    )
