# -*- coding: utf-8 -*-
"""Math penalty-function lens scorer (stdlib only).

Score a system per evaluation lens:
    S_i = 10 * exp( -( w_c * g_core_i + w_p * g_phys_i ) )
where g_core, g_phys in [0,1] (0 = closed / no structural limit, 1 = fully open),
default w_c = 0.6, w_p = 0.4 (must sum to 1).

Input JSON:
{
  "weights": {"core": 0.6, "phys": 0.4},              # optional
  "lenses": [
    {"lens": "Engineering", "g_core_pre": 0.30, "g_phys_pre": 0.35,
     "g_core_post": 0.08, "g_phys_post": 0.10, "why": "..."},
    ...
  ]
}
Output: per-lens S_pre / S_post / x (penalty exponent) / delta + means;
exit code 1 if any g out of range or weights invalid.

Usage: python tools/penalty_model.py lenses.json [--json]
"""
import json
import math
import sys

DEFAULT_W = (0.6, 0.4)


def score(g_core, g_phys, w=(0.6, 0.4)):
    for g in (g_core, g_phys):
        if not (0.0 <= g <= 1.0):
            raise ValueError("g must be within [0,1], got %r" % (g,))
    x = w[0] * g_core + w[1] * g_phys
    return 10.0 * math.exp(-x), x


def evaluate(doc):
    w = doc.get("weights") or {}
    wc = float(w.get("core", DEFAULT_W[0])); wp = float(w.get("phys", DEFAULT_W[1]))
    if abs((wc + wp) - 1.0) > 1e-9 or wc < 0 or wp < 0:
        raise ValueError("weights must be non-negative and sum to 1")
    w = (wc, wp)
    rows = []
    for item in (doc.get("lenses") or doc.get("rows") or []):
        s_pre, x_pre = score(item["g_core_pre"], item["g_phys_pre"], w)
        s_post, x_post = score(item["g_core_post"], item["g_phys_post"], w)
        rows.append({
            "lens": item.get("lens", ""),
            "x_pre": round(x_pre, 4), "S_pre": round(s_pre, 2),
            "x_post": round(x_post, 4), "S_post": round(s_post, 2),
            "delta": round(s_post - s_pre, 2),
            "why": item.get("why", ""),
        })
    n = len(rows)
    mean = lambda k: round(sum(r[k] for r in rows) / n, 2) if n else None
    return {
        "formula": "S = 10 * exp(-(w_c*g_core + w_p*g_phys))",
        "weights": {"core": wc, "phys": wp},
        "count": n,
        "mean_pre": mean("S_pre"), "mean_post": mean("S_post"),
        "min_pre": min((r["S_pre"] for r in rows), default=None),
        "min_post": min((r["S_post"] for r in rows), default=None),
        "max_post": max((r["S_post"] for r in rows), default=None),
        "rows": rows,
    }


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as f:
        doc = json.load(f)
    try:
        res = evaluate(doc)
    except ValueError as e:
        print("INVALID:", e)
        return 1
    if "--json" in argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        print("%s  (w=%s)" % (res["formula"], res["weights"]))
        for r in res["rows"]:
            print("%-24s x %.3f -> %.2f   =>  x %.3f -> %.2f  (%+.2f)  %s" % (
                r["lens"], r["x_pre"], r["S_pre"], r["x_post"], r["S_post"], r["delta"], r["why"][:60]))
        print("mean %.2f -> %.2f | min -> %.2f | max -> %.2f" % (
            res["mean_pre"], res["mean_post"], res["min_post"], res["max_post"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
