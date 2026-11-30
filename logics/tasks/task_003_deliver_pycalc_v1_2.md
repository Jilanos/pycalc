## task_003_deliver_pycalc_v1_2 - Deliver PyCalc v1.2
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
> Indicators reviewed: 2026-11-30 17:21:01

# AI Context
- Summary: Deliver the four ordered UI polish and Windows packaging slices for v1.2.
- Keywords: deliver, pycalc
- Use when: implementing or validating the complete v1.2 delivery.
- Skip when: changing calculation features or planning another release.

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [x] 1. Theme slider.
- [x] 2. Usual commands panel.
- [x] 3. Buttons and bottom bar.
- [x] 4. Rebuild and docs.
- [x] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [x] Keep commit creation under operator control; do not force one commit per micro-step.
- [x] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_011_crisp_large_sun_and_moon_theme_slider`
- `item_012_fast_compact_usual_commands_panel_with_collapsible_sections`
- `item_013_modern_tonal_action_buttons_and_single_bottom_bar`
- `item_014_rebuild_exe_screenshots_and_docs_for_v1_2`

# Definition of Done (DoD)
- [x] Generated request, product, backlog, and task docs are present.
- [x] Context-pack handoff is available when requested.
- [x] Validation passes.
- [x] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> This task. Proof: UI commits a76cd20, 808d9a6 and f09f909; final cached canvas renderer and package validated by bash scripts/build-windows.sh (63 Windows tests, Ruff, frozen smoke without Python on PATH). All 39 examples evaluate; click, keyboard, persistence, contrast and layout tests pass. Reference 40 warm panel opens max 43.49ms, first 74.35ms (docs/panel-performance.json); alternate cadence outliers remain documented. Six visually inspected light/dark, narrow/wide and 100/150% screenshots: docs/pycalc-v1.2-*.png. Exe SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3 in docs/build-windows.json. README and French report section v1.2 updated. Source: `docs/build-windows.json`
- request-AC2 -> This task. Proof: UI commits a76cd20, 808d9a6 and f09f909; final cached canvas renderer and package validated by bash scripts/build-windows.sh (63 Windows tests, Ruff, frozen smoke without Python on PATH). All 39 examples evaluate; click, keyboard, persistence, contrast and layout tests pass. Reference 40 warm panel opens max 43.49ms, first 74.35ms (docs/panel-performance.json); alternate cadence outliers remain documented. Six visually inspected light/dark, narrow/wide and 100/150% screenshots: docs/pycalc-v1.2-*.png. Exe SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3 in docs/build-windows.json. README and French report section v1.2 updated. Source: `docs/build-windows.json`
- request-AC3 -> This task. Proof: UI commits a76cd20, 808d9a6 and f09f909; final cached canvas renderer and package validated by bash scripts/build-windows.sh (63 Windows tests, Ruff, frozen smoke without Python on PATH). All 39 examples evaluate; click, keyboard, persistence, contrast and layout tests pass. Reference 40 warm panel opens max 43.49ms, first 74.35ms (docs/panel-performance.json); alternate cadence outliers remain documented. Six visually inspected light/dark, narrow/wide and 100/150% screenshots: docs/pycalc-v1.2-*.png. Exe SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3 in docs/build-windows.json. README and French report section v1.2 updated. Source: `docs/build-windows.json`
- request-AC4 -> This task. Proof: UI commits a76cd20, 808d9a6 and f09f909; final cached canvas renderer and package validated by bash scripts/build-windows.sh (63 Windows tests, Ruff, frozen smoke without Python on PATH). All 39 examples evaluate; click, keyboard, persistence, contrast and layout tests pass. Reference 40 warm panel opens max 43.49ms, first 74.35ms (docs/panel-performance.json); alternate cadence outliers remain documented. Six visually inspected light/dark, narrow/wide and 100/150% screenshots: docs/pycalc-v1.2-*.png. Exe SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3 in docs/build-windows.json. README and French report section v1.2 updated. Source: `docs/build-windows.json`

# Validation
- (no validation recorded yet)
- uv run ruff check; uv run ruff format --check; uv run pytest -q; logics-manager i18n validate passed on 2026-11-30.
- command: `bash scripts/build-windows.sh` | result: passed | date: 2026-11-30 | note: Windows Python 3.14.7: 63 tests, Ruff check/format, PyInstaller and no-Python-PATH frozen smoke passed. Linux: 51 tests passed (Tk unavailable). Reference panel opens <=43.49ms; alternate cadence variability retained. Seven final screenshots inspected; exe copies match SHA256.
- Finish workflow executed on 2026-11-30.
- Linked backlog/request close verification passed.

# Report
- All four slices delivered in order under the owner override. Theme, cached commands, tonal actions and Windows v1.2 build are complete; evidence is in the slice deliveries and logics/report-v1.md. Three UI commits precede the final packaging/docs commit. Final AC2 validation simplified the card renderer to one cached drawing surface; this correction is included in the final delivery wave.
- Finished on 2026-11-30.
- Linked backlog item(s): `item_011_crisp_large_sun_and_moon_theme_slider`, `item_012_fast_compact_usual_commands_panel_with_collapsible_sections`, `item_013_modern_tonal_action_buttons_and_single_bottom_bar`, `item_014_rebuild_exe_screenshots_and_docs_for_v1_2`
- Related request(s): `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`

# Links
- Request: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
- Product brief(s): `prod_003_pycalc_product_brief`
- Architecture decision(s): (none yet)

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Wave 2
- Item 012 delivered. Warm panel opens: 40 samples, maximum 65.07ms including layout/paint. Both themes captured and inspected; 59 Windows tests pass.

# Wave 3
- Item 013 delivered and visually inspected in both themes, narrow/wide and running. 62 Windows tests pass, including contrast and bottom-bar fit.

# Wave 4
- Windows 1.2.0 rebuilt and frozen smoke passed; dist/PyCalc.exe is 20775481 bytes, SHA256 d9d90bdbe4650478a2aa9bf55eebdafffe917a986f061dfbef15cfa6d11470c3. GUI startup 0.944s. Both local and Windows copies match.
- 63 Windows tests, 51 Linux tests (Tk unavailable); Ruff and language contract pass. Reference panel measurement: 40 warm samples, max 43.49ms, first open 74.35ms. A separate cadence series has outliers up to 169.30ms and is retained as a limitation, alongside rejected diagnostics. No unverified native-transition tweak is shipped.
- Final screenshot set, README, benchmark reproduction and French v1.2 report cover the completed UI and remaining physical checks for Paul.
