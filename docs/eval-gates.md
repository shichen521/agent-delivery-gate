# Eval gates (22)

| ID | Gate | What it checks |
|---|---|---|
| G1 | contract verify | tools.json contract suite passes |
| G2 | tool lock | tools.lock.json sha matches tools.json |
| G3 | self-test fixtures | mutation fixtures pass |
| G4 | sensitivity/specificity | pooled bench: 0 false positives, all mutations detected |
| G5 | tamper property test | random edits/deletes detected |
| G6 | DR drill | restore ledger+anchor from second host and verify |
| G7 | ledger chain | sha256 chain + off-host HMAC (keyring) verify |
| G8 | anchors | local + cross-host anchor heads match |
| G9 | second-host audit | external audit ok and facts pass (soft when ssh down) |
| G10 | protection tasks | no unauthorised degraded tasks |
| G11 | docs present | canonical docs exist |
| G12 | global rules | 8 rule files carry the eval-ring section |
| G13 | ack sample | at least one measured delivery→ACK latency |
| G14 | no regression | mean score delta ≥ −0.05 (lens-count change resets baseline) |
| G15 | SBOM | components + per-script sha256 manifest |
| G16 | privacy scan | forbidden keys / mirror allowlist, 0 violations |
| G17 | SLOs | freshness / on-time / repair success / ack latency |
| G18 | tech-debt ledger | LOC + duplicate ratio tracked |
| G19 | clock skew | cross-host skew ≤ 5 s (soft when unavailable) |
| G20 | manual g | `lens-g.manual.json` exists with 40 lenses (evaluation is manual) |
| G21 | external blind score | second-host rubric score ≥ 8 (soft when unreachable) |
| G22 | claims audit | numbers in docs match state files |
