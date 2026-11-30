## req_002_pycalc_v1_2_crisp_theme_slider_fast_compact_usual_commands_panel_modern_buttons - PyCalc v1.2: crisp theme slider, fast compact usual commands panel, modern buttons
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Complexity: Medium
> Theme: Desktop calculator
> Reminder: Update status/understanding/confidence and linked backlog/task references when you edit this doc.
> Indicators reviewed: 2026-11-30 17:21:01

# AI Context
- Summary: Address the owner review of v1.1 with crisp controls, cached compact commands and a rebuilt exe.
- Keywords: pycalc, crisp, theme, slider, fast, compact, usual, commands, panel, modern, buttons
- Use when: checking v1.2 behavior against the owner acceptance criteria.
- Skip when: changing engine semantics or adding calculation examples.

# Needs
- Owner review of v1.1 (30/11/2026): sun and moon look pixelated and sit beside the switch; the help panel lags when it opens; the name Help, the search bar and the large entries do not suit; pill buttons look dated; light theme buttons and input lines lack contrast.

# Context
- Theme slider: bigger (about 64x30 px at 100 % scaling), the sun and the moon drawn inside the track/knob, rendered from vector or high-resolution images scaled with the Windows DPI (CTkImage with light/dark variants), never from font glyphs; click and Space toggle kept.
- Panel renamed Usual commands (header button 'Usual commands', F1 kept). No search bar. Sections (Arithmetic, Roots and powers, ...) are collapsible headers, all collapsed by default except the first; entries are compact rows or cards (syntax in monospace, one-line explanation, example) that reflow into more columns as the window widens to the right; clicking an entry still inserts its example.
- Opening must feel instant: build the panel content once (lazy on first open, or at startup in the background), then show/hide it; no per-open widget rebuild, no layout thrash; target under 100 ms to visible on the owner's machine, measured.
- Buttons: replace the ghost pills with a modern look chosen by the builder within these lines: soft tonal filled buttons (no outline, 8 px radius, subtle fill, stronger on hover, crisp vector icons plus word), Copy as the accented primary action, Stop in red tone and only active while running; equal widths on one row when the window allows, two rows at 420 px; good contrast in both themes.
- Bottom bar: the status text (Ready · Enter: run · Shift+Enter: newline) on the same line as the Always on top switch.
- Light theme: input lines and button text with clear contrast (WCAG AA for text).

# Acceptance criteria
- AC1: A larger slider shows a crisp sun and moon inside it in both themes at 100 % and 150 % scaling; toggle by click and Space; setting persists.
- AC2: The side panel is called Usual commands, has no search bar, uses collapsible sections, compact entries that use more columns when widened, inserts examples on click, and opens in under 100 ms after the first open (measured and logged); all 39 examples still evaluate.
- AC3: Action buttons follow the tonal modern style with vector icons, Copy accented, Stop red only while running; contrast passes in both themes; status text shares the Always on top line.
- AC4: Exe rebuilt and smoke-tested; new screenshots (light and dark, panel open, narrow and wide) in docs/; README and report updated.

# Definition of Ready (DoR)
- [x] Problem statement is explicit and user impact is clear.
- [x] Scope boundaries (in/out) are explicit.
- [x] Acceptance criteria are testable.
- [x] Dependencies and known risks are listed.

# Companion docs
- Product brief(s): `prod_003_pycalc_product_brief`
- Architecture decision(s): (none yet)

# References
- src/pycalc
- docs/pycalc-v1.1-dark.png
- docs/pycalc-v1.1-light.png

# Backlog
- `item_011_crisp_large_sun_and_moon_theme_slider`
- `item_012_fast_compact_usual_commands_panel_with_collapsible_sections`
- `item_013_modern_tonal_action_buttons_and_single_bottom_bar`
- `item_014_rebuild_exe_screenshots_and_docs_for_v1_2`

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |
