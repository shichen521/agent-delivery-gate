# Changelog

All notable changes to Delivery Gate are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/).

## [0.6.0] - 2027-01-02

### Added

- Portable manual-g CLI `tools/lens_cli.py` (+ `tools/test_lens_cli.py`, 6 tests) — list/show/set on any lenses JSON.
- Docs: `docs/quickstart-6ring.md`, `docs/glossary.md`, `docs/eval-gates.md` (22-gate evaluation ring spec).
- `examples/lenses.json`: 40-lens example, mean 5.98 → 8.91.

## [0.5.1] - 2027-01-02

### Changed

- `examples/lenses.json`: 28 → **40** evaluation lenses; penalty-model mean 5.98 → 8.95 (min 7.74).
- `docs/record-20270102.md` addendum: 19-gate evaluation loop (SBOM · privacy scan · 4 SLOs · tech-debt ledger · clock skew ≤5 s) and off-host HMAC key rotation (k001→k002).

## [0.5.0] - 2027-01-02

### Added

- `tools/penalty_model.py`: math penalty-function lens scorer — `S = 10·exp(−(0.6·g_core + 0.4·g_phys))`, stdlib only; `tools/test_penalty_model.py` (20 fixture tests, all pass).
- `docs/record-20270102.md`: worked protection layer for agent session logs (watchdog → auto-repair → strict replay → hash chain → off-host anchor → two channels → ack), 16 sub-tasks across the six rings; 28-lens score 6.45 → 9.15 with explicit penalty terms.

## [0.4.5] - 2027-01-01

### Added

- `docs/record-20270101.md`: platform-period close-out of the companion audit — 36/36 assertions, 14 history points, plateau `DECISION: STOP`, and upstream skill slim-down v2.12.0 (`SKILL.md` 21,156 → 17,264 B; scripts unchanged).

## [0.4.4] - 2027-01-01

### Added

- `docs/quickstart.md`: 5-minute quickstart (fill the gate → run the audit → run fixture tests → apply the unified fail-metric stop rule → record).

## [0.4.3] - 2027-01-01

### Added

- `--flush-notifications` + persistent `NOTIFY.jsonl` ledger in `tools/agent_config_audit.py` (multi-channel notification fallback for headless sessions).

## [0.4.2] - 2027-01-01

### Changed

- Sync `tools/agent_config_audit.py`: reads `DECISION.txt` (STOP + new FAIL → FIX and re-enable scheduled task); archives resolved `ESCALATE.txt`.

## [0.4.1] - 2027-01-01

### Changed

- Sync `tools/agent_config_audit.py` with the upstream skill: records `notify_rc` on FAIL (verified 0 in a real fail drill), env-overridable knowledge-base dirs, whole-log `model=` capture (any model name, passthrough counted separately).

## [0.4.0] - 2027-01-01

### Added

- Companion tooling: `tools/agent_config_audit.py` (36 checks, stdlib only) and `tools/test_agent_config_audit.py` (9 fixture tests), documented in `docs/companion-audit-tools.md`.
- README contents table links both; version bumped to 0.4.0.

## [0.3.0] - 2027-01-01

### Added

- Mandatory **0.5 benchmark look-up** step (standards / leading official implementations / academic papers) with **evidence grades A/B/C** in `README.md`, `docs/delivery-gate.md`, `templates/gate-template.md` and `templates/global-rules-template.md`.
- **Intermediate iteration** section: inner loop (change -> verify + regression -> judge -> log), four iteration signals, L1-L4 ladder, outer loop delta and regression-break count.
- **Unified plateau rule**: >= 3 data points and the last two adjacent deltas = 0 (integer form of the <= 0.2 pt / <= 5% rule); DECISION values CONTINUE / FIX / ESCALATE / STOP.
- **Weakest-ring re-judgement** rule: never inherit the previous task's weakest ring.

### Changed

- `templates/gate-template.md`: benchmark table gains Location + Evidence-grade columns; new 5b iteration-plan block; epsilon/patience line replaced by the unified plateau rule.

## [0.2.0] - 2026-12-31

### Changed

- **Default workflow replaced with the delivery gate + 15+1 six-ring flow** (`README.md`, `docs/delivery-gate.md`, `templates/global-rules-template.md`, `templates/gate-template.md`): five gate deliverables → name the weakest ring (Trigger → Gather → Process → Verify → Deliver → Record) → pick 1 set (J01 hard split: statistics/confidence → V6, else V4-4) → take **15+1** (15 shared skeleton cards + 1 on-demand variant card; full set 24 / 26 cards) → lay the cards into the six rings as a module · stage · role · trigger · tool combination card table → grill → act → Record loop.
- The old "main chain" wording (split problem → map industry → benchmark → curve → grill → act → Record) was removed from the rule text and all templates.
- `docs/platform-rules.md`: load-test prompt updated to the 15+1 wording; noted that the 2026-12-30 load-test evidence applies to the v0.1.0 wording.
- Local global rule files on all 7 platforms were updated to the new wording on 2026-12-31.

## [0.1.0] - 2026-12-30

### Added

- Delivery-gate workflow: main chain, six deliverables, evidence requirement, five "are we aligned?" checks, Agent joint work default and Record loop (`docs/delivery-gate.md`).
- Cross-platform global rule locations and merge notes for DSH, Claude Code, Codex, OpenCode, Hermes Agent, Zed and Gemini CLI (`docs/platform-rules.md`).
- Copy-paste templates for the gate (`templates/gate-template.md`) and the global rule (`templates/global-rules-template.md`).
- One complete, redacted Record-loop example with acceptance evidence, deviations, upgraded criteria and plateau call (`docs/record-20261230.md`).
- Case study: 13 candidate six-ring configurations with a variant-card comparison table and detailed breakdown (`docs/13-sets-detail.md`, `docs/13-sets-variant-table.md`).
- Rule-loading test matrix with commands, exit codes and limitations (`evidence/rule-load-test-20261230.md`).
- English rewrite of the whole repository, GitHub description and topics.
- MIT license, citation metadata, changelog, contributing guide, issue templates and launch kit.
- Workflow diagram (`assets/delivery-gate-flow.svg`) and social-preview image (`assets/social-preview.png`).

### Known limitations

See the "Honest limitations" section of the README. This is a single-day, self-assessed practice package, not a controlled study or production tool.
