## item_014_rebuild_exe_screenshots_and_docs_for_v1_2 - Rebuild exe, screenshots and docs for v1.2
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Low
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 17:21:02

# AI Context
- Summary: Implement and validate v1.2 slice 014; delivery evidence is recorded below.
- Keywords: rebuild, exe, screenshots, docs
- Use when: implementing or verifying slice 014 of task 003.
- Skip when: changing another slice without its own validation evidence.

# Problem
- Shipped exe and docs must match v1.2.

# Scope
- In:
  - Windows rebuild, smoke test, screenshots, README, report.
- Out:
  - Installer.

# Acceptance criteria
- AC4 met.

# AC Traceability
- request-AC4 -> This backlog slice. Proof: AC4 met.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_003_pycalc_product_brief`
- Architecture decision(s): (none yet)
- Request: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
- Primary task(s): `task_003_deliver_pycalc_v1_2`

# Priority
- Priority: Medium
- Rationale: Set by scaffold input or defaulted for grooming.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Delivery
- Version 1.2.0 locked, rebuilt with bash scripts/build-windows.sh using Windows Python 3.14.7. Windows: 63 tests, Ruff check and format passed. Linux: 51 tests passed; GUI modules skipped because Tk is absent.
- dist/PyCalc.exe copied from the Windows build folder: 20775481 bytes (19.81 MiB), SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3. GUI visible 0.944s, headless start-to-exit 1.503s. Single local measurements include onefile extraction. Build/smoke evidence in docs/build-windows.json and docs/build-windows.log.
- Frozen smoke without Python on PATH passed stdout/file calculation, error exit and real GUI startup/shutdown with persisted settings. Both exe copies have matching hashes.
- Final validation tightened AC2: one cached command drawing surface replaced native per-card windows; console/panel geometry avoids intermediate moves. Reference warm opens max 43.49ms, first open 74.35ms. Alternate cadence/load observations remain explicitly documented. No native DWM workaround remains.
- Six final panel-open screenshots cover both themes, narrow/wide and 100%/150%; docs/pycalc-v1.2-running.png covers the active Stop state. README documents the controls, keyboard navigation, capture commands and benchmark protocol. French delivery and remaining physical checks are in logics/report-v1.md, section v1.2.
- Screenshot tooling now restores iconic windows, checks captured dimensions, bounds its subprocess and propagates callback failures to the process exit code; invalid/minimized captures were retaken and every final image was inspected.

# Tasks
- `task_003_deliver_pycalc_v1_2`

# Notes
- Task `task_003_deliver_pycalc_v1_2` was finished via `logics-manager flow finish task` on 2026-11-30.
