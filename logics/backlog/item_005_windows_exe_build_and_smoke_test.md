## item_005_windows_exe_build_and_smoke_test - Windows exe build and smoke test
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 100%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:41:56
> Owner: Paul

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: windows, exe, build, smoke, test
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- The app must start with a double click on a machine without Python.

# Scope
- In:
  - Build script callable from WSL (`cmd.exe /c`) that syncs the project to a Windows folder, runs PyInstaller onefile windowed with an .ico and customtkinter assets, outputs dist/PyCalc.exe; headless smoke mode (`PyCalc.exe --eval "sqrt(2)*pi"`) used by the smoke test; size and start time recorded in the build log.
- Out:
  - Code signing, installer, auto-update.

# Acceptance criteria
- The script produces PyCalc.exe from a clean checkout; the smoke test returns 4.442882938158366; the exe starts on Windows without Python on PATH.

# AC Traceability
- request-AC5 -> This backlog slice. Proof: The script produces PyCalc.exe from a clean checkout; the smoke test returns 4.442882938158366; the exe starts on Windows without Python on PATH.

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

# Validation
- 2026-11-30: `bash scripts/build-windows.sh` passed on Windows Python 3.14.7, using locked PyInstaller 6.22.3, onefile/windowed, project icon, CustomTkinter assets and source-locale catalog.
- Final exe: `dist/PyCalc.exe`, 13,177,193 bytes (12.57 MiB). GUI visible in 0.797 s; headless start-to-exit 1.288 s. Single local measurements include onefile extraction.
- Smoke passed with Python removed from PATH: `--eval "sqrt(2)*pi"` returned `4.442882938158366` through inherited stdout and UTF-8 result file; divide-by-zero returned exit 1; real GUI launched, closed cleanly and saved settings.
- Evidence: `docs/build-windows.json`, `docs/build-windows.log`. Final Windows source suite: 14 passed; Linux: 11 passed (Tk skipped). Ruff and shell syntax passed.
- Fresh checkout build provisions Windows uv if missing, syncs all locked groups, tests and builds on the Windows filesystem, then copies the binary back to this checkout. No remote or publication is configured.

# Tasks
- `task_001_deliver_pycalc_v1`

# Notes
- Task `task_001_deliver_pycalc_v1` was finished via `logics-manager flow finish task` on 2026-11-30.
