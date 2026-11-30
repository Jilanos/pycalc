## item_001_repository_skeleton_with_uv_ruff_and_pytest - Repository skeleton with uv, ruff and pytest
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 100%
> Progress: 100%
> Complexity: Low
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:41:56
> Owner: Paul

# AI Context
- Summary: Establish an installable src-layout package and reproducible cross-platform checks.
- Keywords: repository, skeleton, ruff, pytest
- Use when: Installing tooling or validating the initial package on Linux and Windows.
- Skip when: Implementing interpreter or GUI behaviour.

# Problem
- The repo only holds Logics; there is no Python project to build on.

# Scope
- In:
  - pyproject with uv, src/pycalc package, customtkinter dependency, ruff config, pytest with a first test, .gitignore, commit-msg convention noted in AGENTS.md.
- Out:
  - Any application code beyond a placeholder entry point.

# Acceptance criteria
- `uv run pytest` and `uv run ruff check` pass on Linux and through `cmd.exe /c` on Windows Python 3.14.

# AC Traceability
- request-AC1 -> This backlog slice. Proof: `uv run pytest` and `uv run ruff check` pass on Linux and through `cmd.exe /c` on Windows Python 3.14.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_001_pycalc_product_brief`
- Architecture decision(s): (none yet)
- Request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
- Primary task(s): `task_001_deliver_pycalc_v1`

# Priority
- Priority: Medium
- Rationale: Required foundation for every subsequent delivery slice.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Validation
- 2026-11-30: Linux Python 3.14.4 and Windows Python 3.14.7: `uv sync --locked --all-groups`, `uv run pytest` (1 passed), `uv run ruff check`, `uv run ruff format --check` passed.
- Windows commands executed through `cmd.exe /c` after copying pyproject, lockfile, source and tests to the Windows build folder.
- The subprocess test imports the installed package outside the checkout and verifies headless module startup.
- `customtkinter` is locked as a runtime dependency; application entry point remains a placeholder within this slice scope.

# Tasks
- `task_001_deliver_pycalc_v1`

# Notes
- Task `task_001_deliver_pycalc_v1` was finished via `logics-manager flow finish task` on 2026-11-30.
