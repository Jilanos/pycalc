## prod_004_pycalc_v1_3_polish_brief - PyCalc v1.3 polish brief
> Date: 2026-11-30
> Status: Proposed
> Related request: `req_003_pycalc_v1_3_visual_polish_and_windows_release`
> Related backlog: `item_015_polish_and_release_pycalc_v1_3`
> Related task: `task_004_deliver_pycalc_v1_3`
> Related architecture: (none yet)
> Reminder: Update status, linked refs, scope, decisions, success signals, and open questions when you edit this doc.
> Indicators reviewed: 2026-11-30 18:10:59

# Overview
A crisp pocket Python calculator ready to download and launch.

# Goals
- Readable rounded commands, recognizable icon and clear user onboarding.

# Non-goals
- New calculation features or runtime dependencies.

# Scope and guardrails
- In: rounded cached command shapes, vector icon variants, real client captures, user README, Windows build and installation, GitHub publication.
- Out: calculation semantics, new dependencies in the app, changes to v1 through v1.2 workflow history.

# Key product decisions
- Use icon A for its blue/yellow contrast and clean silhouette. Retain B and C for later comparison.
- Keep the cached drawing surface. Round section and card corners with an 8px logical radius.
- Install per user and reuse the embedded executable icon for the shortcut.

# Success signals
- Windows tests and frozen executable smoke pass without Python on PATH.
- Warm command panel opens stay under 100ms in the recorded Windows runs.
- Four real client screenshots show both themes and widths without black bands.
- The v1.3.0 release provides a downloadable PyCalc.exe.

# Delivery flow
```mermaid
flowchart LR
    Polish --> Validate
    Validate --> Install
    Install --> Publish
```

# References
- Product back-reference: `req_003_pycalc_v1_3_visual_polish_and_windows_release`
- Task back-reference: `task_004_deliver_pycalc_v1_3`
