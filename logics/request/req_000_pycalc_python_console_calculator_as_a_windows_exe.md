## req_000_pycalc_python_console_calculator_as_a_windows_exe - PyCalc: Python console calculator as a Windows exe
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 85%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence and linked backlog/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 15:41:55

# AI Context
- Summary: (unfilled: replace before this doc is used)
- Keywords: pycalc, python, console, calculator, windows, exe
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Needs
- Type lines of Python like in a Python console to compute things, without opening a Python IDE or terminal.
- Ship it as one Windows .exe that runs on a machine without Python installed.
- Look a little nicer than a plain console: dark theme, readable results, quick history.

# Context
- Owner decisions (30/11/2026): Python, CustomTkinter UI, interpreter built on code.InteractiveConsole in the same process, math, cmath and statistics preloaded (module names plus `from math import *`), PyInstaller onefile build.
- Writing rules are exactly those of the Python console: expressions echo their repr, assignments are silent, multi-line blocks end on an empty line, imports of bundled modules work, tracebacks show on error, `_` holds the last result.
- The build must run on Windows: Windows Python 3.14 is reachable from WSL through `cmd.exe /c py`; PyInstaller cannot produce a Windows exe from Linux.
- Personal project, code and docs in English, git identity paul.mondou@live.fr, no remote yet. Commit subjects follow `type[SCOPE]: message`.

# Acceptance criteria
- AC1: A uv Python project with src layout, ruff and pytest runs green on Linux and Windows, with the interpreter core testable without any GUI.
- AC2: The interpreter core evaluates lines with Python console semantics (echo, silent assignment, multi-line blocks, `_`, imports, tracebacks, captured print output) with math, cmath and statistics preloaded, and stops a runaway evaluation after a configurable time without freezing the app.
- AC3: A CustomTkinter window (dark theme, monospace font, coloured input, result and error lines, input box with Enter to run, Shift+Enter for a new line, clear, copy last result, always-on-top toggle) stays responsive during evaluation and usable at about 420x560 px.
- AC4: Up/Down recall previous inputs; the input history and window settings persist between launches in the user's AppData folder; a reset clears variables without restarting.
- AC5: One script builds PyCalc.exe on Windows with PyInstaller onefile and an icon; a smoke test launches the exe, evaluates `sqrt(2)*pi` and checks the result; exe size and start time are recorded.
- AC6: The README explains install-free use, keyboard shortcuts, preloaded modules, limits (no pip install at runtime) and how to rebuild the exe.

# Definition of Ready (DoR)
- [x] Problem statement is explicit and user impact is clear.
- [x] Scope boundaries (in/out) are explicit.
- [x] Acceptance criteria are testable.
- [x] Dependencies and known risks are listed.

# Companion docs
- Product brief(s): `prod_001_pycalc_product_brief`
- Architecture decision(s): (none yet)

# References
- AGENTS.md
- LOGICS.md

# Backlog
- `item_001_repository_skeleton_with_uv_ruff_and_pytest`
- `item_002_interpreter_core_with_python_console_semantics`
- `item_003_customtkinter_calculator_window`
- `item_004_input_history_and_settings_persistence`
- `item_005_windows_exe_build_and_smoke_test`
- `item_006_readme_and_usage_guide`

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
