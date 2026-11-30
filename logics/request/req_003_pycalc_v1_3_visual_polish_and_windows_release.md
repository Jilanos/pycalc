## req_003_pycalc_v1_3_visual_polish_and_windows_release - PyCalc v1.3 visual polish and Windows release
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 90%
> Complexity: Medium
> Theme: Desktop polish
> Reminder: Update status/understanding/confidence and linked backlog/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 18:13:40

# AI Context
- Summary: Preserve the cached panel and previous release history while polishing Windows delivery.
- Keywords: pycalc, visual, polish, windows, release
- Use when: implementing or verifying v1.3 visuals and release evidence.
- Skip when: changing calculation semantics.

# Needs
- Deliver the owner-approved overnight polish and publish v1.3.0.

# Context
- Preserve v1 to v1.2 workflow history. One sequential task covers the full authorized release.
- Keep the cached canvas renderer and measure warm open latency including layout and paint.

# Acceptance criteria
- AC1: Section headers and expanded cards have DPI-aware 8px corners in both themes; warm panel opens measure below 100ms on Windows with raw evidence in docs/.
- AC2: Three vector calculator-and-chevron icons have matching PNG previews and multi-size ICO files; the selected icon appears in the window, executable and installed shortcut.
- AC3: Four visually inspected Windows client-area captures cover light/dark and narrow/wide open panels without black bands; an English user README covers installation, examples, shortcuts, commands and FAQ.
- AC4: Windows executable passes tests and frozen smoke, local Start menu install is refreshed, branch rebases on origin/main and v1.3.0 publishes with PyCalc.exe.

# Definition of Ready (DoR)
- [x] Problem statement is explicit and user impact is clear.
- [x] Scope boundaries (in/out) are explicit.
- [x] Acceptance criteria are testable.
- [x] Dependencies and known risks are listed.

# Companion docs
- Product brief(s): `prod_004_pycalc_v1_3_polish_brief`
- Architecture decision(s): (none yet)

# References
- src/pycalc/commands.py
- scripts/capture-window.ps1
- scripts/build-windows.sh

# Backlog
- `item_015_polish_and_release_pycalc_v1_3`

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
