# Testing Guide

This document explains how to exercise the current scaffolding and how to run
through the manual checks that mimic the real Office Station flow. The guidance
assumes you are using the test spreadsheets that were shared in the project
discussion:

* **Employee intake spreadsheet** – [Google Sheets link][employee-sheet]
* **Form submission results spreadsheet** – [Google Sheets link][result-sheet]

> ℹ️ The repository does not ship real credentials. Share both spreadsheets with
> the Google service account (or Google user) that you plan to use during
> testing so that the API can read and update them.

## 1. Environment configuration

1. Copy `.env.example` to `.env` and fill in the Office Station credentials.
2. Add the following testing-oriented variables so that future integration work
   can find the Google Sheets resources:

   ```ini
   # Spreadsheet that lists employees and their procedure category/type
   TEST_EMPLOYEE_SHEET_ID="17u7zQshhlKWcQQjTSx2GOdUNVORuQhOnnQcIzMSol2w"

   # Sheet that will receive the simulated form submissions
   TEST_RESULT_SHEET_ID="1q-4Ik-a2YzAQqaiXy-yJfruBzvP-QROnSTv4XtlloZ0"

   # Local path to the Google service account JSON key used by gspread
   GOOGLE_SERVICE_ACCOUNT_KEY="/absolute/path/to/service-account.json"
   ```

3. Install the Python dependencies and activate the virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

## 2. Automated test suite

The repository already contains unit, integration, and end-to-end (E2E) test
shells. They currently validate the behaviour of the scaffolding and are the
entry point for future Selenium automation tests.

Run the entire suite with:

```bash
pytest
```

Expected outcomes:

* **Unit tests** confirm that CSV parsing works (using `data/sample_employees.csv`).
* **Integration tests** assert that the Selenium automation stubs still raise
  `NotImplementedError`, reminding us that real logic has to be added.
* **E2E tests** mirror the integration checks and will start covering browser
  automation once the full workflow is implemented.

## 3. Manual end-to-end rehearsal

Until the Google Sheets integration is complete, you can still run through a
manual rehearsal that follows the intended production flow:

1. Open the employee intake sheet and add (or duplicate) a row you would like to
   process. Ensure that:
   * Column **F (手続きカテゴリ)** is set either to an entry procedure or to a
     retirement procedure.
   * Column **G (手続き種類)** is consistent with the category (for example,
     「退職」 for retirement, 「入社」 for hiring).
   * The hyperlink embedded in column **F** points to the appropriate row in the
     form submission results spreadsheet.
2. Launch the CLI with `python -m src.main`. The script will:
   * Load the environment variables.
   * Load the local CSV sample data (as a stand-in for the spreadsheet API).
   * Start Selenium and pause to let you complete the Office Station login.
3. After logging in manually, press **Enter** in the terminal to resume the
   script. It will navigate to the Office Station top page and then stop because
   the detailed form automation still needs to be developed.
4. Review `logs/automation.log` to confirm the run metadata was written.

When the spreadsheet integration is wired up, this manual path will evolve into
an automated one:

* The loader will read each row from the employee spreadsheet, retrieve the
  hyperlink associated with column F, and decide whether the row is an entry or
  retirement flow based on the F/G column pair.
* The result sheet URL will be opened, and Selenium will populate the form in the
  Office Station UI up to the confirmation screen.

## 4. Checklist for future automated validation

To ensure comprehensive regression coverage once the automation is in place,
plan to extend the pytest suite with the following scenarios:

1. **Classification logic** – Given a pair of category/type labels from columns
   F/G, assert that the helper returns `"entry"` or `"retirement"` as expected.
2. **Hyperlink extraction** – Mock the Google Sheets client to verify that the
   hyperlink embedded in column F is picked up even when a friendly label is
   displayed in the cell.
3. **Result sheet updates** – Confirm that the Selenium flow writes the expected
   values back to the result spreadsheet (can be covered with a fake client in
   unit tests and a real sheet in E2E tests).

Keeping these tests green—locally and in CI—will give confidence that both the
Office Station UI automation and the spreadsheet integrations continue to work
as expected.

[employee-sheet]: https://docs.google.com/spreadsheets/d/17u7zQshhlKWcQQjTSx2GOdUNVORuQhOnnQcIzMSol2w/edit
[result-sheet]: https://docs.google.com/spreadsheets/d/1q-4Ik-a2YzAQqaiXy-yJfruBzvP-QROnSTv4XtlloZ0/edit
