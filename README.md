# EspoCRM Automated Test Suite

Automated UI tests for **https://demo.us.espocrm.com** using **Selenium + pytest**.

## Structure

```
espocrm_tests/
├── conftest.py        # Shared fixtures (driver, logged_in_driver)
├── test_espocrm.py    # 20 test cases × 2 scenarios = 40 test functions
├── requirements.txt
└── pytest.ini
```

## Test Cases (20 total — each has Positive + Negative)

| # | Test Class | Positive Scenario | Negative Scenario |
|---|-----------|-------------------|-------------------|
| TC-01 | Login | Valid credentials → dashboard | Invalid credentials → stay on login |
| TC-02 | Page Title | Title includes "EspoCRM" | Title is never blank |
| TC-03 | Navbar | Navbar present after login | No full nav on unauthenticated page |
| TC-04 | Accounts List | List view renders table | No HTTP error on accounts page |
| TC-05 | Contacts List | Contacts page loads content | Non-existent module causes no JS crash |
| TC-06 | Leads Create | Create Lead button visible | Empty lead form triggers validation |
| TC-07 | Opportunities | Opportunities list renders | Invalid record ID doesn't crash app |
| TC-08 | Search | Search bar present in header | Empty search doesn't crash |
| TC-09 | Calendar | Calendar widget renders | No broken images on calendar page |
| TC-10 | Reports | Reports module loads | Reports page has no 500 error |
| TC-11 | Tasks | Tasks list renders | Save without subject triggers validation |
| TC-12 | User Menu | User menu present in header | No excessive duplicate logout links |
| TC-13 | Emails | Email module accessible | Empty compose does not crash |
| TC-14 | Cases | Cases list renders | Number field rejects alpha input |
| TC-15 | Responsive | Desktop: no horizontal overflow | Mobile: body still has content |
| TC-16 | Pagination | Pagination controls present | Previous button disabled on page 1 |
| TC-17 | Logout | Logout clears session | Protected page requires auth after logout |
| TC-18 | Account Detail | Detail view opens from list | Invalid ID doesn't cause JS crash |
| TC-19 | Console Errors | Dashboard: no SEVERE JS errors | Contacts: no SEVERE JS errors |
| TC-20 | Kanban View | Kanban toggle available | Kanban column labels not blank |

## Prerequisites

- **Python 3.9+**
- **Google Chrome** (or Chromium) installed
- Internet access to `demo.us.espocrm.com`

## Installation

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate          # macOS/Linux
# venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt
```

ChromeDriver is downloaded automatically via `webdriver-manager`.

## Running the Tests

```bash
# Run all 40 tests with verbose output
pytest test_espocrm.py -v

# Run only positive scenarios
pytest test_espocrm.py -v -k "positive"

# Run only negative scenarios
pytest test_espocrm.py -v -k "negative"

# Run a specific test case (e.g. TC-04 Accounts)
pytest test_espocrm.py -v -k "TC04"

# Generate HTML report
pytest test_espocrm.py -v --html=report.html --self-contained-html

# Run with visible browser (remove headless flag in conftest.py first)
# In conftest.py, comment out: options.add_argument("--headless=new")
pytest test_espocrm.py -v
```

## Expected Output

```
collected 40 items

test_espocrm.py::TestTC01_Login::test_positive_login_with_valid_credentials   PASSED
test_espocrm.py::TestTC01_Login::test_negative_login_with_invalid_credentials  PASSED/SKIPPED
test_espocrm.py::TestTC02_PageTitle::test_positive_page_title_contains_espocrm PASSED
...
========================= 38 passed, 2 skipped in 4m 20s =========================
```

> Some tests may show **SKIPPED** when:
> - The demo site is auto-logged in (login form tests skip gracefully)
> - A module has no records to paginate

## Configuration

Edit the top of `conftest.py` to change credentials or URL:
```python
BASE_URL         = "https://demo.us.espocrm.com/?l=en_US"
VALID_USERNAME   = "admin"
VALID_PASSWORD   = "admin"
```

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `NoSuchDriverException` | Run `pip install webdriver-manager` |
| `SessionNotCreatedException` | Update Chrome to match chromedriver version |
| Tests time out | Increase `time.sleep()` values or check internet speed |
| All tests SKIP | Demo may be down — check the URL manually |
