## item_012_fast_compact_usual_commands_panel_with_collapsible_sections - Fast compact Usual commands panel with collapsible sections
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence/progress and linked request/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 16:48:42

# AI Context
- Summary: Cache command cards, collapse sections and verify warm Windows latency.
- Keywords: fast, compact, usual, commands, panel, collapsible, sections
- Use when: (unfilled: replace before this doc is used)
- Skip when: (unfilled: replace before this doc is used)

# Problem
- The panel lags on open, has a search bar the owner does not want and takes too much room.

# Scope
- In:
  - Rename, remove search, collapsible sections, compact responsive multi-column entries, build once then show/hide, open-time measurement, tests.
- Out:
  - New help content beyond the 39 examples.

# Acceptance criteria
- AC2 met, open time logged under 100 ms after first open.

# AC Traceability
- request-AC2 -> This backlog slice. Proof: AC2 met, open time logged under 100 ms after first open.

# Decision framing
- Product framing: Not needed
- Architecture framing: Not needed

# Links
- Product brief(s): `prod_003_pycalc_product_brief`
- Architecture decision(s): (none yet)
- Request: `req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons`
- Primary task(s): `task_003_deliver_pycalc_v1_2`

# Priority
- Priority: Medium
- Rationale: Set by scaffold input or defaulted for grooming.

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Delivery
- Usual commands replaces Help; no search. Eleven keyboard-accessible collapsible headers, only Arithmetic expanded initially; 39 compact clickable cards, one or more columns according to available width. F1 and insertion retained; section and widget identity survive toggling. Panel width does not accumulate in saved closed geometry.
- Build once lazily, then keep native cards mapped beyond the clipped parent edge while hidden. A grid unmap/remap prototype peaked at 102.25ms; profiling located the delay inside Tk update. Clipping reduced the 40 warm opens to medians 42.89–46.69ms and maximum 65.07ms. First construction/open 244.76ms. Windows 11, Python 3.14.7, both themes, 420/640 console widths; timing includes layout and paint. Raw evidence: docs/panel-performance.json; reproduction: uv run python scripts/measure_panel.py.
- Windows: 59 tests passed, including section toggle, real card click, cached identity, F1, responsive columns and all 39 engine examples. Linux: 51 passed, Tk unavailable. Ruff, language contract and review check passed.
- Visual inspection: docs/v1.2-panel-light.png and docs/v1.2-panel-dark-wide.png. Increased native card font sizes after first review and aligned cards with header edges. Crisp drawn chevrons, readable contrast and regular spacing. Remaining action-button styling belongs to item 013.
