## item_007_light_dark_theme_slider_with_sun_and_moon - Light/dark theme slider with sun and moon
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
- Keywords: light, dark, theme, slider, sun, moon
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- Dark only; the owner wants a light option behind a clickable sun/moon slider.

# Scope
- In:
  - Header switch drawn as a slider with sun and moon icons, click and keyboard toggle, light palette for all widgets and colour roles, persisted setting, tests.
- Out:
  - Following the Windows system theme automatically (optional default only).

# Acceptance criteria
- Toggle switches instantly, survives restart, both palettes readable; tests for persistence.

# AC Traceability
- request-AC1 -> This backlog slice. Proof: Toggle switches instantly, survives restart, both palettes readable; tests for persistence.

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
- Sun/moon switch supports click and Space. Theme and console colour roles update immediately; validated settings persist light/dark.
- Validation: Windows Python 3.14, 16 tests passed; Linux 12 passed (Tk unavailable); Ruff check/format passed.

# Tasks
- `task_002_deliver_pycalc_v1_1`

# Notes
- Task `task_002_deliver_pycalc_v1_1` was finished via `logics-manager flow finish task` on 2026-11-30.
