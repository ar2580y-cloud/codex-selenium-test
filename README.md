# Office Station Automation

This repository contains automation for submitting retirement procedures in Office Station using Selenium. The project reads employee information from a spreadsheet, guides a manual login, populates the retirement form, and navigates to the confirmation screen so a human can review the request before final submission.

## Getting Started

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and provide the required credentials.
3. Generate sample data for tests:
   ```bash
   python scripts/create_sample_data.py
   ```
4. Run the CLI entry point:
   ```bash
   python -m src.main
   ```

## Tests

Unit, integration, and end-to-end tests cover the CSV ingestion logic and the automated Selenium workflow (using fake drivers). See [`docs/TESTING_GUIDE.md`](docs/TESTING_GUIDE.md) for a walkthrough that combines automated checks with manual rehearsal steps using the shared Google Sheets.

```bash
pytest
```
