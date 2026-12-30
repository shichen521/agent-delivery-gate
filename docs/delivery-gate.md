# Delivery Gate

> Every agent conversation and work item runs this flow by default: pass the gate before acting. The gate produces **permission to act**, not the deliverable itself.

## Main chain

Split the problem → map it to an industry → benchmark industry standards / leaders / papers → apply an effort-return curve and a modular architecture → **grill the plan once it takes shape, before acting** (act only after "are we aligned?") → act → **Record loop** (record outputs → review deviations → upgrade criteria).

## Principle running through the whole chain

Efficiency and practicality come first — through every step, not as a final step.

## Every step must produce a deliverable

> Early notes called these "five deliverables"; the actual checklist has six items. The old name is kept for cross-reference.

1. Problem statement + boundaries + return metric
2. Paradigm and vocabulary (mapped to an industry)
3. Usable acceptance ruler + gap list
4. Effort–effective-return curve + plateau stop point
5. Module · stage · role · trigger · tool combination
6. Open-questions list + closure decisions

## Evidence requirement

Every benchmark must land on a citable source + a gap number. "We benchmarked industry standards, leaders and papers" is not a deliverable.

## The five "are we aligned?" checks

1. The problem definition is agreed.
2. The benchmark basis can serve as an acceptance ruler.
3. The return curve and modular architecture can be drawn.
4. Key open questions are closed or logged as risks.
5. Acceptance criteria and stop conditions are fixed.

## Delivery gate = pre-check / gate

It is not a deliverable itself; it outputs permission to act.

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
- **Plateau call:** use the task's effort–effective-return curve to judge whether marginal return has stopped rising; stop at the plateau.
- **Three-way decision:** continue / downgrade / stop.

## Templates

- Fill before acting: [`templates/gate-template.md`](../templates/gate-template.md)
- Cross-platform global rule: [`templates/global-rules-template.md`](../templates/global-rules-template.md)
