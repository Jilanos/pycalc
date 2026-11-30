## item_004_input_history_and_settings_persistence - Input history and settings persistence
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 90%
> Confidence: 85%
> Progress: 33%
> Complexity: Low
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:26:45

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: input, history, settings, persistence
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- Recalling and keeping previous calculations is the main gain over a hand calculator.

# Scope
- In:
  - Up/Down history navigation, history file and settings (size, position, always-on-top) in %APPDATA%/PyCalc with a fallback for Linux tests, history size cap, corrupt-file tolerance.
- Out:
  - Saving variable values between launches.

# Acceptance criteria
- Tests cover save, reload, cap and a corrupt file; manual check: history and window position survive a restart.

# AC Traceability
- request-AC4 -> This backlog slice. Proof: Tests cover save, reload, cap and a corrupt file; manual check: history and window position survive a restart.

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
