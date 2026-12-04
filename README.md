# Selenium + Pytest Booking Tests

A data-driven UI test framework for an **event & package booking marketplace**, built with **Python, Selenium WebDriver and pytest** using the **Page Object Model**. Test cases are read from an Excel regression spreadsheet, one sheet per feature area.

## Features
- Page Object Model (`pages/`) with a reusable `BasePage` (explicit waits, click, type)
- Data-driven tests: `pytest.mark.parametrize` over rows from Excel via pandas
- Headless Chrome fixture with an isolated temporary profile, ChromeDriver managed automatically
- Site under test and data file set with environment variables

## Coverage
Landing page · search, tags & filters · booking · guest-user booking · host user · vendor · email notifications · exit pop-up · reviews · wishlist · time zones · smoke suite

## Structure
```
automation_tests/
  conftest.py          # setup_browser fixture (headless Chrome)
  config.py            # BASE_URL
  pages/               # Page Objects
    base_page.py
    landing_page.py
  tests/               # one module per feature area
  utils/excel_reader.py
data/                  # put the regression spreadsheet here (not committed)
```

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
export BASE_URL=https://your-staging-site.com/
export TEST_DATA_PATH=data/regression_suite.xlsx
pytest
```
Windows PowerShell: `$env:BASE_URL="https://your-staging-site.com/"; pytest`

If the spreadsheet is missing, the data-driven tests are skipped instead of erroring.
`tests/test_simple.py` is a quick check that Chrome and ChromeDriver start correctly.

## Next steps
- Add Page Objects for search, checkout, account and vendor screens
- Fill in the placeholder steps and assertions in each test module
- Add HTML reports (`pytest-html`) and a GitHub Actions workflow
