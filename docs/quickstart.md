# Quickstart (5 minutes)

## 1. Fill the gate before acting
Copy [`templates/gate-template.md`](../templates/gate-template.md) and fill the five gate deliverables, the 0.5 benchmark look-up table (source + location + gap number + evidence grade), weakest ring / set / 15+1, the six-ring card table, the return curve and the five grill checks.

## 2. Run the companion audit (model configuration example)
```bash
python tools/agent_config_audit.py --help          # 36 hard assertions, stdlib only
python tools/agent_config_audit.py --no-history    # human readable
python tools/agent_config_audit.py --json | tail   # machine readable
```
Expected tail:
```text
RESULT: 36/36  pass, hard_fail=0, soft_fail=0
```

## 3. Prove the checker still works after edits
```bash
python tools/test_agent_config_audit.py
# TEST RESULT: ALL PASS
```

## 4. Decide and stop by the unified rule
- Metric: **fail count** (violations), not pass count.
- Plateau: ≥3 data points with the last two adjacent fail deltas = 0 and fail = 0 → STOP (the companion scheduler disables the periodic sweep, keeps a 5-min event watcher).
- Decisions: CONTINUE / FIX / ESCALATE / STOP.

## 5. Record
Log outputs, deviations and upgraded criteria; see [`docs/delivery-gate.md`](delivery-gate.md) and [`docs/record-20261230.md`](record-20261230.md).
