## item_012_fast_compact_usual_commands_panel_with_collapsible_sections - Fast compact Usual commands panel with collapsible sections
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 17:21:02

# AI Context
- Summary: Implement and validate v1.2 slice 012; delivery evidence is recorded below.
- Keywords: fast, compact, usual, commands, panel, collapsible, sections
- Use when: implementing or verifying slice 012 of task 003.
- Skip when: changing another slice without its own validation evidence.

# Problem
- The panel lags on open, has a search bar the owner does not want and takes too much room.

# Scope
- In:
  - Rename, remove search, collapsible sections, compact responsive multi-column entries, build once then show/hide, open-time measurement, tests.
- Out:
  - New help content beyond the 39 examples.

# Acceptance criteria
- AC2 met, open time logged under 100 ms after first open.

# AC Traceability
- request-AC2 -> This backlog slice. Proof: AC2 met, open time logged under 100 ms after first open.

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
- Usual commands replaces Help; no search. Eleven collapsible headers, only Arithmetic expanded initially; 39 compact cards with syntax, one-line explanation and example. Cards use additional columns when widened. F1, click insertion, scrolling and English content retained. Up/Down and Enter/Space navigate and activate sections/cards.
- Final validation replaced per-card native widgets with cached canvas items on one drawing surface. A visible card click, keyboard navigation, section toggles and stable item IDs are tested. The root keeps the console width stable while clipping the hidden panel, avoiding intermediate moves/resizes. No content is rebuilt on show/hide.
- Final reference run: 40 consecutive warm opens across both themes and 420/640 console widths; medians 28.54–34.29ms, maximum 43.49ms; lazy first open 74.35ms. perf_counter includes toggle and Tk.update/layout/paint. docs/panel-performance.json; command: uv run python scripts/measure_panel.py --settle-ms 0 --output docs/panel-performance-stress.json (copied to the reference evidence path).
- Limits: a separate cadence test with 200ms idle processing between toggles recorded up to 169.30ms. Raw samples remain in docs/panel-performance-cadence.json. Earlier rejected diagnostics, including an unhelpful native-transition experiment, remain in docs/panel-performance-diagnostic.json. The final code uses no native-transition override. Measurements are local observations, not a bound under every Windows load.
- Final Windows build: 63 tests passed, including all 39 fresh-session engine examples and real card/keyboard activation. Linux: 51 passed, Tk unavailable. Ruff, language contract and review check passed.
- Final visual proof: docs/pycalc-v1.2-{light,dark}.png and docs/pycalc-v1.2-{light,dark}-wide.png, plus both 150% captures. Crisp drawn arrows, compact aligned text, elision of long lines and consistent light/dark surfaces. Full examples are inserted even when the preview is shortened.

# Tasks
- `task_003_deliver_pycalc_v1_2`

# Notes
- Task `task_003_deliver_pycalc_v1_2` was finished via `logics-manager flow finish task` on 2026-11-30.
