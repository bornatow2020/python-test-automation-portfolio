# Python test automation portfolio

Personal learning and portfolio project: UI tests with Playwright for Python and
REST API tests with pytest + requests, run in GitHub Actions.

It is not related to any employer or client. Never add code, names, URLs or data
from work projects; use only the public demo apps listed in README.md.

## How I want to work with Claude

- I am an experienced test automation engineer in C# (Playwright for .NET,
  SpecFlow, RestSharp, Selenium) and Java (JUnit, REST Assured, Selenium).
  I am learning Python and pytest. When a Python or pytest idiom is new, explain
  it briefly and compare it with the C# or Java equivalent.
- Learning mode: when I ask for a new test or feature, first outline the approach
  and let me write the code, then review what I wrote. Write the full code only
  when I explicitly ask for it.
- Keep changes small and explain each one. Do not rewrite files I did not ask
  you to change.
- Answer in English unless I write in another language.

## Project layout and conventions

- `pages/` page objects, `clients/` API clients and test data builders,
  `tests/ui/` and `tests/api/` tests, shared fixtures in `tests/conftest.py`.
- Mark every test module with `pytestmark = pytest.mark.ui` or `pytest.mark.api`.
- UI assertions use Playwright's `expect()`; API assertions use plain `assert`.
- Tests that create data register it in a fixture that cleans up in teardown.
- Use type hints; keep test names descriptive (`test_<behaviour>`).

## Commands (Windows PowerShell, virtual environment active)

- Install: `pip install -r requirements.txt` then `python -m playwright install chromium`
- All tests: `pytest`
- API only: `pytest -m api`
- UI only, with a visible browser: `pytest -m ui --headed`
- One test: `pytest tests/ui/test_login.py::test_standard_user_can_log_in`

All code, comments, Gherkin scenarios, test names and commit messages must be in English.
