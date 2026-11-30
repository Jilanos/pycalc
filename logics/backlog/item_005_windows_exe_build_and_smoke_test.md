## item_005_windows_exe_build_and_smoke_test - Windows exe build and smoke test
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 90%
> Confidence: 85%
> Progress: 33%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:26:45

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
