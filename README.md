# SauceDemo Automation

UI test automation framework for [SauceDemo](https://www.saucedemo.com), a demo e-commerce site. Built with **Python, Selenium WebDriver and Pytest** using the **Page Object Model (POM)**.

The suite covers the full customer journey: login, product browsing and sorting, cart, checkout, order overview, logout, plus five end-to-end purchase and session workflows.

## Tech Stack

- Python 3
- Selenium WebDriver 4
- Pytest
- pytest-html (HTML reports)
- Page Object Model design pattern

## Project Structure

```
SauceDemoAutomation/
├── Pages/                 # Page objects
│   ├── base_page.py       # Shared helpers: waits, click, type, navigation
│   ├── login.py
│   ├── inventory.py
│   ├── product.py
│   ├── cart.py
│   ├── checkout.py
│   ├── overview.py
│   └── confirmation.py
├── Tests/                 # Test modules
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_overview.py
│   ├── test_logout.py
│   └── test_e2e_purchase.py
├── TestData/              # JSON test data (users, products, checkout)
├── Utilities/             # Config and loaders for test data
├── conftest.py            # Fixtures (driver, page objects, logged-out state)
├── pytest.ini             # Pytest and report configuration
└── requirements.txt
```

## Test Coverage

| Module | What is verified |
|--------|------------------|
| Login | Valid login, invalid credentials, empty fields, locked-out user, password masking |
| Inventory | Product list, names and prices, sorting (A-Z, Z-A, price low-high, high-low), product details, cart badge |
| Cart | Adding and removing products, cart contents, continue shopping, proceed to checkout |
| Checkout | Valid form submission, validation errors for each missing field |
| Overview | Product list, item total, tax (8%), total calculation, finish and cancel |
| Logout | Logout from the menu, protected pages are not accessible afterwards |
| End-to-end | Five complete workflows (see below) |

### End-to-end workflows

| ID | Workflow |
|----|----------|
| E2E-001 | Login, add a product, checkout, complete the order |
| E2E-002 | Purchase of multiple products, subtotal and confirmation verified |
| E2E-003 | Add three products, remove one in the cart, complete checkout with the remaining two |
| E2E-004 | Submit an empty checkout form, verify validation, enter valid data, complete the order |
| E2E-005 | Login, logout, then try to open the inventory page directly and verify access is denied |

## Design Decisions

- **Page Object Model.** Locators and page actions live in `Pages/`, tests contain only scenarios and assertions.
- **Explicit waits only.** No implicit waits and no `time.sleep`. Every page object waits for a page-specific element before the test continues, which avoids race conditions and `StaleElementReferenceException`.
- **Locator priority.** ID, then `data-test`, then CSS selector, with XPath as the last option.
- **Data-driven tests.** Credentials, products and checkout data are stored in JSON files and fed to tests with `pytest.mark.parametrize` and readable test IDs.
- **Fixtures.** `conftest.py` provides the browser and the page objects, so tests stay short and independent.

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Google Chrome (Selenium Manager downloads the matching driver automatically)

### Installation

```bash
git clone https://github.com/ilhamalieff/SauceDemoAutomation.git
cd SauceDemoAutomation
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

### Running the tests

```bash
# all tests
pytest -v

# a single module
pytest -v Tests/test_login.py

# only the end-to-end workflows
pytest -v Tests/test_e2e_purchase.py
```

### Test report

Each run generates a self-contained HTML report:

```
reports/report.html
```

Open it in a browser to see results, durations and failure details.

## Notes on the Test Plan

- **TC006** was removed from the suite.
- **TC023** is covered by TC017 to TC019.
- **TC028** is covered by TC024.

## Author

Ilham Aliyev, QA Automation portfolio project.
