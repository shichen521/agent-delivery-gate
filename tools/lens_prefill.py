#!/usr/bin/env python3
"""lens_prefill.py — 40 透镜自动初审底稿：给还没填 g_core/g_phys 的透镜填 0.5/0.5（标记 why=auto-prefill-unreviewed），
  供人复核时逐条改。用法: python tools/lens_prefill.py [--file examples/lenses.json]"""
import argparse, json, sys

ap = argparse.ArgumentParser()
ap.add_argument("--file", default="examples/lenses.json")
args = ap.parse_args()
d = json.load(open(args.file, encoding="utf-8"))
n = 0
for l in d["lenses"]:
    if not isinstance(l.get("g_core"), (int, float)) or not isinstance(l.get("g_phys"), (int, float)):
        l["g_core"] = 0.5
        l["g_phys"] = 0.5
        l["why"] = (l.get("why") or "") + " [auto-prefill-unreviewed]"
        n += 1
json.dump(d, open(args.file, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"prefilled {n} / {len(d['lenses'])} lenses (0.5/0.5, unreviewed)")
