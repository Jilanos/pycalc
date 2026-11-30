## prod_001_pycalc_product_brief - PyCalc product brief
> Date: 2026-11-30
> Status: Settled
> Related request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
> Related backlog: `item_001_repository_skeleton_with_uv_ruff_and_pytest`
> Related task: `task_001_deliver_pycalc_v1`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.
> Indicators reviewed: 2026-11-30 15:41:55

# Overview
A pocket Python console for quick engineering calculations, as a double-clickable Windows app.

# Goals
- Compute with full Python syntax in seconds, with no IDE and no Python install.
- Keep the exact console semantics the owner already knows.
- Pleasant small window that can stay on top of other apps.

# Non-goals
- Notebooks, plotting, symbolic maths, unit libraries or numpy in v1.
- Installing packages at runtime.
- macOS or Linux packages.

# Scope and guardrails
- In: trusted Python console, small dark window, persistent input history/settings, locally built Windows exe and usage guide.
- Out: runtime package installation, plotting, signing, installer and automatic updates.

# Key product decisions
- InteractiveConsole preserves Python semantics; worker evaluation keeps Tk responsive.
- Five-second cooperative tracing interrupts Python bytecode. Native blocking calls must return first.
- Persist inputs and window settings in AppData; variables remain session-local.
- Windows Python 3.14 builds a PyInstaller onefile/windowed executable. No push or publication.
- Owner accepts automated GUI proof plus a short remaining manual checklist.

# Success signals
- Linux core tests and real Windows widget tests pass with Ruff.
- Frozen exe calculates the expected value and starts with Python absent from PATH.
- Screenshot, binary size, startup timings and smoke evidence are recorded in docs.

# Delivery overview
```mermaid
flowchart LR
    Input[Python input] --> Worker[Console worker]
    Worker --> Output[Coloured output]
    Input --> History[AppData history]
    Settings[Window settings] --> AppData[AppData JSON]
    Source[Python source] --> Build[Windows PyInstaller]
    Build --> Exe[PyCalc exe]
```

# References
- Product back-reference: `item_001_repository_skeleton_with_uv_ruff_and_pytest`
- Task back-reference: `task_001_deliver_pycalc_v1`
