from src.automation import By, OfficeStationAutomator
from src.spreadsheet import EmployeeRecord


class DummyElement:
    def __init__(self, driver: "DummyDriver", locator: tuple[str, str]):
        self.driver = driver
        self.locator = locator
        self.value = ""

    def clear(self) -> None:
        self.value = ""

    def send_keys(self, value: str) -> None:
        self.value = value
        self.driver.form_values[self.locator] = value

    def click(self) -> None:
        self.driver.clicked_locator = self.locator
        self.driver.current_url = (
            "https://www.officestation.jp/employee/retirement/confirmation"
        )


class DummyDriver:
    def __init__(self) -> None:
        self.last_url = ""
        self.current_url = ""
        self.form_values: dict[tuple[str, str], str] = {}
        self.clicked_locator: tuple[str, str] | None = None

    def get(self, url: str) -> None:
        self.last_url = url
        self.current_url = url

    def find_element(self, by: str, value: str) -> DummyElement:
        return DummyElement(self, (by, value))


def test_retirement_flow_populates_fields_and_confirms():
    driver = DummyDriver()
    automator = OfficeStationAutomator(driver=driver)
    record = EmployeeRecord(
        employee_id="A123",
        name="退職 太郎",
        retirement_date="2024-12-31",
        loss_reason="resignation",
    )

    automator.navigate_to_retirement_form()
    automator.populate_form_fields(record)
    confirmation_url = automator.proceed_to_confirmation()

    assert driver.last_url.endswith("/employee/retirement/input")
    assert driver.form_values[(By.CSS_SELECTOR, "input[name='employeeNumber']")] == "A123"
    assert driver.clicked_locator == (By.CSS_SELECTOR, "button[data-test='proceed-to-confirm']")
    assert confirmation_url.endswith("/employee/retirement/confirmation")
