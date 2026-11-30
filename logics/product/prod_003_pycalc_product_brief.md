## prod_003_pycalc_product_brief - PyCalc product brief
> Date: 2026-11-30
> Status: Settled
> Related request: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
> Related backlog: `item_011_crisp_large_sun_and_moon_theme_slider`
> Related task: `task_003_deliver_pycalc_v1_2`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.
> Indicators reviewed: 2026-11-30 17:21:02

# Overview
Pocket Python console for quick calculations as a Windows exe.

# Goals
- Polished, fast and readable UI in both themes.

# Non-goals
- New calculation features.

# Scope and guardrails
- In: a larger DPI-aware theme slider, cached collapsible Usual commands, tonal action buttons, shared bottom bar, Windows executable, screenshots and delivery documentation.
- Out: new engine features, additional examples, installer, signing or publication.

# Key product decisions
- Keep English UI copy and all 39 tested examples.
- Rasterize geometric icons at high resolution and scale with Windows DPI.
- Build command cards once; retain the same widgets and section state while hidden.
- Validate locally on main and commit each ordered slice; no remote or push.

# Success signals
- Crisp icons in both themes at 100% and 150% scaling.
- Warm panel opens below 100ms, measured through completed Tk layout and paint.
- Readable contrast, aligned responsive buttons and a single bottom bar.
- Rebuilt exe passes the Windows smoke test and matches the documentation.

# Delivery overview
```mermaid
flowchart LR
    Review[Owner review] --> Theme[Theme slider]
    Theme --> Commands[Usual commands]
    Commands --> Actions[Tonal actions]
    Actions --> Build[Windows build and proof]
```

# References
- Product back-reference: `item_011_crisp_large_sun_and_moon_theme_slider`
- Task back-reference: `task_003_deliver_pycalc_v1_2`
