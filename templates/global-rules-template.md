# Global agent work rules (copy-paste template, 2026-12-30)

> Usage: paste the body below into each platform's global instruction file (paths in `docs/platform-rules.md`). You may change the first sentence's scope to match the platform; a project's more specific rules may add constraints but must not weaken the gate in this section. Save as UTF-8 without BOM, LF line endings.

---

# Global agent work rules (user-defined, 2026-12-30)

This file applies to all conversations. A more specific project `AGENTS.md` takes precedence but must not weaken the gate requirements in this section.

## Work / process methodology (delivery gate)

Every agent conversation and work item runs this flow by default: pass the gate before acting. It produces **permission to act**, not the deliverable itself.

1. **Main chain:** split the problem → map it to an industry → benchmark industry standards / leaders / papers → apply an effort–return curve and a modular architecture → **grill the plan once it takes shape, before acting** (act only after "are we aligned?") → act → **Record loop** (record outputs → review deviations → upgrade criteria).
2. **Principle running through the chain:** efficiency and practicality first — through every step, not only at the end.
3. **Every step must produce a deliverable:** problem statement + boundaries + return metric / paradigm and vocabulary / usable acceptance ruler + gap list / effort–effective-return curve + plateau stop point / module · stage · role · trigger · tool combination / open-questions list + closure decisions.
4. **Evidence requirement:** every benchmark must land on a citable source + a gap number. "We benchmarked industry standards, leaders and papers" is not a deliverable.
5. **Five "are we aligned?" checks:** the problem definition is agreed; the benchmark can serve as an acceptance ruler; the return curve and modular architecture can be drawn; key open questions are closed or logged as risks; acceptance criteria and stop conditions are fixed.
6. **Delivery gate = pre-check / gate:** it is not a deliverable itself; it outputs permission to act.

## Agent joint work (default)

- Non-trivial tasks (multi-step, cross-file/cross-directory, parallel audit or review) use agent joint work by default: freeze the gate first (problem, scope, acceptance criteria, return stop point) → at most 3 parallel lanes, each owning a slice and writing only its agreed output paths → the lead merges, cross-questions and stops when the plateau is reached → deliver the report and publish according to the user's rules.
- Simple Q&A, single reads and pure chat are not forced into parallel lanes; the delivery gate and Record loop still run by default.
