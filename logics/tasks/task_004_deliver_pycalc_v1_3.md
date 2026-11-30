## task_004_deliver_pycalc_v1_3 - Deliver PyCalc v1.3
> From version: 1.0.0
> Schema version: 1.0
> Status: In progress
> Understanding: 100%
> Confidence: 95%
> Progress: 90%
> Complexity: Medium
> Theme: Implementation delivery
> Reminder: Update status/understanding/confidence/progress and linked request/backlog references when you edit this doc.
> Owner: Paul
> Indicators reviewed: 2026-11-30 18:05:28

# AI Context
- Summary: Preserve the cached panel and previous release history while polishing Windows delivery.
- Keywords: deliver, pycalc
- Use when: implementing or verifying v1.3 visuals and release evidence.
- Skip when: changing calculation semantics.

# Context
- Orchestrate the scaffolded request chain and keep sibling implementation slices linked.

# Plan
- [ ] 1. Implement rounded cards, vector icon variants and client capture fix.
- [ ] 2. Build Windows, measure latency, capture and inspect all visuals.
- [ ] 3. Refresh install and user docs, validate and commit.
- [ ] 4. Rebase, push main and publish v1.3.0 executable.
- [ ] ADR 009 checkpoint: update affected Logics docs during each meaningful wave and leave the repo commit-ready.
- [ ] Keep commit creation under operator control; do not force one commit per micro-step.
- [ ] GATE: do not close until lint, audit, and scaffold validation pass.

# Backlog
- `item_015_polish_and_release_pycalc_v1_3`

# Definition of Done (DoD)
- [ ] Generated request, product, backlog, and task docs are present.
- [ ] Context-pack handoff is available when requested.
- [ ] Validation passes.
- [ ] Meaningful waves followed ADR 009: affected docs updated and the repo left commit-ready without automatic commits.

# AC Traceability
- request-AC1 -> `item_015_polish_and_release_pycalc_v1_3`. Proof deferred to slice closeout.
- request-AC2 -> `item_015_polish_and_release_pycalc_v1_3`. Proof deferred to slice closeout.
- request-AC3 -> `item_015_polish_and_release_pycalc_v1_3`. Proof deferred to slice closeout.
- request-AC4 -> `item_015_polish_and_release_pycalc_v1_3`. Proof deferred to slice closeout.

# Validation
- (no validation recorded yet)

# Report
- Implementation and Windows verification complete. Publication is the remaining step.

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
