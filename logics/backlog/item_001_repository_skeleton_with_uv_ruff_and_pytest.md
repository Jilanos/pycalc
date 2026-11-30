## item_001_repository_skeleton_with_uv_ruff_and_pytest - Repository skeleton with uv, ruff and pytest
> From version: 1.0.0
> Schema version: 1.0
> Status: Ready
> Understanding: 90%
> Confidence: 85%
> Progress: 0%
> Complexity: Low
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: repository, skeleton, ruff, pytest
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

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
- Rationale: Set by scaffold input or defaulted for grooming.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

