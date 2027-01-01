"""audit_models.py 的 fixtures 自测（G02）。
用法: python test_audit.py  → 全过 exit 0。造两个临时 root（合规 / 违规）跑巡检并断言。"""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = HERE / "agent_config_audit.py"

DESKTOP_OK = """- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: claude
    model: deepseek-flash
- id: llm-pi-ai
  config:
    providers:
      claude:
        displayName: Claude
        api: anthropic-messages
        baseURL: http://127.0.0.1:8787
        apiKeyEnv: DEEPSEEK_API_KEY
        models:
          - id: deepseek-flash
            name: V4.1 Flash
- id: llm-deepseek
  config:
    models:
      - id: deepseek-flash
        name: DeepSeek-V4.1-Flash
- id: llm-deepseek-account
  disabled: true
"""
HEADLESS_OK = """- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: deepseek-official
    model: deepseek-flash
- id: llm-deepseek
  config:
    models:
      - id: deepseek-flash
        name: DeepSeek-V4.1-Flash
- id: llm-deepseek-account
  disabled: true
"""
OPENCODE_OK = json.dumps({"model": "deepseek/deepseek-flash", "enabled_providers": ["deepseek"],
                          "disabled_providers": ["opencode"],
                          "provider": {"deepseek": {"whitelist": ["deepseek-flash"]}}})
CODEX_OK = 'model = "deepseek-flash"\nmodel_provider = "custom"\n[model_providers.custom]\nbase_url = "http://127.0.0.1:8787"\n'
CLAUDE_OK = json.dumps({"env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:8787", "ANTHROPIC_MODEL": "deepseek-flash"}})


def build(root, desktop=DESKTOP_OK, headless=HEADLESS_OK, opencode=OPENCODE_OK, codex=CODEX_OK, claude=CLAUDE_OK):
    P = Path(root)
    for prof, txt in [("desktop", desktop), ("web", desktop), ("headless", headless), ("superagent", headless)]:
        d = P / ".dsh" / "profiles" / prof
        d.mkdir(parents=True, exist_ok=True)
        (d / "cordis.patch.yml").write_text(txt, encoding="utf-8")
    (P / ".dsh" / "storages").mkdir(parents=True, exist_ok=True)
    (P / ".dsh" / "storages" / "state.json").write_text('{"selected":"deepseek-flash"}', encoding="utf-8")
    (P / ".config" / "opencode").mkdir(parents=True, exist_ok=True)
    (P / ".config" / "opencode" / "opencode.jsonc").write_text(opencode, encoding="utf-8")
    (P / ".codex").mkdir(parents=True, exist_ok=True)
    (P / ".codex" / "config.toml").write_text(codex, encoding="utf-8")
    (P / ".claude").mkdir(parents=True, exist_ok=True)
    (P / ".claude" / "settings.json").write_text(claude, encoding="utf-8")


def run(root):
    r = subprocess.run([sys.executable, str(AUDIT), "--root", str(root), "--json", "--no-history", "--no-notify"],
                       capture_output=True, text=True, timeout=120)
    return r.returncode, json.loads(r.stdout)

fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" :: {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)

tmp = Path(tempfile.mkdtemp(prefix="audit-fixture-"))
try:
    ok = tmp / "ok"; build(ok)
    rc, res = run(ok)
    check("fixture 合规: hard_fail=0", res["summary"]["fail"] == 0, [f["check"] for f in res["results"] if not f["ok"] and f["hard"]])
    check("fixture 合规: 覆盖 dsh 关键断言", all(
        any(x["check"].startswith(k) for x in res["results"])
        for k in ["dsh.desktop: 默认", "dsh.headless: 默认", "dsh.desktop: claude 路由", "opencode: model="]))

    bad = tmp / "bad"
    DESKTOP_BAD = """- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: deepseek-account
    model: deepseek-v4-pro
- id: llm-deepseek
  config:
    models:
      - id: deepseek-flash
      - id: deepseek-v4-pro
- id: llm-deepseek-account
  config:
    retryPolicy:
      maxRetries: 8
"""
    build(bad,
          desktop=DESKTOP_BAD,
          opencode=json.dumps({"model": "deepseek/deepseek-v4-pro", "policies": [{"action": "provider.use", "resource": "*", "effect": "deny"}]}),
          codex=CODEX_OK.replace("deepseek-flash", "deepseek-v4-pro"))
    rc, res = run(bad)
    badlist = [x["check"] for x in res["results"] if not x["ok"] and x["hard"]]
    check("fixture 违规: hard_fail>0", res["summary"]["fail"] > 0, res["summary"])
    check("fixture 违规: 抓到 desktop 默认模型", any("dsh.desktop: 默认" in x for x in badlist), badlist)
    check("fixture 违规: 抓到 desktop 账号路由未停", any("dsh.desktop: llm-deepseek-account 停用" in x for x in badlist), badlist)
    check("fixture 违规: 抓到 opencode 默认模型", any("opencode: model=" in x for x in badlist), badlist)
    check("fixture 违规: 抓到 opencode provider 未限", any("opencode: 只启用 deepseek provider" in x for x in badlist), badlist)
    check("fixture 违规: 抓到 codex 模型", any("codex: model=" in x for x in badlist), badlist)

    cap = tmp / "ui"
    build(cap)
    (cap / ".dsh" / "storages" / "ui-model.json").write_text('{"agent.defaultModel":"deepseek-v4-pro"}', encoding="utf-8")
    rc, res = run(cap)
    check("fixture UI 存储抓到 v4-pro", any("UI 存储" in x["check"] and not x["ok"] for x in res["results"]))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print("\nTEST RESULT:", "ALL PASS" if not fails else "FAILED: " + ", ".join(fails))
sys.exit(1 if fails else 0)
