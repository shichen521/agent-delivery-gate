# Delivery Gate

**Make AI agents earn the right to act.**

A lightweight, cross-agent workflow that turns "go build this" into frozen deliverables, testable acceptance criteria and evidence-backed execution — then closes with a short retrospective loop.

> Practical docs, not a framework. Copy two templates, paste one rule set into your agent platform, and try it on your next non-trivial task.

## The problem

Agents are fast at producing and slow at asking the right questions first. A vague request turns into a confident deliverable that misses the point, and the review conversation becomes a second project.

Delivery Gate treats **planning clarity as a prerequisite for execution**, not a separate document nobody reads:

- **Freeze the problem before acting.** Name the boundary, the acceptance ruler and the point where the work should stop improving.
- **Grill the plan once.** Check five "are we aligned?" criteria before the first edit, command or commit.
- **Close the loop.** Record what was produced, where the plan drifted, and which criteria should change next time.

## How it works

**Main chain**

```text
Split the problem
  → map it to an industry/domain
  → benchmark standards / leaders / papers
  → apply an effort–return curve and a modular architecture
  → grill the plan (are we aligned?)
  → act
  → Record loop: outputs → deviations → upgraded criteria
```

**Six deliverables every gate must produce**

1. Problem statement + boundaries + return metric
2. Paradigm and vocabulary (the industry map)
3. Acceptance ruler + gap list
4. Effort–effective-return curve + plateau stop point
5. Module · stage · role · trigger · tool combination
6. Open questions + closure decisions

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

## What's in the box

| File | What it gives you |
|---|---|
| [`docs/delivery-gate.md`](docs/delivery-gate.md) | The full workflow: chain, six deliverables, evidence rule, five checks, joint-work defaults, Record loop |
| [`docs/platform-rules.md`](docs/platform-rules.md) | Where to put the global rule on each agent platform (DSH, Claude Code, Codex, OpenCode, Hermes Agent, Zed, Gemini CLI) |
| [`templates/gate-template.md`](templates/gate-template.md) | A copy-paste gate to fill before acting |
| [`templates/global-rules-template.md`](templates/global-rules-template.md) | A copy-paste global rule set for your platform |
| [`docs/record-20261230.md`](docs/record-20261230.md) | One complete, redacted Record-loop example with numbers and evidence |
| [`docs/13-sets-detail.md`](docs/13-sets-detail.md) | Case study: 13 candidate "skeleton" configurations across six workflow rings |
| [`docs/13-sets-variant-table.md`](docs/13-sets-variant-table.md) | The 13-set comparison table with the J01 hard split and tie-break note |
| [`docs/pending-card-draft.md`](docs/pending-card-draft.md) | A five-part distilled lesson card (draft; approval left to the human) |
| [`evidence/rule-load-test-20261230.md`](evidence/rule-load-test-20261230.md) | Cross-platform rule-loading test matrix, commands, exit codes and limits |

## Use it in 60 seconds

1. **Copy the gate.** Open [`templates/gate-template.md`](templates/gate-template.md) and fill problem, boundary, acceptance ruler, return curve + stop point, architecture and open questions. Then do one grill pass.
2. **Install the rule globally.** Paste [`templates/global-rules-template.md`](templates/global-rules-template.md) into your platform's global instruction file. Paths are listed in [`docs/platform-rules.md`](docs/platform-rules.md). A project's own `AGENTS.md` may be more specific but should not weaken the gate.
3. **Act in bounded lanes.** Non-trivial tasks: at most 3 parallel lanes, each owning explicit output paths; the lead integrates and cross-checks.
4. **Close with a Record.** Use the format in [`docs/record-20261230.md`](docs/record-20261230.md): acceptance ticks, outputs, deviations, upgraded criteria, plateau call, continue/downgrade/stop.

## Field test snapshot (2026-12-30)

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
11. **No formal open-source license.** No license is attached yet; check reuse/distribution rights before copying. If you need a clear license, open an Issue.
12. **Maintenance status.** This is a methodology package and a one-run record, not a production tool or a long-term maintained product.

## Feedback wanted

The most useful feedback is a concrete failure or improvement, not "looks good":

- Is the rule set **too long or too heavy** for everyday tasks? How can simple tasks avoid the overhead without losing the checks?
- How would you turn the five "aligned" checks into a **more objective, scorable acceptance rubric**?
- **Platform gaps:** precedence, length limits, append-vs-new-file behavior, surfaces we missed.
- **Template usability:** does `gate-template.md` work for research, coding, data governance, operations?
- **Plateau detection:** how should ε/patience be chosen for different tasks to avoid stopping too early or looping without value?
- **Record loop:** what makes deviation review actually change criteria instead of becoming paperwork?

Open an Issue with a counterexample, a failed run, an adapted template or a platform note.

## Notes

- This repo is a process package and methodology note. It contains no 70015 lexicon data, device details, internal paths or credentials.
- Case numbers and conclusions are kept from the original workspace; paths are context only.
