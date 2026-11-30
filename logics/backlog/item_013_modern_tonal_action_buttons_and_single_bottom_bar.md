## item_013_modern_tonal_action_buttons_and_single_bottom_bar - Modern tonal action buttons and single bottom bar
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
- Summary: Implement and validate v1.2 slice 013; delivery evidence is recorded below.
- Keywords: modern, tonal, action, buttons, single, bottom, bar
- Use when: implementing or verifying slice 013 of task 003.
- Skip when: changing another slice without its own validation evidence.

# Problem
- Ghost pills look dated; light theme contrast is weak; status line uses its own row.

# Scope
- In:
  - Tonal buttons with vector icons, Copy accented, Stop red when running, responsive rows, light theme contrast fixes for buttons and input lines, status text beside Always on top.
- Out:
  - Other layout changes.

# Acceptance criteria
- AC3 met in both themes at 420x560 and wide.

# AC Traceability
- request-AC3 -> This backlog slice. Proof: AC3 met in both themes at 420x560 and wide.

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
- Tonal filled 36px action buttons, 8px radius, no resting outline. Geometric 6x vector-derived icons with DPI scaling; equal column widths, two rows at 420px and one at wide sizes. Copy uses the accent palette. Stop has a neutral disabled palette and red fill only while running; disabled Reset also dims its icon. Focus ring, Space/Enter activation and tooltips retained.
- Status and Always on top share one bottom frame. Ready instructions fit at 420px, verified using actual rendered font metrics. Light/dark console surfaces, input border and command-panel surfaces now form one consistent palette.
- Windows: 62 tests passed, including controls, real interruption, responsive widths, bottom-bar geometry, closed-panel settings and WCAG AA contrast >=4.5:1 for enabled action text (normal/hover), editor text, all console tags and status in both themes. Linux: 51 passed, Tk unavailable. Ruff check/format, language and review gates pass.
- Critical visual review in both themes and at narrow/wide sizes: docs/v1.2-actions-{light,dark}.png and docs/v1.2-actions-{light,dark}-wide.png. Inspected crisp icon strokes, equal widths, aligned gaps, clear Copy emphasis and readable status. docs/v1.2-actions-running.png confirms active red Stop and dimmed Reset. No remaining visual defect found in this slice.

# Tasks
- `task_003_deliver_pycalc_v1_2`

# Notes
- Task `task_003_deliver_pycalc_v1_2` was finished via `logics-manager flow finish task` on 2026-11-30.
