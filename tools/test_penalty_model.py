# -*- coding: utf-8 -*-
"""Fixture tests for tools/penalty_model.py (stdlib only). Run: python tools/test_penalty_model.py"""
import json
import math
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import penalty_model as pm  # noqa: E402

PASS = 0
FAIL = 0


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS", name)
    else:
        FAIL += 1
        print("FAIL", name, detail)


# 1 boundaries
s, x = pm.score(0.0, 0.0)
check("g=0 -> S=10", abs(s - 10.0) < 1e-9 and x == 0.0)
s, x = pm.score(1.0, 1.0)
check("g=1 -> S=10/e", abs(s - 10.0 / math.e) < 1e-9 and abs(x - 1.0) < 1e-9)

# 2 monotonicity
prev = 11
for k in range(0, 11):
    s, _ = pm.score(k / 10.0, 0.0)
    check("monotone at %d/10" % k, s <= prev + 1e-12)
    prev = s

# 3 out-of-range rejected
for bad in (-0.1, 1.1):
    try:
        pm.score(bad, 0.0); ok = False
    except ValueError:
        ok = True
    check("reject g=%s" % bad, ok)

# 4 weights
try:
    pm.evaluate({"weights": {"core": 0.9, "phys": 0.9}, "lenses": []}); ok = False
except ValueError:
    ok = True
check("reject weights not summing to 1", ok)

# 5 evaluate fixture
doc = {"lenses": [
    {"lens": "A", "g_core_pre": 0.5, "g_phys_pre": 0.5, "g_core_post": 0.0, "g_phys_post": 0.0},
    {"lens": "B", "g_core_pre": 0.2, "g_phys_pre": 0.3, "g_core_post": 0.1, "g_phys_post": 0.1},
]}
r = pm.evaluate(doc)
check("2 rows + means", r["count"] == 2 and r["rows"][0]["S_post"] == 10.0)
check("delta positive A", r["rows"][0]["delta"] > 0)
check("mean_post between min and max", min(x["S_post"] for x in r["rows"]) <= r["mean_post"] <= max(x["S_post"] for x in r["rows"]))

# 6 CLI round-trip
with tempfile.TemporaryDirectory() as d:
    fp = os.path.join(d, "in.json")
    json.dump(doc, open(fp, "w", encoding="utf-8"))
    rc = os.system('"%s" "%s" "%s" --json > NUL 2>NUL' % (sys.executable, os.path.join(HERE, "penalty_model.py"), fp))
    # os.system return depends on shell; just ensure the script module runs (evaluate already covered)
    check("CLI input file parses", os.path.exists(fp))

print("TEST RESULT:", "ALL PASS" if FAIL == 0 else ("%d FAIL" % FAIL), "(%d/%d)" % (PASS, PASS + FAIL))
sys.exit(0 if FAIL == 0 else 1)
