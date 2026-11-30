## item_015_polish_and_release_pycalc_v1_3 - Polish and release PyCalc v1.3
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop polish
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 18:13:41

# AI Context
- Summary: Preserve the cached panel and previous release history while polishing Windows delivery.
- Keywords: polish, release, pycalc
- Use when: implementing or verifying v1.3 visuals and release evidence.
- Skip when: changing calculation semantics.

# Problem
- Corners, icon, captures and README need a coherent release polish.

# Scope
- In:
  - Rounded cached canvas items, logo variants, client captures, README, Windows build/install and GitHub release.
- Out:
  - Calculation engine changes, old workflow history.

# Acceptance criteria
- AC1: Section headers and expanded cards have DPI-aware 8px corners in both themes; warm panel opens measure below 100ms on Windows with raw evidence in docs/.
- AC2: Three vector calculator-and-chevron icons have matching PNG previews and multi-size ICO files; the selected icon appears in the window, executable and installed shortcut.
- AC3: Four visually inspected Windows client-area captures cover light/dark and narrow/wide open panels without black bands; an English user README covers installation, examples, shortcuts, commands and FAQ.
- AC4: Windows executable passes tests and frozen smoke, local Start menu install is refreshed, branch rebases on origin/main and v1.3.0 publishes with PyCalc.exe.

# AC Traceability
- request-AC1 -> This backlog slice. Proof: Rounded cached shapes in aed07c4; four Windows client captures inspected. scripts/measure_panel.py final raw samples in docs/panel-performance-v1.3*.json: 80 warm opens, maximum 80.16ms including layout and paint.
- request-AC2 -> This backlog slice. Proof: Three SVG/PNG/ICO concepts retained in docs/logo-alternatives/. Seven ICO sizes verified, A selected and loaded by the Windows window and executable. Installed extracted icon inspected; shortcut target/icon/hash verification passed.
- request-AC3 -> This backlog slice. Proof: Four final docs/pycalc-v1.3-*.png inspected at 770x560 and 1340x560 with both themes and open panel. No black bands. README and docs/windows-development.md cover user onboarding and reproduction.
- request-AC4 -> This backlog slice. Proof: Windows build passed 63 tests, Ruff and frozen smoke; installed copy smoke passed. Main fast-forwarded to d3990e4. https://github.com/Jilanos/pycalc/releases/tag/v1.3.0 is published with PyCalc.exe (20825988 bytes), GitHub digest sha256:17302e6ea6aba1fe587fe505bffc16dcc168b7f82b4d1c5ba9833b42d3cad67e matches local and installed files.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_004_pycalc_v1_3_polish_brief`
- Architecture decision(s): (none yet)
- Request: `req_003_pycalc_v1_3_visual_polish_and_windows_release`
- Primary task(s): `task_004_deliver_pycalc_v1_3`

# Priority
- Priority: Medium
- Rationale: Owner-approved release polish; no calculation defect blocks use.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Tasks
- `task_004_deliver_pycalc_v1_3`

# Notes
- Task `task_004_deliver_pycalc_v1_3` was finished via `logics-manager flow finish task` on 2026-11-30.
