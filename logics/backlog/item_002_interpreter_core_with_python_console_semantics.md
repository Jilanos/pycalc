## item_002_interpreter_core_with_python_console_semantics - Interpreter core with Python console semantics
> From version: 1.0.0
> Schema version: 1.0
> Status: Ready
> Understanding: 90%
> Confidence: 85%
> Progress: 0%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:26:45

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: interpreter, core, python, console, semantics
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- The UI needs a GUI-free engine that behaves exactly like the Python console and never hangs the app.

# Scope
- In:
  - Session class on code.InteractiveConsole: push line, more-input state, stdout/stderr capture, repr echo, `_`, traceback formatting without internal frames, preloaded namespace (math, cmath, statistics, from math import *), reset, evaluation in a worker thread with timeout and interruption.
- Out:
  - Sandboxing for untrusted code; the user is the only author.

# Acceptance criteria
- Unit tests cover echo, silent assignment, multi-line def and for blocks, `_`, print capture, SyntaxError and runtime error output, preloaded names, reset, and a `while True: pass` stopped by the timeout with the session still usable.

# AC Traceability
- request-AC2 -> This backlog slice. Proof: Unit tests cover echo, silent assignment, multi-line def and for blocks, `_`, print capture, SyntaxError and runtime error output, preloaded names, reset, and a `while True: pass` stopped by the timeout with the session still usable.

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
