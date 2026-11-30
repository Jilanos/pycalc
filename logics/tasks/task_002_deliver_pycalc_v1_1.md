## task_002_deliver_pycalc_v1_1 - Deliver PyCalc v1.1
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 90%
> Confidence: 85%
> Progress: 75%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 15:56:29

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: deliver, pycalc
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [x] 1. Theme slider.
- [x] 2. Help side panel.
- [x] 3. Pill buttons.
- [ ] 4. Rebuild, screenshots and docs.
- [ ] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [ ] Keep commit creation under operator control; do not force one commit per micro-step.
- [ ] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_007_light_dark_theme_slider_with_sun_and_moon`
- `item_008_searchable_help_side_panel_with_calculation_shortcuts`
- `item_009_ghost_pill_action_buttons`
- `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`

# Definition of Done (DoD)
- [ ] Generated request, product, backlog, and task docs are present.
- [ ] Context-pack handoff is available when requested.
- [ ] Validation passes.
- [ ] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> `item_007_light_dark_theme_slider_with_sun_and_moon`. Proof deferred to slice closeout.
- request-AC2 -> `item_008_searchable_help_side_panel_with_calculation_shortcuts`. Proof deferred to slice closeout.
- request-AC3 -> `item_009_ghost_pill_action_buttons`. Proof deferred to slice closeout.
- request-AC4 -> `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`. Proof deferred to slice closeout.

# Validation
- (no validation recorded yet)

# Report
- Item 007 delivered: Windows 16 tests passed, Linux 12 passed, Ruff passed.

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
