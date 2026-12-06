# QA Hybrid Automation Framework

![Tests](https://github.com/mayur1303/qa-hybrid-framework/actions/workflows/tests.yml/badge.svg)

A Python test automation framework that covers both **UI** and **API** testing, with CI on GitHub Actions.

| Layer | Application under test |
|-------|------------------------|
| UI    | [SauceDemo](https://www.saucedemo.com) |
| API   | [Restful-Booker](https://restful-booker.herokuapp.com) |

## Tech stack
Python 3.10+ · pytest · Selenium 4 · Requests · jsonschema · pytest-html · pytest-xdist · GitHub Actions

## Features
- **Page Object Model** for UI tests (`pages/`)
- **API client wrapper** for reusable requests (`api/`)
- **Data-driven tests** using JSON and `pytest.mark.parametrize`
- **JSON schema validation** of API responses
- **Fixtures** for browser setup, auth token, and test data creation/cleanup
- **Screenshot on failure** for UI tests
- **Markers**: `smoke`, `regression`, `ui`, `api`, `negative`
- **Parallel execution** with pytest-xdist
- **CI pipeline** running API and UI jobs separately, uploading HTML reports

## Project structure
```
├── .github/workflows/tests.yml   CI pipeline
├── api/booking_client.py         API wrapper
├── config/config.py              URLs and credentials for the demo apps
├── pages/                        Page objects (base, login, inventory)
├── tests/ui/                     UI tests
├── tests/api/                    API tests (CRUD + negative)
├── test_data/users.json          Test data
├── utils/helpers.py              Helper functions
├── conftest.py                   Fixtures and hooks
└── pytest.ini                    Config and markers
```

## Setup
```bash
git clone https://github.com/mayur1303/qa-hybrid-framework.git
cd qa-hybrid-framework
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Google Chrome must be installed (Selenium Manager downloads the driver automatically).

## Run tests
```bash
pytest                                   # everything
pytest -m smoke                          # smoke tests only
pytest tests/api                         # API tests only
pytest tests/ui --headless               # UI tests without opening a browser
pytest -n 3                              # parallel run
pytest --html=reports/report.html --self-contained-html
```
Failure screenshots are saved to `reports/screenshots/`.

## Test coverage
**UI:** valid/invalid/locked-out login, logout, product listing, add/remove cart, cart verification, sorting.
**API:** create, read, update, patch, delete bookings, schema validation, response time, invalid token, bad credentials, missing fields, nonexistent ID.

## Future improvements
- Allure reporting
- Docker / Selenium Grid
- Cross-browser runs
- Hybrid flow: create data via API, verify in UI
