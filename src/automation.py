"""Selenium automation helpers for Office Station workflows."""
from __future__ import annotations

from dataclasses import dataclass, field
import logging
import time
from typing import Dict, Protocol, Tuple

try:  # pragma: no cover - executed only when Selenium is available
    from selenium.webdriver.common.by import By  # type: ignore
except ModuleNotFoundError:  # pragma: no cover - fallback for test environments
    class _By:
        CSS_SELECTOR = "css selector"

    By = _By()  # type: ignore

from .spreadsheet import EmployeeRecord


class Browser(Protocol):
    """Protocol describing the minimal browser driver surface we rely on."""

    current_url: str

    def get(self, url: str) -> None:
        """Navigate to the provided URL."""

    def find_element(self, by: str, value: str):  # pragma: no cover - Selenium interface
        """Return a Selenium WebElement compatible instance."""


Locator = Tuple[str, str]


@dataclass
class OfficeStationAutomator:
    """Encapsulates the steps needed to reach the confirmation screen."""

    driver: Browser
    base_url: str = "https://www.officestation.jp"
    logger: logging.Logger = field(
        default_factory=lambda: logging.getLogger("office_station_automation.automation")
    )

    RETIREMENT_FORM_PATH: str = "/employee/retirement/input"
    CONFIRMATION_PATH: str = "/employee/retirement/confirmation"

    FIELD_LOCATORS: Dict[str, Locator] = field(
        default_factory=lambda: {
            "employee_id": (By.CSS_SELECTOR, "input[name='employeeNumber']"),
            "name": (By.CSS_SELECTOR, "input[name='employeeName']"),
            "retirement_date": (By.CSS_SELECTOR, "input[name='retirementDate']"),
            "loss_reason": (By.CSS_SELECTOR, "select[name='lossReason']"),
        }
    )
    CONFIRM_BUTTON: Locator = (By.CSS_SELECTOR, "button[data-test='proceed-to-confirm']")

    def __post_init__(self) -> None:
        self.base_url = self.base_url.rstrip("/")
        self.form_url = f"{self.base_url}{self.RETIREMENT_FORM_PATH}"
        self.confirmation_url = f"{self.base_url}{self.CONFIRMATION_PATH}"

    def wait_for_manual_login(self) -> None:
        """Pause execution so a human can complete the secure login."""

        self.logger.info("Waiting for manual login at %s", self.base_url)
        input(
            "\nPlease complete the Office Station login manually, then press Enter to continue..."
        )

    def navigate_to_retirement_form(self) -> None:
        """Open the retirement form after authentication."""

        self.logger.info("Navigating to retirement form: %s", self.form_url)
        self.driver.get(self.form_url)

    def populate_form_fields(self, record: EmployeeRecord) -> None:
        """Fill the retirement form using the provided employee record."""

        self.logger.info("Populating retirement form for %s", record.employee_id)
        field_values = {
            "employee_id": record.employee_id,
            "name": record.name,
            "retirement_date": record.retirement_date,
            "loss_reason": record.loss_reason,
        }

        for field, value in field_values.items():
            locator = self.FIELD_LOCATORS[field]
            element = self.driver.find_element(*locator)
            if hasattr(element, "clear"):
                element.clear()
            element.send_keys(value)
            self.logger.debug("Filled %s with %s", field, value)

    def proceed_to_confirmation(self) -> str:
        """Submit the form and return the resulting confirmation URL."""

        self.logger.info("Proceeding to confirmation screen")
        button = self.driver.find_element(*self.CONFIRM_BUTTON)
        button.click()
        time.sleep(0.5)
        current_url = getattr(self.driver, "current_url", "")
        if not current_url:
            current_url = self.confirmation_url
        self.logger.info("Confirmation screen URL: %s", current_url)
        return current_url

    def run_retirement_flow(self, record: EmployeeRecord) -> str:
        """Execute the full retirement flow and return the confirmation URL."""

        self.navigate_to_retirement_form()
        self.populate_form_fields(record)
        return self.proceed_to_confirmation()
