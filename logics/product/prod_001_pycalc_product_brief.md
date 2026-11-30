## prod_001_pycalc_product_brief - PyCalc product brief
> Date: 2026-11-30
> Status: Proposed
> Related request: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
> Related backlog: `item_001_repository_skeleton_with_uv_ruff_and_pytest`, `item_002_interpreter_core_with_python_console_semantics`, `item_003_customtkinter_calculator_window`, `item_004_input_history_and_settings_persistence`, `item_005_windows_exe_build_and_smoke_test`, `item_006_readme_and_usage_guide`
> Related task: `task_001_deliver_pycalc_v1`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.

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
- In: scaffolded request, product, backlog, orchestration task, validation, and handoff context.
- Out: unrelated workflow docs and implementation of generated tasks.

# Key product decisions
- Use structured input as the source of truth for generated docs.
- Keep generated write paths local and repo-bounded.

# Success signals
- Generated docs pass lint and audit without broad manual rewrites.
- Context-pack output can be handed to an implementation agent directly.

# References
- Product back-reference: `req_000_pycalc_python_console_calculator_as_a_windows_exe`
- Task back-reference: `task_001_deliver_pycalc_v1`
