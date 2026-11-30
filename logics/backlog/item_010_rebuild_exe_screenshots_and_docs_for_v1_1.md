## item_010_rebuild_exe_screenshots_and_docs_for_v1_1 - Rebuild exe, screenshots and docs for v1.1
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 85%
> Progress: 100%
> Complexity: Low
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 16:03:26
> Owner: Paul

# AI Context
- Summary: Rebuild and smoke the Windows onefile executable, then capture both themes and document measurements.
- Keywords: rebuild, exe, screenshots, docs
- Use when: implementing or verifying the v1.1 delivery.
- Skip when: investigating unrelated engine or packaging changes.

# Problem
- The shipped exe and docs must reflect v1.1.

# Scope
- In:
  - Windows rebuild with the existing script, smoke test, screenshots light and dark with the panel open, README and logics/report-v1.md update.
- Out:
  - Installer or signing.

# Acceptance criteria
- New dist/PyCalc.exe passes the smoke test; screenshots and docs updated.

# AC Traceability
- request-AC4 -> This backlog slice. Proof: New dist/PyCalc.exe passes the smoke test; screenshots and docs updated.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_002_pycalc_product_brief`
- Architecture decision(s): (none yet)
- Request: `req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons`
- Primary task(s): `task_002_deliver_pycalc_v1_1`

# Priority
- Priority: Medium
- Rationale: Set by scaffold input or defaulted for grooming.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Delivery
- Version 1.1.0 locked and built using bash scripts/build-windows.sh and Windows Python 3.14.7. Windows 57 tests passed, Ruff check/format passed. Linux 51 passed (Tk absent).
- dist/PyCalc.exe: 13186904 bytes; GUI visible 1.035s; headless start-to-exit 1.176s. Single local measurements include extraction. SHA256 and smoke proof: docs/build-windows.json, full build log: docs/build-windows.log.
- Smoke without Python on PATH passed expression, UTF-8 file, error exit and real GUI start/close with settings saved.
- Captures inspected: docs/pycalc-v1.1-light.png and docs/pycalc-v1.1-dark.png; both show help open at a 420px logical console width. README and French report updated.

# Tasks
- `task_002_deliver_pycalc_v1_1`

# Notes
- Task `task_002_deliver_pycalc_v1_1` was finished via `logics-manager flow finish task` on 2026-11-30.
