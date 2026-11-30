## task_004_deliver_pycalc_v1_3 - Deliver PyCalc v1.3
> From version: 1.0.0
> Schema version: 1.0
> Status: Done
> Understanding: 100%
> Confidence: 95%
> Progress: 100%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 18:13:41

# AI Context
- Summary: Preserve the cached panel and previous release history while polishing Windows delivery.
- Keywords: deliver, pycalc
- Use when: implementing or verifying v1.3 visuals and release evidence.
- Skip when: changing calculation semantics.

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [x] 1. Implement rounded cards, vector icon variants and client capture fix.
- [x] 2. Build Windows, measure latency, capture and inspect all visuals.
- [x] 3. Refresh install and user docs, validate and commit.
- [x] 4. Rebase, push main and publish v1.3.0 executable.
- [x] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [x] Keep commit creation under operator control; do not force one commit per micro-step.
- [x] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_015_polish_and_release_pycalc_v1_3`

# Definition of Done (DoD)
- [x] Generated request, product, backlog, and task docs are present.
- [x] Context-pack handoff is available when requested.
- [x] Validation passes.
- [x] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> This task. Proof: Rounded cached shapes in aed07c4; four Windows client captures inspected. scripts/measure_panel.py final raw samples in docs/panel-performance-v1.3*.json: 80 warm opens, maximum 80.16ms including layout and paint.
- request-AC2 -> This task. Proof: Three SVG/PNG/ICO concepts retained in docs/logo-alternatives/. Seven ICO sizes verified, A selected and loaded by the Windows window and executable. Installed extracted icon inspected; shortcut target/icon/hash verification passed.
- request-AC3 -> This task. Proof: Four final docs/pycalc-v1.3-*.png inspected at 770x560 and 1340x560 with both themes and open panel. No black bands. README and docs/windows-development.md cover user onboarding and reproduction.
- request-AC4 -> This task. Proof: Windows build passed 63 tests, Ruff and frozen smoke; installed copy smoke passed. Main fast-forwarded to d3990e4. https://github.com/Jilanos/pycalc/releases/tag/v1.3.0 is published with PyCalc.exe (20825988 bytes), GitHub digest sha256:17302e6ea6aba1fe587fe505bffc16dcc168b7f82b4d1c5ba9833b42d3cad67e matches local and installed files.

# Validation
- bash scripts/build-windows.sh passed on 2026-11-30: 63 Windows tests, Ruff, PyInstaller and frozen smoke without Python on PATH.
- uv run pytest -q passed on 2026-11-30: 51 Linux tests, Tk modules skipped; Windows ran the real widgets.
- scripts/measure_panel.py and --settle-ms 200 passed: 80 warm opens, max 80.16ms.
- Installed executable smoke, i18n validate, review check, workflow lint/audit and release validate passed.
- gh release view v1.3.0 confirmed published release and matching asset SHA256.
- command: `bash scripts/build-windows.sh` | result: passed | date: 2026-11-30 | note: 63 Windows tests, Ruff and frozen smoke; installed smoke passed. v1.3.0 published; GitHub asset digest matches local SHA256. Warm panel max 80.16ms.
- Finish workflow executed on 2026-11-30.
- Linked backlog/request close verification passed.

# Report
- Delivered and published v1.3.0. Windows install and shortcut refreshed. Actual Start menu cache remains unverified; no delivery decision is pending.
- Finished on 2026-11-30.
- Linked backlog item(s): `item_015_polish_and_release_pycalc_v1_3`
- Related request(s): `req_003_pycalc_v1_3_visual_polish_and_windows_release`

# Links
- Request: `req_003_pycalc_v1_3_visual_polish_and_windows_release`
- Product brief(s): `prod_004_pycalc_v1_3_polish_brief`
- Architecture decision(s): (none yet)

# Executions
| When | Runner | Run id | Title | State | PR | Notes |
| --- | --- | --- | --- | --- | --- | --- |

# Wave 1
- Rounded cached canvas geometry, vector icon concepts, title-bar icon, client-only DPI capture and per-user installer implemented.
- First Windows build passed 63 tests, Ruff and frozen smoke without Python on PATH. All four client captures inspected; visual review corrected the effective corner radius before the final build.
- A selected for blue/yellow contrast; seven ICO sizes from 16 to 256px are retained for every variant.

# Wave 2
- Final Windows build: 63 tests and frozen smoke passed. Installed copy smoke passed with matching SHA256 17302e6ea6aba1fe587fe505bffc16dcc168b7f82b4d1c5ba9833b42d3cad67e.
- All four final client captures inspected. Icon A and extracted executable icon inspected; all three multi-size ICO files verified.
- Warm panel maximum: 42.26ms consecutive, 80.16ms with 200ms idle. Raw samples in docs/panel-performance-v1.3*.json.
- README rewritten for users; reproduction and evidence in docs/windows-development.md and docs/v1.3-validation.md.
- Actual Start menu icon cache remains a visual owner check. Target/icon/hash checks pass.

# Publication
- Release: https://github.com/Jilanos/pycalc/releases/tag/v1.3.0
- Source tag commit: d3990e474deaf2cce01cdce5798b1d9858f33c38. GitHub asset digest matches docs/build-windows.json.
