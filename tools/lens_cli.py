# -*- coding: utf-8 -*-
"""Portable manual-g CLI for the penalty lens model (stdlib only).

Usage:
  python tools/lens_cli.py list  --file examples/lenses.json
  python tools/lens_cli.py show  --file examples/lenses.json --lens "语用学"
  python tools/lens_cli.py set   --file examples/lenses.json --lens "语用学" --g-core 0.15 --g-phys 0.16
Notes: g in [0,1]; S = 10*exp(-(0.6*g_core + 0.4*g_phys)); values are MANUAL inputs.
"""
import argparse, json, math, sys

def score(gc, gp):
    if not (0.0 <= gc <= 1.0 and 0.0 <= gp <= 1.0):
        raise ValueError("g out of [0,1]")
    return round(10.0 * math.exp(-(0.6 * gc + 0.4 * gp)), 2)

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def find(doc, name):
    for it in doc.get("lenses", []):
        if it.get("lens") == name:
            return it
    return None

def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("list", "show", "set"):
        p = sub.add_parser(name)
        p.add_argument("--file", required=True)
        if name in ("show", "set"):
            p.add_argument("--lens", required=True)
        if name == "set":
            p.add_argument("--g-core", type=float, required=True)
            p.add_argument("--g-phys", type=float, required=True)
            p.add_argument("--why", default="")
    a = ap.parse_args(argv)
    doc = load(a.file)
    if a.cmd == "list":
        for it in doc.get("lenses", []):
            print("%5.2f  %s  (g %s/%s)" % (score(it["g_core_post"], it["g_phys_post"]), it["lens"], it["g_core_post"], it["g_phys_post"]))
        return 0
    it = find(doc, a.lens)
    if not it:
        print("lens not found:", a.lens, file=sys.stderr); return 1
    if a.cmd == "show":
        print(json.dumps({"lens": it["lens"], "g_core": it["g_core_post"], "g_phys": it["g_phys_post"], "S": score(it["g_core_post"], it["g_phys_post"])}, ensure_ascii=False))
        return 0
    try:
        s = score(a.g_core, a.g_phys)
    except ValueError as e:
        print("INVALID:", e, file=sys.stderr); return 1
    it["g_core_post"] = a.g_core; it["g_phys_post"] = a.g_phys
    if a.why: it["why"] = a.why
    with open(a.file, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    print(json.dumps({"set": it["lens"], "g_core": a.g_core, "g_phys": a.g_phys, "S": s}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
