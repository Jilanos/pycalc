## task_001_deliver_pycalc_v1 - Deliver PyCalc v1
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 100%
> Confidence: 95%
> Progress: 83%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 15:39:57

# AI Context
- Summary: Deliver six ordered slices, committing each validated item.
- Keywords: deliver, pycalc
- Use when: Continuing PyCalc v1 delivery from the next Ready backlog item.
- Skip when: Working on unrelated features.

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [x] 1. Item 1: skeleton and tooling.
- [x] 2. Item 2: interpreter core with tests (depends on 1).
- [x] 3. Item 3: CustomTkinter window (depends on 2).
- [x] 4. Item 4: history and persistence (depends on 3).
- [x] 5. Item 5: Windows exe build and smoke test (depends on 3, best after 4).
- [ ] 6. Item 6: README (last).
- [ ] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [ ] Keep commit creation under operator control; do not force one commit per micro-step.
- [ ] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_001_repository_skeleton_with_uv_ruff_and_pytest`
- `item_002_interpreter_core_with_python_console_semantics`
- `item_003_customtkinter_calculator_window`
- `item_004_input_history_and_settings_persistence`
- `item_005_windows_exe_build_and_smoke_test`
- `item_006_readme_and_usage_guide`

# Definition of Done (DoD)
- [ ] Generated request, product, backlog, and task docs are present.
- [ ] Context-pack handoff is available when requested.
- [ ] Validation passes.
- [ ] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> `item_001_repository_skeleton_with_uv_ruff_and_pytest`. Proof deferred to slice closeout.
- request-AC2 -> `item_002_interpreter_core_with_python_console_semantics`. Proof deferred to slice closeout.
- request-AC3 -> `item_003_customtkinter_calculator_window`. Proof deferred to slice closeout.
- request-AC4 -> `item_004_input_history_and_settings_persistence`. Proof deferred to slice closeout.
- request-AC5 -> `item_005_windows_exe_build_and_smoke_test`. Proof deferred to slice closeout.
- request-AC6 -> `item_006_readme_and_usage_guide`. Proof deferred to slice closeout.

# Validation
- Item 005: Windows onefile build and isolated-PATH smoke passed; 13,177,193 bytes, GUI 0.797 s, headless 1.288 s, expected result 4.442882938158366. Evidence in `docs/build-windows.json` and `.log`. Final source suite: Windows 14 passed, Linux 11 passed (Tk skipped).
- Item 004: persistence and recall delivered; Linux 10 passed, Windows 13 passed; Ruff passed.
- Item 003: real Windows widgets passed (8 tests total); `docs/pycalc-windows.png` captured. Linux core passed (6); Linux Tk absent.
- Item 002: interpreter delivered; 6 tests passed on Linux and Windows, including timeout and interruption recovery.
- Item 001, 2026-11-30: `uv sync --locked --all-groups`, `uv run pytest` (1 passed), `uv run ruff check` and `uv run ruff format --check` passed on Linux Python 3.14.4.
- Same checks passed through `cmd.exe /c` in the Windows build folder with Windows Python 3.14.7 (1 test passed).
- The package test starts `python -m pycalc` outside the repository without a display.

# Report
- Item 001 delivered: src-layout package, placeholder module/console entry point, locked CustomTkinter dependency, pytest and Ruff tooling.
- Owner override 2026-11-30: deliver remaining slices consecutively, committing each.
- Windows build copy: `C:\Users\Paul\dev\pycalc-build`; final binary also at `dist/PyCalc.exe`.
- Manual checks for Paul after items 003–005: window layout at 420x560, colours and readability, keyboard shortcuts, clipboard, always-on-top, history/settings across restarts, and double-click launch on Windows without Python.

# Links
- Request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
- Product brief(s): `prod_001_pycalc_product_brief`
- Architecture decision(s): (none yet)

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
