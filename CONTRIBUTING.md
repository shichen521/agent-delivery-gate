# Contributing and giving feedback

The most useful contribution is a concrete failure, counterexample or adaptation — not "looks good".

## What to send

- A **worked gate** from your own task: what you froze, what the gate caught, what happened.
- A **platform adaptation**: version, global rule path, how you verified it loaded, and any gap.
- A **counterexample**: where the gate made things slower, encouraged paperwork or failed to prevent a wrong deliverable.
- A **template improvement**: a field that was missing, confusing or unused.
- A **translation or port**: adapt the rules for another agent platform, editor or team workflow.

## How to send it

- Use the issue templates under [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE).
- Start a thread in [Discussions](https://github.com/shichen521/agent-delivery-gate/discussions) for open-ended questions and "share your gate" stories.
- Pull requests are welcome for docs, templates, diagrams and platform notes.

## Ground rules

- **Use English in the repository** (the published docs are English-only).
- **No private data**: remove credentials, device IDs, customer names, internal hostnames and private paths before posting. Redact, do not just hide.
- **Evidence over claims**: include a command, number, quote or link where relevant. Mark estimates as estimates.
- **State limits**: if a result comes from one run, one model or self-assessment, say so.
- **Keep global rules general**: no batch-specific paths, example IDs or "preferred answer" hard-coded in the global template.
- Be specific and kind. Critique the artifact, not the person.

## Review cadence

Issues and PRs are reviewed as time allows (target: within 48 hours when possible). Changes that alter scoring, claims or limitations should update the changelog and the relevant doc in the same PR.
