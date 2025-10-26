"""CLI entry point for Office Station automation."""
from __future__ import annotations

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from . import config, logger, spreadsheet
from .automation import OfficeStationAutomator


def _build_driver(headless: bool) -> webdriver.Chrome:
    options = Options()
    options.add_argument("--window-size=1280,1024")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    if headless:
        options.add_argument("--headless=new")

    return webdriver.Chrome(options=options)


def main() -> None:
    log = logger.configure_logging()
    log.info("Loading configuration...")

    try:
        settings = config.load_settings()
    except ValueError as exc:
        log.error("Configuration error: %s", exc)
        raise

    log.info("Loaded spreadsheet id %s", settings.spreadsheet_id)
    log.info("Headless mode: %s", settings.headless)

    records_path = Path("data/sample_employees.csv")
    records = spreadsheet.load_records_from_csv(records_path)
    if not records:
        log.error("No employee records found at %s", records_path)
        raise SystemExit(1)

    log.info("Preparing Chrome driver")
    driver = _build_driver(settings.headless)

    automator = OfficeStationAutomator(driver=driver, logger=log)

    try:
        automator.wait_for_manual_login()
        confirmation_url = automator.run_retirement_flow(records[0])
        log.info("Reached confirmation screen at %s", confirmation_url)
    finally:
        log.info("Closing browser session")
        driver.quit()


if __name__ == "__main__":
    main()
