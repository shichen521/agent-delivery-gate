# Six-ring system in 5 minutes (quickstart)

The six rings: **Trigger → Gather → Process → Verify → Deliver → Record**. A seventh, independent ring
**Eval (evaluation ring)** wraps them: 22 hard gates + a 40-lens penalty score + an external blind score.
Scoring inputs are **manual** (g_core / g_phys); the machinery (gather, gates, recompute, record, escalate, trigger) is automated.

```bash
# 1) status of the protection layer (tasks P01..P17) + dashboard HTML
node ops/sixring.mjs protect

# 2) evaluation ring: 22 gates + 40-lens score + external blind score -> report + history
node ops/eval_ring.mjs

# 3) manual g: list / show / set (recomputes S and mean)
node ops/lens_set.mjs list
node ops/lens_set.mjs set "pragmatics" 0.15 0.16 --why "notes"
```
Portable (no host dependency): `python tools/lens_cli.py list|show|set --file examples/lenses.json --lens ...`.

**Penalty model** (`tools/penalty_model.py`, `tools/lens_cli.py`) — `S = 10·exp(−(0.6·g_core + 0.4·g_phys))`, g∈[0,1].
Current 40-lens example: mean **5.98 → 8.91** (min 7.93).

**Gates (22)**: contract verify · tool lock · self-test fixtures · sensitivity/specificity (pooled) · tamper property test ·
DR drill · ledger chain + off-host HMAC · cross-disk/cross-host anchor · VPS audit + facts · protect tasks not degraded ·
docs present · 8 global rules · ack sample · no-mean-regression · SBOM · privacy scan · SLOs · debt ledger · clock skew ·
manual-g file · claims audit (docs numbers == state). See `docs/eval-gates.md`.
