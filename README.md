# Python test automation portfolio

![tests](https://github.com/bornatow2020/python-test-automation-portfolio/actions/workflows/tests.yml/badge.svg)

Example test automation project in **Python**: web UI tests with
**Playwright for Python**, BDD scenarios with **pytest-bdd** and REST API tests
with **pytest** and **requests**, running in **GitHub Actions**.
New BDD tests are designed with an AI-assisted workflow in **Claude Code** and the
**Playwright MCP** server, with a human review at every step.

Sister projects with the same tests and the same workflow:
[csharp-test-automation-portfolio](https://github.com/bornatow2020/csharp-test-automation-portfolio)
(Playwright for .NET, Reqnroll, RestSharp, NUnit) and
[typescript-test-automation-portfolio](https://github.com/bornatow2020/typescript-test-automation-portfolio)
(Playwright Test, playwright-bdd, Playwright API testing).

The tests run against public demo applications built for practising test automation:

| Area | Application | Tool |
|---|---|---|
| Web UI | [Swag Labs – saucedemo.com](https://www.saucedemo.com) | Playwright for Python (`pytest-playwright`), `pytest-bdd` |
| REST API | [restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html) | `requests` |

## What it shows

- Page Object Model for UI tests (`pages/`), with role-based and `data-test` locators
- BDD: Gherkin feature files (`features/`) run with pytest-bdd, shared steps in
  `tests/bdd/conftest.py`, `Background` and `Scenario Outline`
- A small API client and a test data builder (`clients/`)
- pytest fixtures with session scope and teardown (`tests/conftest.py`, `tests/api/conftest.py`)
- Parametrised tests with readable ids
- Custom markers (`ui`, `api`, `bdd`) to run subsets of tests
- Screenshots and Playwright traces kept for failed tests
- CI pipeline in GitHub Actions with test results uploaded as an artifact
- AI-assisted test design: Claude Code subagents and the Playwright MCP server
  (see below)

## AI-assisted test design

New BDD features are created with the `/new-feature` command in
[Claude Code](https://code.claude.com). It runs three subagents defined in
`.claude/agents/` and stops for a human decision twice:

```mermaid
flowchart LR
    A["/new-feature shopping cart"] --> B["test-designer<br/>explores the app with the Playwright MCP<br/>and writes the .feature file"]
    B --> C{"Human review<br/>of the Gherkin"}
    C -- changes --> B
    C -- approved --> D["test-implementer<br/>page objects and step definitions,<br/>runs pytest until green"]
    D --> E["test-reviewer<br/>read-only review"]
    E --> F["Human review<br/>of the diff, commit"]
```

| Part | File | Role |
|---|---|---|
| Playwright MCP | `.mcp.json` | Gives Claude Code a real browser to explore the app under test |
| test-designer | `.claude/agents/test-designer.md` | Explores the feature and writes declarative Gherkin; writes no code |
| test-implementer | `.claude/agents/test-implementer.md` | Implements page objects and steps; may not change the approved feature file or weaken assertions |
| test-reviewer | `.claude/agents/test-reviewer.md` | Read-only review against a checklist (locators, waits, duplication, Gherkin style) |
| Workflow | `.claude/skills/new-feature/SKILL.md` | Runs the stages in order, with the approval gate before implementation |
| Conventions | `CLAUDE.md` | Project rules the agents follow |

The AI is used only while tests are written. The tests themselves are plain
pytest code: they run without AI and without the MCP server, locally and in CI.

The shopping cart feature (`features/shopping_cart.feature`) was built with this
workflow; the login scenarios were written without it.

## Project structure

```
.claude/agents/               Claude Code subagents (designer, implementer, reviewer)
.claude/skills/new-feature/   /new-feature workflow
.github/workflows/tests.yml   CI pipeline
clients/                      API client and test data builder
features/                     Gherkin feature files
pages/                        page objects
tests/
  conftest.py                 shared fixtures (base URLs)
  api/                        REST API tests
  bdd/                        pytest-bdd step definitions, shared steps in conftest.py
  ui/                         browser tests
.mcp.json                     Playwright MCP server for Claude Code
CLAUDE.md                     project conventions for Claude Code
pytest.ini                    pytest settings and markers
requirements.txt              dependencies
```

## Running the tests locally

Requirements: Python 3.11 or newer (CI uses 3.14) and Git.

Windows (Python install manager):

```powershell
py install 3.14
py -V:3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
.venv\Scripts\python -m pytest
```

To activate the virtual environment instead, use `.venv\Scripts\activate.bat`
in `cmd`; in PowerShell, `.venv\Scripts\Activate.ps1` works only if the
execution policy allows local scripts.

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
pytest
```

Useful options (with the virtual environment active):

```bash
pytest -m api              # API tests only
pytest -m bdd -v           # BDD scenarios only
pytest -m ui --headed      # UI tests with a visible browser
pytest -k login -v         # tests whose name contains "login", verbose
```

Screenshots and traces of failed UI tests are saved in `test-results/`.
Open a trace with `python -m playwright show-trace <path-to-trace.zip>`.

Base URLs can be changed with the environment variables `UI_BASE_URL` and `API_BASE_URL`.

## Roadmap

- [x] UI: BDD scenarios for login
- [x] UI: BDD scenarios for the shopping cart (agent workflow)
- [ ] UI: sort products by name and price and verify the order
- [ ] UI: end-to-end checkout flow
- [ ] API: update a booking (PUT / PATCH) with a token
- [ ] API: negative tests (missing fields, wrong types, unknown id)
- [ ] API: validate the response schema
- [ ] Run tests in parallel with `pytest-xdist`
- [ ] HTML or Allure report published from CI
- [x] Sister projects with the same tests and workflow in C#/.NET and TypeScript (links above)
- [ ] Sister project in Java (Playwright for Java, Cucumber, REST Assured)