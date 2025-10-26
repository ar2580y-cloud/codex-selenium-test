from src.automation import By, OfficeStationAutomator
from src.spreadsheet import EmployeeRecord


class FakeElement:
    def __init__(self, driver: "FakeDriver", locator: tuple[str, str]):
        self.driver = driver
        self.locator = locator

    def clear(self) -> None:
        pass

    def send_keys(self, value: str) -> None:
        self.driver.data[self.locator] = value

    def click(self) -> None:
        self.driver.clicked = True
        self.driver.current_url = (
            "https://www.officestation.jp/employee/retirement/confirmation"
        )


class FakeDriver:
    def __init__(self) -> None:
        self.history: list[str] = []
        self.current_url = ""
        self.data: dict[tuple[str, str], str] = {}
        self.clicked = False

    def get(self, url: str) -> None:
        self.history.append(url)
        self.current_url = url

    def find_element(self, by: str, value: str) -> FakeElement:
        return FakeElement(self, (by, value))


def test_run_retirement_flow_returns_confirmation_url():
    driver = FakeDriver()
    automator = OfficeStationAutomator(driver=driver)
    record = EmployeeRecord(
        employee_id="A777",
        name="確認 太郎",
        retirement_date="2025-01-15",
        loss_reason="retirement",
    )

    confirmation_url = automator.run_retirement_flow(record)

    assert driver.history[0].endswith("/employee/retirement/input")
    assert driver.data[(By.CSS_SELECTOR, "input[name='employeeNumber']")] == "A777"
    assert confirmation_url.endswith("/employee/retirement/confirmation")
    assert driver.clicked is True
