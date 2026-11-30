## item_015_polish_and_release_pycalc_v1_3 - Polish and release PyCalc v1.3
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 100%
> Confidence: 90%
> Progress: 90%
> Complexity: Medium
> Theme: Desktop polish
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 18:05:28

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
- request-AC1 -> This backlog slice. Proof: AC1: Section headers and expanded cards have DPI-aware 8px corners in both themes; warm panel opens measure below 100ms on Windows with raw evidence in docs/.
- request-AC2 -> This backlog slice. Proof: AC2: Three vector calculator-and-chevron icons have matching PNG previews and multi-size ICO files; the selected icon appears in the window, executable and installed shortcut.
- request-AC3 -> This backlog slice. Proof: AC3: Four visually inspected Windows client-area captures cover light/dark and narrow/wide open panels without black bands; an English user README covers installation, examples, shortcuts, commands and FAQ.
- request-AC4 -> This backlog slice. Proof: AC4: Windows executable passes tests and frozen smoke, local Start menu install is refreshed, branch rebases on origin/main and v1.3.0 publishes with PyCalc.exe.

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
