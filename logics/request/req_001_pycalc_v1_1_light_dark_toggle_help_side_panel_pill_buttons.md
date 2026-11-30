## req_001_pycalc_v1_1_light_dark_toggle_help_side_panel_pill_buttons - PyCalc v1.1: light/dark toggle, help side panel, pill buttons
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 90%
> Confidence: 85%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence and linked backlog/task references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 16:03:25

# AI Context
- Summary: Owner-requested theme choice, discoverable calculation examples and ghost pill actions.
- Keywords: pycalc, light, dark, toggle, help, side, panel, pill, buttons
- Use when: implementing or verifying the v1.1 delivery.
- Skip when: investigating unrelated engine or packaging changes.

# Needs
- Switch between light and dark themes with a clickable slider showing a sun and a moon.
- Open a side panel listing every usual calculation shortcut for people who do not know Python.
- Replace the current plain buttons with nicer pill buttons.

# Context
- Owner review of v1 on 30/11/2026: v1 works; the four buttons Clear, Copy result, Reset and Stop look ugly.
- Button style chosen by the owner: ghost pill buttons, rounded, thin outline, transparent fill that fills on hover, icon plus short word (Copy, Reset, Clear, Stop) under the input box, two per row when narrow; Stop turns red and is only active during a computation.
- Theme toggle: a small slider-style switch in the header with a sun and a moon, toggled by click (and keyboard), choice persisted with the other settings; both themes keep the input/result/error colour roles readable.
- Help panel: opens and closes from a header button and a shortcut (F1), slides in on the right side of the window (window widens or panel overlays when narrow), searchable, grouped sections, each entry shows syntax, short explanation and example; clicking an entry inserts the example in the input box.

# Acceptance criteria
- AC1: A sun/moon slider in the header switches light and dark themes instantly on click or Space; the choice survives a restart; contrast stays readable for input, result and error lines in both themes.
- AC2: An F1 or header-button side panel lists, in grouped searchable sections, at least: arithmetic (+ - * / // % **, pow, divmod, operator precedence, scientific notation 1e-3, digit separator 1_000), roots and powers (sqrt, cbrt, x**(1/n), exp), absolute value and rounding (abs, round(x, n), floor, ceil, trunc), logarithms (log, log10, log2, log(x, base)), trigonometry in radians (sin cos tan, asin acos atan, atan2, hypot, degrees, radians, sin(radians(30))), constants (pi, e, tau, inf), integers (factorial, comb, perm, gcd, lcm, isqrt), complex numbers (j, cmath.sqrt(-1), abs and phase), statistics (mean, median, stdev, sum, min, max on lists), reuse (_ and variables), multi-line blocks with Shift+Enter, and number formatting (f"{x:.3f}", round). Clicking an entry inserts its example; every example runs without error in the engine (tested).
- AC3: Clear, Copy, Reset and Stop are ghost pill buttons with icon and word, hover fill, keyboard focus ring, tooltips; Stop is red and enabled only while a computation runs; the layout holds at 420x560 px in both themes.
- AC4: Tests cover theme persistence, help-entry insertion and that every help example evaluates; the Windows exe is rebuilt and smoke-tested; screenshots of both themes with the panel open are stored in docs/; README and report updated.

# Definition of Ready (DoR)
- [x] Problem statement is explicit and user impact is clear.
- [x] Scope boundaries (in/out) are explicit.
- [x] Acceptance criteria are testable.
- [x] Dependencies and known risks are listed.

# Companion docs
- Product brief(s): `prod_002_pycalc_product_brief`
- Architecture decision(s): (none yet)

# References
- src/pycalc
- README.md
- docs/pycalc-windows.png

# Backlog
- `item_007_light_dark_theme_slider_with_sun_and_moon`
- `item_008_searchable_help_side_panel_with_calculation_shortcuts`
- `item_009_ghost_pill_action_buttons`
- `item_010_rebuild_exe_screenshots_and_docs_for_v1_1`

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
