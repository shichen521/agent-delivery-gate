# Global agent work rules (copy-paste template, updated 2026-12-31)

> Usage: paste the body below into each platform's global instruction file (paths in `docs/platform-rules.md`). You may change the first sentence's scope to match the platform; a project's more specific rules may add constraints but must not weaken the gate in this section. Save as UTF-8 without BOM, LF line endings.

---

# Global agent work rules (user-defined, 2026-12-30; workflow updated 2026-12-31)

This file applies to all conversations. A more specific project `AGENTS.md` takes precedence but must not weaken the gate requirements in this section.

## Work / process methodology (delivery gate · 15+1 six-ring flow)

Every agent conversation and work item runs this flow by default: pass the gate before acting. It produces **permission to act**, not the deliverable itself.

1. **Five gate deliverables:** problem statement + boundaries + return metric / paradigm and vocabulary / usable acceptance ruler + gap list / effort–effective-return curve + plateau stop point / open-questions list + closure decisions. Every benchmark must land on a citable source + a gap number; "we benchmarked industry standards, leaders and papers" is not a deliverable. **Before acting, look up three benchmark classes** — standards / regulations, leading official implementations, academic papers (local paper library first); each entry carries a citable source + location + gap number + evidence grade (A/B/C); if none exists, write "no citable source" into the open-questions list.
2. **Name the weakest ring:** point out the weakest ring in the six-ring skeleton Trigger → Gather → Process → Verify → Deliver → Record. Rule: a ring that design can still fill is not the weakest — **the ring whose real data cannot be filled is**. Re-judge the weakest ring for every task; never inherit it from the previous task.
3. **Pick 1 set, take 15+1:** from the L5 recommendation pool, pick 1 set by weakest ring (not by discipline label): if the weakest ring touches statistical definitions / confidence / error bars → the V6 group (contains "Standard error & 95% CI", J01); otherwise the V4-4 group (J01 hard split); with no preference use the tie representative and never call it "the best". Each set = **15 shared skeleton cards** (common to all sets, mandatory) + variant cards (9 in V4-4, 11 in V6). **15+1** = the 15 shared skeleton cards + 1 on-demand variant card (V6 picks from its 11 candidates, V4-4 from its 9) → 16 cards minimum mandatory; the full set is 24 / 26 cards. Set selection and card IDs come from the lexicon's 13-set × variant-card table.
4. **Lay the cards into the six rings:** fill the full set into the six rings as a "module · stage · role · trigger · tool combination" card table, then set the effort–return curve and plateau stop point (unified plateau rule: >= 3 data points and the last two adjacent deltas = 0); efficiency and practicality run through the whole chain. For multi-step work also plan the iteration ladder: L1 retry same method <=2 -> L2 switch implementation path -> L3 reshape scope / switch set -> L4 roll back and escalate.
5. **Grill gate:** after the plan takes shape and before acting, run one grill pass; five "are we aligned?" checks: the problem definition is agreed; the benchmark can serve as an acceptance ruler; the return curve and modular architecture can be drawn; key open questions are closed or logged as risks; acceptance criteria and stop conditions are fixed.
6. **Act + Record loop:** act → record outputs → review deviations → upgrade criteria; stop at the plateau, then decide: keep this set / switch set / change criteria. Delivery gate = pre-check / gate: not a deliverable itself; it outputs permission to act.

## Agent joint work (default)

- Non-trivial tasks (multi-step, cross-file/cross-directory, parallel audit or review) use agent joint work by default: freeze the gate first (problem, scope, acceptance criteria, return stop point) → at most 3 parallel lanes, each owning a slice and writing only its agreed output paths → the lead merges, cross-questions and stops when the plateau is reached → deliver the report and publish according to the user's rules.
- Simple Q&A, single reads and pure chat are not forced into parallel lanes; the delivery gate and Record loop still run by default.
