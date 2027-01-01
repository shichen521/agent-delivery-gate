# Delivery Gate · 15+1 six-ring flow

> Every agent conversation and work item runs this flow by default: pass the gate before acting. The gate produces **permission to act**, not the deliverable itself.

## Flow

```text
Gate: five deliverables
  → name the weakest ring (Trigger → Gather → Process → Verify → Deliver → Record)
  → pick 1 set from the L5 recommendation pool (J01 hard split: statistics/confidence → V6, else V4-4)
  → take 15+1: 15 shared skeleton cards + 1 on-demand variant card (full set is 24 / 26 cards)
  → lay the cards into the six rings: module · stage · role · trigger · tool combination
  → effort–return curve + plateau stop point
  → grill the plan (are we aligned?)
  → act in bounded lanes
  → Record loop: outputs → deviations → upgraded criteria
```

## Gate deliverables (five; missing one = no gate pass)

1. Problem statement + boundaries + return metric
2. Paradigm and vocabulary (mapped to an industry)
3. Usable acceptance ruler + gap list
4. Effort–effective-return curve + plateau stop point
5. Open-questions list + closure decisions

## 0.5 Benchmark look-up (mandatory before acting)

Before acting, look up three classes of benchmark: (1) standards / regulations, (2) leading products / official implementations,
(3) academic papers (local paper libraries first). Each entry = source (URL/path) + location (clause/page/line) + gap number
+ an **evidence grade** (A measured & reproducible / B partial / C inferred-untested; write "untested" explicitly).
If no citable source exists, write "no citable source found" and put it on the open-questions list. This lookup fills deliverable 3.

## Six-ring skeleton and the weakest ring

The workflow skeleton is six rings: **Trigger → Gather → Process → Verify → Deliver → Record**. Pick the weakest ring — not by discipline label. Rule: a ring that design can still fill is not the weakest; **the ring whose real data cannot be filled is**.

**Re-judge every task.** Never inherit the previous task's weakest ring: if a former gap (e.g. Record) now has a real
data source, it is no longer the weakest. When the weakest ring points to several sets, use the tie representative and say so.

## Pick 1 set and take 15+1

- **J01 hard split:** sets in the V6 group all include `J01 Standard error & 95% CI`; sets in the V4-4 group never include it. If the weakest ring touches statistical definitions, confidence or error bars → V6; otherwise → V4-4.
- **Tie note:** when there is no preference, use the tie representative (lowest index among equal top scores); never call it "the best set".
- **15+1:** every set = **15 shared skeleton cards** (common to all sets, mandatory) + variant cards (9 in V4-4, 11 in V6). **15+1** = the 15 shared skeleton cards + 1 on-demand variant card (V6 picks from its 11 candidates, V4-4 from its 9) → 16 cards minimum mandatory; the full set is 24 / 26 cards.
- Card IDs and the full per-ring layout come from the 13-set × variant-card comparison table (see `docs/13-sets-variant-table.md` and `docs/13-sets-detail.md`).

## Lay the cards into the six rings

Fill the full set into the six rings as a **module · stage · role · trigger · tool combination** card table. Roles: the human commander holds decision authority (D); agents only hold R/A/P/I (RAPID). Add the effort–return curve and the plateau stop point. Efficiency and practicality run through the whole chain.

## Evidence requirement

Every benchmark must land on a citable source + a gap number. "We benchmarked industry standards, leaders and papers" is not a deliverable.

## Intermediate iteration (inner and outer loop)

- **Inner loop per target:** change -> verify (plus regression: anything that passed before must still pass) -> judge -> log; one target and one variable at a time.
- **Four iteration signals:** verification FAIL; the change has no effect (switch implementation path, do not blindly retry); a new config executor is discovered (reset the scope); the change drifts back (fix the executor first).
- **Ladder:** L1 retry the same method (<= 2) -> L2 switch implementation path -> L3 reshape scope / switch set -> L4 roll back and escalate.
- **Outer loop:** per-round metric = delta(pass) and regression-break count (must be 0). Continue while delta > 0 and breaks = 0.

## The five "are we aligned?" checks

1. The problem definition is agreed.
2. The benchmark basis can serve as an acceptance ruler.
3. The return curve and modular architecture can be drawn.
4. Key open questions are closed or logged as risks.
5. Acceptance criteria and stop conditions are fixed.

## Grill gate

Once the plan takes shape and before acting, run one grill pass and answer the five checks above. Act only after "are we aligned?" is satisfied. The delivery gate is a pre-check / gate: it is not a deliverable itself; it outputs permission to act.

## Agent joint work (default)

- Non-trivial tasks (multi-step, cross-file/cross-directory, parallel audit or review) use agent joint work by default:
  - Freeze the gate first (problem, scope, acceptance criteria, return stop point).
  - At most 3 parallel lanes; each lane has its own slice and writes only its agreed output paths.
  - The lead merges, cross-questions and stops when the plateau is reached.
  - Deliver the report and publish it according to the user's rules.
- Simple Q&A, single reads and pure chat are not forced into parallel lanes; the delivery gate and Record loop still apply by default.

## Record loop

- **Record outputs:** actual products of this round, with path, size, checksum or citable evidence.
- **Review deviations:** which criteria were missed, whether definitions moved mid-flight, what needs correction.
- **Upgrade criteria:** turn this round's lessons into criteria usable next round (add to global rules/templates when needed).
- **Plateau call (unified definition):** >= 3 data points and the last two adjacent deltas = 0 (integer form of the <= 0.2 pt / <= 5% rule);
  automated runs write DECISION = CONTINUE / FIX / ESCALATE / STOP.
- **Three-way decision:** keep this set / switch set / change criteria (equivalently: continue / downgrade / stop).

## Templates

- Fill before acting: [`templates/gate-template.md`](../templates/gate-template.md)
- Cross-platform global rule: [`templates/global-rules-template.md`](../templates/global-rules-template.md)
