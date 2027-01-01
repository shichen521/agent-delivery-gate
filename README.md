# Delivery Gate

**Make AI agents earn the right to act.**

A lightweight, cross-agent workflow that turns "go build this" into frozen deliverables, testable acceptance criteria and evidence-backed execution — then closes with a short retrospective loop.

> Practical docs, not a framework. Copy two templates, paste one rule set into your agent platform, and try it on your next non-trivial task.

[![License: MIT](https://img.shields.io/badge/license-MIT-2dd4bf.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-v0.4.5-60a5fa.svg)](CHANGELOG.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-f59e0b.svg)](CONTRIBUTING.md)

![Delivery Gate workflow](assets/delivery-gate-flow.svg)

## The problem

Agents are fast at producing and slow at asking the right questions first. A vague request turns into a confident deliverable that misses the point, and the review conversation becomes a second project.

Delivery Gate treats **planning clarity as a prerequisite for execution**, not a separate document nobody reads:

- **Freeze the problem before acting.** Name the boundary, the acceptance ruler and the point where the work should stop improving.
- **Grill the plan once.** Check five "are we aligned?" criteria before the first edit, command or commit.
- **Close the loop.** Record what was produced, where the plan drifted, and which criteria should change next time.

## How it works

**Default flow: delivery gate → 15+1 six-ring card set**

```text
Gate: five deliverables (problem · paradigm · acceptance ruler · curve+stop · open questions)
  → 0.5 benchmark look-up (standards / official implementations / papers, evidence grade A/B/C)
  → name the weakest ring in the six-ring skeleton (re-judged for this task)
    (Trigger → Gather → Process → Verify → Deliver → Record)
  → pick 1 set from the L5 recommendation pool (J01 hard split: statistics/confidence → V6, else V4-4)
  → take 15+1: 15 shared skeleton cards + 1 on-demand variant card
    (the full set is 24 cards in V4-4 or 26 in V6)
  → lay the cards into the six rings: module · stage · role · trigger · tool combination
  → effort–return curve + plateau stop point (>= 3 data points, last two adjacent deltas = 0)
  → grill the plan (are we aligned?)
  → act in bounded lanes
  → Record loop: outputs → deviations → upgraded criteria
```

**Five gate deliverables (missing one = no gate pass)**

1. Problem statement + boundaries + return metric
2. Paradigm and vocabulary (the industry map)
3. Acceptance ruler + gap list
4. Effort–effective-return curve + plateau stop point
5. Open questions + closure decisions

**The six rings and the weakest ring**

The workflow skeleton has six rings: **Trigger → Gather → Process → Verify → Deliver → Record**. Pick the weakest ring — not by discipline label. A ring that design can still fill is not the weakest; **the ring whose real data cannot be filled is**. Re-judge it for every task — never inherit the previous task's weakest ring.

**Pick 1 set and take 15+1**

- **J01 hard split:** V6-group sets all include `J01 Standard error & 95% CI`; V4-4 sets never do. If the weakest ring touches statistical definitions, confidence or error bars → V6; otherwise → V4-4.
- Every set = **15 shared skeleton cards** (common to all sets, mandatory) + variant cards (9 in V4-4, 11 in V6).
- **15+1** = the 15 shared skeleton cards + 1 on-demand variant card → 16 cards minimum mandatory; the full set is 24 / 26 cards. Fill the full set into the six rings as a **module · stage · role · trigger · tool combination** card table.

**Five "are we aligned?" checks**

- [ ] The problem definition is agreed
- [ ] The benchmark can serve as an acceptance ruler
- [ ] The return curve and modular architecture can be drawn
- [ ] Key open questions are closed or logged as risks
- [ ] Acceptance criteria and stop conditions are fixed

**Record loop**

Capture the real outputs with evidence → review deviations (missed criteria, moving definitions, wrong assumptions) → upgrade criteria for the next round → stop at the plateau → decide: continue / downgrade / stop.

**Agent joint work (default)**

For non-trivial work (multi-step, cross-file, needs parallel audit or review): freeze the gate first → run at most **3 parallel lanes**, each writing only its agreed output paths → the lead merges and cross-questions → stop when the plateau is reached → deliver and publish.

Simple Q&A, single reads and small chat do not need parallel lanes; the gate and Record loop still apply by default.

## 30-second example

| Without a gate | With Delivery Gate |
|---|---|
| "Clean up this workspace." → the agent moves files immediately, keeps no rollback manifest, and nobody agreed what "clean" means. | **Gate:** boundary = workspace only; no deletes before a manifest; acceptance = healthcheck passes, move manifest written, every move has a rollback path; stop point = two audit rounds with no new P0/P1 findings and marginal return ≤ 1. **Then act** in bounded lanes, and close with a Record. |

The real redacted example — including acceptance evidence, deviations and upgraded criteria — is in [`docs/record-20261230.md`](docs/record-20261230.md).

## What's in the box

| File | What it gives you |
|---|---|
| [`docs/delivery-gate.md`](docs/delivery-gate.md) | The full workflow: gate deliverables, weakest ring, 15+1 six-ring card table, evidence rule, five checks, joint-work defaults, Record loop |
| [`docs/platform-rules.md`](docs/platform-rules.md) | Where to put the global rule on each agent platform (DSH, Claude Code, Codex, OpenCode, Hermes Agent, Zed, Gemini CLI) |
| [`templates/gate-template.md`](templates/gate-template.md) | A copy-paste gate to fill before acting |
| [`templates/global-rules-template.md`](templates/global-rules-template.md) | A copy-paste global rule set for your platform |
| [`docs/record-20261230.md`](docs/record-20261230.md) | One complete, redacted Record-loop example with numbers and evidence |
| [`docs/record-20270101.md`](docs/record-20270101.md) | Companion audit close-out: 36/36, 14 history points, STOP, and upstream skill slim-down v2.12.0 |
| [`docs/13-sets-detail.md`](docs/13-sets-detail.md) | Case study: 13 candidate "skeleton" configurations across six workflow rings |
| [`docs/13-sets-variant-table.md`](docs/13-sets-variant-table.md) | The 13-set comparison table with the J01 hard split and tie-break note |
| [`docs/pending-card-draft.md`](docs/pending-card-draft.md) | A five-part distilled lesson card (draft; approval left to the human) |
| [`evidence/rule-load-test-20261230.md`](evidence/rule-load-test-20261230.md) | Cross-platform rule-loading test matrix, commands, exit codes and limits |
| [`evidence/rule-load-test-20261231.md`](evidence/rule-load-test-20261231.md) | Re-test after the 15+1 workflow update: files changed and load status per platform |
| [`docs/launch-kit.md`](docs/launch-kit.md) | Short posts for sharing the workflow (Show HN, Reddit, X, dev.to, LinkedIn) |
| [`assets/delivery-gate-flow.svg`](assets/delivery-gate-flow.svg) | The workflow diagram used at the top of this README |
| [`assets/social-preview.png`](assets/social-preview.png) | 1200×630 social-preview card for GitHub and share links |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to send useful feedback and what makes a good case study |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) | Issue forms for case studies, platform adaptations and counterexamples |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |
| [`CITATION.cff`](CITATION.cff) | Citation metadata for using or adapting the workflow |
| [`docs/quickstart.md`](docs/quickstart.md) | 5-minute quickstart: fill the gate, run the audit, prove the checker, apply the unified stop rule |
| [`tools/agent_config_audit.py`](tools/agent_config_audit.py) | Companion audit script: 36 stdlib-only assertions over local agent model configs (+ fixture tests) |
| [`docs/companion-audit-tools.md`](docs/companion-audit-tools.md) | What the companion audit script checks, usage, scope and limits |
| [`LICENSE`](LICENSE) | MIT license |

## Use it in 60 seconds

1. **Copy the gate.** Open [`templates/gate-template.md`](templates/gate-template.md) and fill problem, boundary, acceptance ruler, return curve + stop point, architecture and open questions. Then do one grill pass.
2. **Install the rule globally.** Paste [`templates/global-rules-template.md`](templates/global-rules-template.md) into your platform's global instruction file. Paths are listed in [`docs/platform-rules.md`](docs/platform-rules.md). A project's own `AGENTS.md` may be more specific but should not weaken the gate.
3. **Act in bounded lanes.** Non-trivial tasks: at most 3 parallel lanes, each owning explicit output paths; the lead integrates and cross-checks.
4. **Close with a Record.** Use the format in [`docs/record-20261230.md`](docs/record-20261230.md): acceptance ticks, outputs, deviations, upgraded criteria, plateau call, continue/downgrade/stop.

## Field test snapshot (2026-12-30; workflow updated 2026-12-31)

| Platform | Global rule file | Load status |
|---|---|---|
| DSH | `~/.dsh/AGENTS.md` | Confirmed injected (`Additional instructions from: ~/.dsh/AGENTS.md`) |
| Claude Code | `~/.claude/CLAUDE.md` | Headless content load passed |
| Codex | `~/.codex/AGENTS.md` | Headless content load passed (provider API key required in process env) |
| OpenCode | `~/.config/opencode/AGENTS.md` | Headless content load passed |
| Hermes Agent | `%LOCALAPPDATA%/hermes/SOUL.md` | Headless content load passed (`--oneshot`) |
| Zed | `%APPDATA%/Zed/AGENTS.md` | File written; file-only evidence, no headless entry point |
| Gemini CLI | `~/.gemini/GEMINI.md` | File written; auth not configured, load not tested |

Commands, exit codes and raw observations are in [`evidence/rule-load-test-20261230.md`](evidence/rule-load-test-20261230.md) and [`docs/platform-rules.md`](docs/platform-rules.md).

## Honest limitations (read first)

1. **One day, one case — not a controlled experiment.** This repo is a workflow practice from 2026-12-30, not a peer-reviewed study or RCT. Treat the conclusions as experience notes that need external replication.
2. **Self-assessment bias.** Acceptance scores, the retrospective and the "plateau" call were done by the same agent that executed the work. Keep them as process records, not effect evidence.
3. **No long-running, multi-task validation.** There is no controlled data yet on whether the gate reliably improves quality or slows tasks down. Simple Q&A is not forced into parallel lanes, but the gate and Record still apply and may add overhead.
4. **Incomplete platform coverage.** Headless single-request loading was tested on 5 platforms; Zed has no headless entry point (file evidence only); Gemini CLI has the file but no configured auth and no load test. IDE plugins, desktop apps, subagents and remote sessions were not tested. Platform updates or path/precedence changes can change behavior.
5. **Small model/language scope.** Load-test prompts were in Chinese and used a deepseek-flash-class route. Other models, languages and very long contexts were not tested.
6. **Precedence and conflict rules are not exhaustive.** Conflicts between global rules and project `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`, platform system prompts and multiple global files are not fully specified. DSH's AGENTS chain has a 65,536-byte limit; other platforms' limits were not systematically checked.
7. **Subjective criteria.** The five "aligned" checks and the plateau thresholds (ε, patience) depend on the task and are not automatically judged. Under real pressure they can degrade into paperwork.
8. **Case-data dependency.** The 13 candidate skeletons come from a specific 70015-card lexicon and an L4/L5 scoring rubric; fields and card IDs do not transfer directly to other domains. The original workspace data is not public.
9. **Local path assumptions.** Docs use `~` / `%APPDATA%` / `%LOCALAPPDATA%` for typical locations, but platform versions, install styles (portable, container, remote) differ; verify against official docs and your own test before rollout.
10. **Redaction may be imperfect.** Device addresses, adb serials, internal storage paths and memory-vault paths were removed before publishing; relative paths and case numbers remain. Report any leak via an Issue.
11. **License covers reuse, not correctness.** Docs and templates are released under the MIT License (see [`LICENSE`](LICENSE)); this grants permission to reuse and adapt, not a warranty that the workflow improves outcomes. Reuse at your own judgment, and cite the repository if you build on it.
12. **Maintenance status.** This is a methodology package and a one-run record, not a production tool or a long-term maintained product.

## Feedback wanted

The most useful feedback is a concrete failure or improvement, not "looks good":

- Is the rule set **too long or too heavy** for everyday tasks? How can simple tasks avoid the overhead without losing the checks?
- How would you turn the five "aligned" checks into a **more objective, scorable acceptance rubric**?
- **Platform gaps:** precedence, length limits, append-vs-new-file behavior, surfaces we missed.
- **Template usability:** does `gate-template.md` work for research, coding, data governance, operations?
- **Plateau detection:** how should ε/patience be chosen for different tasks to avoid stopping too early or looping without value?
- **Record loop:** what makes deviation review actually change criteria instead of becoming paperwork?

Open an Issue with a counterexample, a failed run, an adapted template or a platform note. For open-ended discussion, use [Discussions](https://github.com/shichen521/agent-delivery-gate/discussions). Ready-to-post launch copy is in [`docs/launch-kit.md`](docs/launch-kit.md).

## Release and citation

- **Version:** v0.4.5 (2027-01-01) — see [`CHANGELOG.md`](CHANGELOG.md).
- **Citation:** use [`CITATION.cff`](CITATION.cff) or cite `shichen521 (2026), Delivery Gate, https://github.com/shichen521/agent-delivery-gate`.
- **License:** MIT — see [`LICENSE`](LICENSE).

## Notes

- This repo is a process package and methodology note. It contains no 70015 lexicon data, device details, internal paths or credentials.
- Case numbers and conclusions are kept from the original workspace; paths are context only.
