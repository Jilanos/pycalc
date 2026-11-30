## task_001_deliver_pycalc_v1 - Deliver PyCalc v1
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 15:41:55

# AI Context
- Summary: Delivered all six slices with Windows executable evidence and explicit remaining visual checks.
- Keywords: deliver, pycalc
- Use when: Checking v1 delivery proof or running the remaining manual checks.
- Skip when: Working on unrelated features.

# Context
- Delivered the scaffolded request chain in order with one local commit per item.

# Plan
- [x] 1. Item 1: skeleton and tooling.
- [x] 2. Item 2: interpreter core with tests (depends on 1).
- [x] 3. Item 3: CustomTkinter window (depends on 2).
- [x] 4. Item 4: history and persistence (depends on 3).
- [x] 5. Item 5: Windows exe build and smoke test (depends on 3, best after 4).
- [x] 6. Item 6: README (last).
- [x] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [x] Keep commit creation under operator control; do not force one commit per micro-step.
- [x] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_001_repository_skeleton_with_uv_ruff_and_pytest`
- `item_002_interpreter_core_with_python_console_semantics`
- `item_003_customtkinter_calculator_window`
- `item_004_input_history_and_settings_persistence`
- `item_005_windows_exe_build_and_smoke_test`
- `item_006_readme_and_usage_guide`

# Definition of Done (DoD)
- [x] Generated request, product, backlog, and task docs are present.
- [x] Context-pack handoff is available when requested.
- [x] Validation passes.
- [x] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`
- request-AC2 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`
- request-AC3 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`
- request-AC4 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`
- request-AC5 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`
- request-AC6 -> This task. Proof: AC1-AC2: source tests and Ruff passed on Linux and Windows; AC3-AC4: Windows widget, responsiveness and persistence tests passed with screenshot, remaining visual checks explicitly deferred by owner; AC5: Windows exe and isolated-PATH smoke passed; AC6: README checked against shipped code and build scripts. Linux 11 passed, Windows 14 passed. Code commits ca45dac, e5c6d06, fd96f42, 4b59bdc, db24f92; detailed results in task Validation and docs/build-windows.json. Source: `docs/build-windows.json`

# Validation
- Item 006: README verified against code and evidence; French report updated in place.
- Item 005: Windows onefile build and isolated-PATH smoke passed; 13,177,193 bytes, GUI 0.797 s, headless 1.288 s, expected result 4.442882938158366. Evidence in `docs/build-windows.json` and `.log`. Final source suite: Windows 14 passed, Linux 11 passed (Tk skipped).
- Item 004: persistence and recall delivered; Linux 10 passed, Windows 13 passed; Ruff passed.
- Item 003: real Windows widgets passed (8 tests total); `docs/pycalc-windows.png` captured. Linux core passed (6); Linux Tk absent.
- Item 002: interpreter delivered; 6 tests passed on Linux and Windows, including timeout and interruption recovery.
- Item 001, 2026-11-30: `uv sync --locked --all-groups`, `uv run pytest` (1 passed), `uv run ruff check` and `uv run ruff format --check` passed on Linux Python 3.14.4.
- Same checks passed through `cmd.exe /c` in the Windows build folder with Windows Python 3.14.7 (1 test passed).
- The package test starts `python -m pycalc` outside the repository without a display.
- command: `uv run pytest -q; uv run ruff check; uv run ruff format --check; bash scripts/build-windows.sh; Windows uv run pytest -q` | result: passed | date: 2026-11-30 | note: Linux: 11 passed, Tk skipped; Windows: 14 passed. Frozen smoke result 4.442882938158366, no Python on PATH, GUI start/close passed. docs/build-windows.json records size/hash/timings. Visual checks remain per owner authorization.
- Finish workflow executed on 2026-11-30.
- Linked backlog/request close verification passed.

# Report
- All items delivered: ca45dac (001), e5c6d06 (002), fd96f42 (003), 4b59bdc (004), db24f92 (005), 7eaa71a (006).
- French delivery report: `logics/report-v1.md`; usage: `README.md`.
- Item 001 delivered: src-layout package, placeholder module/console entry point, locked CustomTkinter dependency, pytest and Ruff tooling.
- Owner override 2026-11-30: deliver remaining slices consecutively, committing each.
- Windows build copy: `C:\Users\Paul\dev\pycalc-build`; final binary also at `dist/PyCalc.exe`.
- Finished on 2026-11-30.
- Linked backlog item(s): `item_001_repository_skeleton_with_uv_ruff_and_pytest`, `item_002_interpreter_core_with_python_console_semantics`, `item_003_customtkinter_calculator_window`, `item_004_input_history_and_settings_persistence`, `item_005_windows_exe_build_and_smoke_test`, `item_006_readme_and_usage_guide`
- Related request(s): `req_000_pycalc_python_console_calculator_as_a_windows_exe`

# Manual checks for Paul
Owner-authorized automation substitutes for visual checks during delivery. The following remain manual:
- [ ] Readability, colours and layout at 420x560 and after resizing.
- [ ] Physical Enter, Shift+Enter, Up/Down and Ctrl+C shortcuts.
- [ ] Copy/paste a result into another application.
- [ ] Always-on-top behavior over another application.
- [ ] Actual window placement and history after a normal restart.
- [ ] Explorer double-click and unsigned-exe prompt on Windows; a machine with no Python installed if available.

Widget callbacks, clipboard contents, topmost flag, history/settings reload and real GUI startup were automated successfully. The smoke removes Python from PATH; a separate clean Windows installation was not available.


# Links
- Request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
- Product brief(s): `prod_001_pycalc_product_brief`
- Architecture decision(s): (none yet)

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
