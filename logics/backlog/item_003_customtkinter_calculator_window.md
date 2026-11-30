## item_003_customtkinter_calculator_window - CustomTkinter calculator window
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:41:56
> Owner: Paul

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: customtkinter, calculator, window
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- The engine needs a small, good-looking window to replace a terminal.

# Scope
- In:
  - Dark theme, monospace font, output pane with distinct colours for input, result and error, multi-line input with Enter / Shift+Enter, continuation prompt for blocks, buttons for clear, copy last result, reset, always-on-top toggle, evaluation off the UI thread with a busy indicator.
- Out:
  - Syntax highlighting while typing and autocompletion (later items if wanted).

# Acceptance criteria
- Manual check list run on Windows: each control works, the window stays responsive during a 3 s computation, layout holds at 420x560 px and when resized; screenshot stored in docs/.

# AC Traceability
- request-AC3 -> This backlog slice. Proof: Manual check list run on Windows: each control works, the window stays responsive during a 3 s computation, layout holds at 420x560 px and when resized; screenshot stored in docs/.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_001_pycalc_product_brief`
- Architecture decision(s): (none yet)
- Request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
- Primary task(s): `task_001_deliver_pycalc_v1`

# Priority
- Priority: Medium
- Rationale: Set by scaffold input or defaulted for grooming.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Validation
- 2026-11-30: Windows Python 3.14.7: `uv run pytest -q` (8 passed); Linux (6 passed, Tk tests skipped because Linux Tk is absent). Ruff check and format passed.
- Hidden real Tk widgets verify controls, clipboard, topmost, continuation, reset, newline, and responsiveness during a 3 s native sleep.
- Actual Windows screenshot: `docs/pycalc-windows.png`, captured through PowerShell PrintWindow with DPI awareness at the requested 420x560 logical size.
- Per owner override, visual judgement, resizing feel, keyboard integration and double-click remain in the delivery task manual checklist.

# Tasks
- `task_001_deliver_pycalc_v1`

# Notes
- Task `task_001_deliver_pycalc_v1` was finished via `logics-manager flow finish task` on 2026-11-30.
