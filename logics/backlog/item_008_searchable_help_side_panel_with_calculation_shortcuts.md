## item_008_searchable_help_side_panel_with_calculation_shortcuts - Searchable help side panel with calculation shortcuts
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 85%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 16:03:26
> Owner: Paul

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: searchable, help, side, panel, calculation, shortcuts
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- Users who do not know Python cannot guess how to write a power, a root or an arcsine.

# Scope
- In:
  - Data file of help entries (section, syntax, explanation, example), side panel opened by F1 and a header button, search box, grouped sections, click to insert the example, test that every example evaluates in the engine.
- Out:
  - Translations; the UI stays in English.

# Acceptance criteria
- All AC2 topics present; click inserts the example; the examples test passes.

# AC Traceability
- request-AC2 -> This backlog slice. Proof: All AC2 topics present; click inserts the example; the examples test passes.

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
- Searchable grouped right panel, F1/header toggle, click-to-replace editor, 39 independent examples covering AC2. Window returns to its original logical width, including Windows DPI scaling.
- Validation: Windows 56 tests passed; Linux 51 passed (Tk unavailable); Ruff and i18n passed.

# Tasks
- `task_002_deliver_pycalc_v1_1`

# Notes
- Task `task_002_deliver_pycalc_v1_1` was finished via `logics-manager flow finish task` on 2026-11-30.
