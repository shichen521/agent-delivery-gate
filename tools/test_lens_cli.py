# -*- coding: utf-8 -*-
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.join(HERE, "lens_cli.py")
doc = {"weights": {"core": 0.6, "phys": 0.4}, "lenses": [
    {"lens": "A", "g_core_post": 0.0, "g_phys_post": 0.0},
    {"lens": "B", "g_core_post": 0.5, "g_phys_post": 0.5},
]}
ok = 0; fail = 0
def chk(n, c):
    global ok, fail
    if c: ok += 1; print("PASS", n)
    else: fail += 1; print("FAIL", n)
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "lenses.json"); json.dump(doc, open(f, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, CLI, "list", "--file", f], capture_output=True, text=True)
    chk("list returns 2 lines", r.returncode == 0 and len(r.stdout.strip().splitlines()) == 2)
    r = subprocess.run([sys.executable, CLI, "show", "--file", f, "--lens", "A"], capture_output=True, text=True)
    chk("show A S=10", r.returncode == 0 and json.loads(r.stdout)["S"] == 10.0)
    r = subprocess.run([sys.executable, CLI, "set", "--file", f, "--lens", "B", "--g-core", "0.1", "--g-phys", "0.1", "--why", "t"], capture_output=True, text=True)
    chk("set B", r.returncode == 0 and json.loads(r.stdout)["S"] == round(10 * __import__("math").exp(-0.1), 2))
    r = subprocess.run([sys.executable, CLI, "set", "--file", f, "--lens", "B", "--g-core", "2", "--g-phys", "0"], capture_output=True, text=True)
    chk("reject out-of-range", r.returncode == 1)
    r = subprocess.run([sys.executable, CLI, "show", "--file", f, "--lens", "Z"], capture_output=True, text=True)
    chk("reject unknown", r.returncode == 1)
    got = json.load(open(f, encoding="utf-8"))
    chk("persisted", got["lenses"][1]["g_core_post"] == 0.1)
print("TEST RESULT:", "ALL PASS" if fail == 0 else "%d FAIL" % fail, "(%d/%d)" % (ok, ok + fail))
sys.exit(0 if fail == 0 else 1)
