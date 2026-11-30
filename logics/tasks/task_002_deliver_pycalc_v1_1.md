## task_002_deliver_pycalc_v1_1 - Deliver PyCalc v1.1
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 85%
> Progress: 100%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 16:03:26

# AI Context
- Summary: Deliver the four v1.1 slices in dependency order and validate the Windows artifact.
- Keywords: deliver, pycalc
- Use when: implementing or verifying the v1.1 delivery.
- Skip when: investigating unrelated engine or packaging changes.

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [x] 1. Theme slider.
- [x] 2. Help side panel.
- [x] 3. Pill buttons.
- [x] 4. Rebuild, screenshots and docs.
- [x] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [x] Keep commit creation under operator control; do not force one commit per micro-step.
- [x] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_007_light_dark_theme_slider_with_sun_and_moon`
- `item_008_searchable_help_side_panel_with_calculation_shortcuts`
- `item_009_ghost_pill_action_buttons`
- `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`

# Definition of Done (DoD)
- [x] Generated request, product, backlog, and task docs are present.
- [x] Context-pack handoff is available when requested.
- [x] Validation passes.
- [x] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> This task. Proof: UI implemented in 7ec93f3, ed3794a and 9d485bf; Windows 57 tests passed, Linux 51 passed; bash scripts/build-windows.sh passed, smoke evidence in docs/build-windows.json and both inspected v1.1 screenshots in docs/. Source: `docs/build-windows.json`
- request-AC2 -> This task. Proof: UI implemented in 7ec93f3, ed3794a and 9d485bf; Windows 57 tests passed, Linux 51 passed; bash scripts/build-windows.sh passed, smoke evidence in docs/build-windows.json and both inspected v1.1 screenshots in docs/. Source: `docs/build-windows.json`
- request-AC3 -> This task. Proof: UI implemented in 7ec93f3, ed3794a and 9d485bf; Windows 57 tests passed, Linux 51 passed; bash scripts/build-windows.sh passed, smoke evidence in docs/build-windows.json and both inspected v1.1 screenshots in docs/. Source: `docs/build-windows.json`
- request-AC4 -> This task. Proof: UI implemented in 7ec93f3, ed3794a and 9d485bf; Windows 57 tests passed, Linux 51 passed; bash scripts/build-windows.sh passed, smoke evidence in docs/build-windows.json and both inspected v1.1 screenshots in docs/. Source: `docs/build-windows.json`

# Validation
- (no validation recorded yet)
- command: `bash scripts/build-windows.sh` | result: passed | date: 2026-11-30 | note: Windows Python 3.14.7: 57 tests and Ruff passed; frozen executable expression/error/GUI smoke passed without Python on PATH. Linux uv run pytest -q: 51 passed, Tk unavailable. Both screenshots inspected; docs/build-windows.json records measurements and SHA256.
- Finish workflow executed on 2026-11-30.
- Linked backlog/request close verification passed.

# Report
- Item 007 delivered: Windows 16 tests passed, Linux 12 passed, Ruff passed.
- Finished on 2026-11-30.
- Linked backlog item(s): `item_007_light_dark_theme_slider_with_sun_and_moon`, `item_008_searchable_help_side_panel_with_calculation_shortcuts`, `item_009_ghost_pill_action_buttons`, `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`
- Related request(s): `req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons`

# Links
- Request: `req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons`
- Product brief(s): `prod_002_pycalc_product_brief`
- Architecture decision(s): (none yet)

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Wave 2
- Item 008: 39 examples tested in fresh engine sessions; insertion, search, F1 and width restoration passed on Windows (56 tests).

# Wave 3
- Item 009: pills, keyboard, tooltips and Stop validated, Windows 57 tests passed.

# Wave 4
- Version 1.1.0 rebuilt and smoke-tested without Python on PATH. Windows 57 tests, Linux 51 tests; Ruff and i18n passed.
- Both Windows captures inspected with help open. Executable copied to dist/PyCalc.exe; measurements and hash in docs/build-windows.json.
- README and logics/report-v1.md document usage, results and remaining owner checks.
