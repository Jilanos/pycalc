## prod_002_pycalc_product_brief - PyCalc product brief
> Date: 2026-11-30
> Status: Proposed
> Related request: `req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons`
> Related backlog: `item_007_light_dark_theme_slider_with_sun_and_moon`, `item_008_searchable_help_side_panel_with_calculation_shortcuts`, `item_009_ghost_pill_action_buttons`, `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`
> Related task: `task_002_deliver_pycalc_v1_1`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.

# Overview
Pocket Python console for quick calculations as a Windows exe, now friendlier for non-Python users.

# Goals
- Make every common calculation discoverable without knowing Python.
- Pleasant look in light and dark.

# Non-goals
- Autocompletion, syntax highlighting while typing, plotting.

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
- Product back-reference: `req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons`
- Task back-reference: `task_002_deliver_pycalc_v1_1`
