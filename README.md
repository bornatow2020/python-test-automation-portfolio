# Python test automation portfolio

![tests](https://github.com/bornatow2020/python-test-automation-portfolio/actions/workflows/tests.yml/badge.svg)

Example test automation project in **Python**: web UI tests with
**Playwright for Python** and REST API tests with **pytest** and **requests**,
running in **GitHub Actions**.

The tests run against public demo applications built for practising test automation:

| Area | Application | Tool |
|---|---|---|
| Web UI | [Swag Labs – saucedemo.com](https://www.saucedemo.com) | Playwright for Python (`pytest-playwright`) |
| REST API | [restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html) | `requests` |

## What it shows

- Page Object Model for UI tests (`pages/`)
- A small API client and a test data builder (`clients/`)
- pytest fixtures with session scope and teardown (`tests/conftest.py`, `tests/api/conftest.py`)
- Parametrised tests with readable ids
- Custom markers (`ui`, `api`) to run subsets of tests
- Screenshots and Playwright traces kept for failed tests
- CI pipeline in GitHub Actions with test results uploaded as an artifact

## Project structure

```
.github/workflows/tests.yml   CI pipeline
clients/                      API client and test data builder
pages/                        page objects
tests/
  conftest.py                 shared fixtures (base URLs)
  api/                        REST API tests
  ui/                         browser tests
pytest.ini                    pytest settings and markers
requirements.txt              dependencies
```

## Running the tests locally

Requirements: Python 3.11 or newer (CI uses 3.14) and Git.

Windows (PowerShell, Python install manager):

```powershell
py install 3.14
py -V:3.14 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
pytest
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
pytest
```

Useful options:

```bash
pytest -m api              # API tests only
pytest -m ui --headed      # UI tests with a visible browser
pytest -k login -v         # tests whose name contains "login", verbose
```

Screenshots and traces of failed UI tests are saved in `test-results/`.
Open a trace with `python -m playwright show-trace <path-to-trace.zip>`.

Base URLs can be changed with the environment variables `UI_BASE_URL` and `API_BASE_URL`.

## Roadmap

- [ ] UI: add a product to the cart and check the cart badge
- [ ] UI: end-to-end checkout flow
- [ ] UI: sort products by price and verify the order
- [ ] API: update a booking (PUT / PATCH) with a token
- [ ] API: negative tests (missing fields, wrong types, unknown id)
- [ ] API: validate the response schema
- [ ] Run tests in parallel with `pytest-xdist`
- [ ] HTML or Allure report published from CI
