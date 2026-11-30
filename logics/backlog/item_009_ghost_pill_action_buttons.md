## item_009_ghost_pill_action_buttons - Ghost pill action buttons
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
- Summary: (unfilled: replace before this doc is used)
- Keywords: ghost, pill, action, buttons
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- The four action buttons look plain and heavy.

# Scope
- In:
  - Rounded outline buttons with icon and word, hover fill, focus ring, tooltips, Stop red and only enabled while running, responsive two-per-row layout.
- Out:
  - Other window chrome changes.

# Acceptance criteria
- Matches the chosen style in both themes at 420x560 px.

# AC Traceability
- request-AC3 -> This backlog slice. Proof: Matches the chosen style in both themes at 420x560 px.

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
- Ghost pills include icons, hover fill, focus outlines, Space/Enter activation and delayed tooltips. Two columns at 420px, four at wider console widths; Stop uses red and follows computation state.
- Validation: Windows 57 tests passed, including responsive layout, focus/tooltip lifecycle and interruption; Linux 51 passed; Ruff/i18n passed.

# Tasks
- `task_002_deliver_pycalc_v1_1`

# Notes
- Task `task_002_deliver_pycalc_v1_1` was finished via `logics-manager flow finish task` on 2026-11-30.
