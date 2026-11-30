## prod_003_pycalc_product_brief - PyCalc product brief
> Date: 2026-11-30
> Status: Proposed
> Related request: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
> Related backlog: `item_011_crisp_large_sun_and_moon_theme_slider`, `item_012_fast_compact_usual_commands_panel_with_collapsible_sections`, `item_013_modern_tonal_action_buttons_and_single_bottom_bar`, `item_014_rebuild_exe_screenshots_and_docs_for_v1_2`
> Related task: `task_003_deliver_pycalc_v1_2`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.

# Overview
Pocket Python console for quick calculations as a Windows exe.

# Goals
- Polished, fast and readable UI in both themes.

# Non-goals
- New calculation features.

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
- Product back-reference: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
- Task back-reference: `task_003_deliver_pycalc_v1_2`
