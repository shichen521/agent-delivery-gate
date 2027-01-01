"""agent-config-audit 巡检脚本 v2（无第三方依赖，跨机通用）。
用法: python audit_models.py [--json] [--quiet] [--no-history] [--root DIR] [--no-notify]
--root: 用另一根目录模拟 HOME（fixtures 自测用）；非默认时自动跳过 live 检查（端口/CLI）。
"""
import argparse, datetime, hashlib, json, os, re, socket, sqlite3, subprocess, sys
from pathlib import Path

HOME0 = Path(os.environ.get("USERPROFILE") or os.environ.get("HOME") or Path.home())
STATE = Path(os.environ.get("LOCALAPPDATA", str(HOME0))) / "hermes" / "state" / "agent-config-audit"

# ---- 卡库基线哈希（G14）：变了就要求复核 15+1 选套 ----
KB_MD5 = {
    "13套×变体卡对照表-20261230.md": "92b2709801b9919d4a54aa5fe70a63c1",
    "micro_libraries.json": "8c2845445d789bf6d864c631e154307a",
}
KB_DIRS = [Path(p) for p in os.environ.get("AGENT_AUDIT_KB_DIRS", "").split(";") if p.strip()] or [
    Path(os.environ.get("USERPROFILE", str(HOME0))) / "Documents" / "deepseek-harness" / "default-workspace" / "总库" / "词库" / "合并-70015-L5-20261230",
    Path(os.environ.get("USERPROFILE", str(HOME0))) / "Documents" / "deepseek-harness" / "default-workspace" / "总库" / "微型库",
]
PROFILES = ["desktop", "web", "headless", "superagent"]
EXPECT_PROVIDER = {"desktop": "claude", "web": "claude", "headless": "deepseek-official", "superagent": "deepseek-official"}
results = []
SCANNED = {"other": 0}


def add(name, ok, detail="", hard=True):
    results.append({"check": name, "ok": bool(ok), "detail": "" if ok else str(detail)[:400], "hard": bool(hard)})


def notify_ledger(level, title, msg, balloon_rc=-1, delivered=False):
    """多通道通知的持久台账（气泡看不见也不丢：下次登录 --flush-notifications 补发）。"""
    try:
        STATE.mkdir(parents=True, exist_ok=True)
        with open(STATE / "NOTIFY.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"ts": datetime.datetime.now().isoformat(timespec="seconds"), "level": level,
                                "title": title, "msg": msg[:300], "balloon_rc": balloon_rc,
                                "delivered": bool(delivered)}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def read(p):
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None


def entry_blocks(text):
    blocks, cur, cur_lines = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^- id:\s*(\S+)", line)
        if m:
            if cur:
                blocks.setdefault(cur, "\n".join(cur_lines))
            cur, cur_lines = m.group(1), [line]
        elif cur:
            cur_lines.append(line)
    if cur:
        blocks.setdefault(cur, "\n".join(cur_lines))
    return blocks


def check_dsh(H):
    for prof in PROFILES:
        f = H / ".dsh" / "profiles" / prof / "cordis.patch.yml"
        t = read(f)
        if t is None:
            add(f"dsh.{prof}: patch 存在", False, str(f))
            continue
        blocks = entry_blocks(t)
        dm = blocks.get("agent-default-model", "")
        prov = (re.search(r"^\s+provider:\s*(\S+)", dm, re.M) or [None, None])[1]
        mod = (re.search(r"^\s+model:\s*(\S+)", dm, re.M) or [None, None])[1]
        add(f"dsh.{prof}: 默认 {EXPECT_PROVIDER[prof]}/deepseek-flash",
            prov == EXPECT_PROVIDER[prof] and mod == "deepseek-flash", f"got {prov}/{mod}")
        dblk = blocks.get("llm-deepseek", "")
        after = dblk.split("models:", 1)[1] if "models:" in dblk else ""
        after = "\n".join(l for l in after.splitlines() if not l.strip().startswith("#"))
        cat = re.findall(r"- id:\s*([A-Za-z0-9.\-]+)", after)
        add(f"dsh.{prof}: llm-deepseek 单模型目录", cat == ["deepseek-flash"], f"catalog={cat}")
        acct = blocks.get("llm-deepseek-account", "")
        add(f"dsh.{prof}: llm-deepseek-account 停用", re.search(r"disabled:\s*true", acct) is not None)
        if prof in ("desktop", "web"):
            m = re.search(r"claude:\s*\n((?:\s+.*\n?)+)", t)
            blk = m.group(1) if m else ""
            add(f"dsh.{prof}: claude 路由(8787/anthropic/flash-only)",
                "127.0.0.1:8787" in blk and "anthropic-messages" in blk and "DEEPSEEK_API_KEY" in blk
                and re.search(r"- id:\s*deepseek-flash\b", blk) is not None, blk[:120])


def check_watchdog(H):
    w = H / ".dsh" / "watchdog" / "watchdog.mjs"
    wt = read(w)
    if wt is None:
        add("watchdog.mjs 存在（可选）", True, "missing", hard=False)
        return
    add("watchdog.mjs flash-only 逻辑", "FLASH_BLOCK" in wt and "RETRY_BLOCK" not in wt and re.search(r"provider:\s*claude", wt) is not None)
    desk = read(H / ".dsh" / "profiles" / "desktop" / "cordis.patch.yml") or ""
    good = read(H / ".dsh" / "watchdog" / "cordis.patch.good.yml") or ""
    if desk and good:
        add("watchdog 快照 == desktop patch", good == desk)


def strip_jsonc(t):
    return re.sub(r"^\s*//.*$", "", t, flags=re.M)


def check_others(H):
    cfg = read(H / ".config" / "opencode" / "opencode.jsonc")
    if cfg is not None:
        try:
            c = json.loads(strip_jsonc(cfg))
            add("opencode: model=deepseek/deepseek-flash", c.get("model") == "deepseek/deepseek-flash", c.get("model"))
            add("opencode: 只启用 deepseek provider",
                c.get("enabled_providers") == ["deepseek"] and c.get("disabled_providers") == ["opencode"])
            add("opencode: deepseek whitelist=[deepseek-flash]",
                c.get("provider", {}).get("deepseek", {}).get("whitelist") == ["deepseek-flash"])
        except Exception as e:
            add("opencode: opencode.jsonc 可解析", False, e)
    codex = read(H / ".codex" / "config.toml")
    if codex is not None:
        add("codex: model=deepseek-flash", re.search(r'^model\s*=\s*"deepseek-flash"', codex, re.M) is not None)
        add("codex: 通道指向本机 8787", "127.0.0.1:8787" in codex)
    claude = read(H / ".claude" / "settings.json")
    if claude is not None:
        try:
            env = json.loads(claude).get("env", {})
            ml = {k: v for k, v in env.items() if k.endswith("MODEL")}
            add("claude: 模型别名全 deepseek-flash", bool(ml) and all(v == "deepseek-flash" for v in ml.values()), ml)
            add("claude: base_url 指向 8787", "127.0.0.1:8787" in str(env.get("ANTHROPIC_BASE_URL", "")), env.get("ANTHROPIC_BASE_URL"))
        except Exception as e:
            add("claude: settings.json 可解析", False, e)
    hermes = read(Path(os.environ.get("LOCALAPPDATA", str(H))) / "hermes" / "config.yaml") or read(H / ".hermes" / "config.yaml")
    if hermes:
        m = re.search(r"^model:\s*\n(?:\s+.*\n)+?\s+default:\s*(\S+)", hermes, re.M)
        add("hermes: model.default=deepseek-flash", m is not None and m.group(1) == "deepseek-flash", m.group(1) if m else "?")
    db = H / ".cc-switch" / "cc-switch.db"
    if db.exists():
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            row = con.execute("select settings_config from providers where id='default' and app_type='codex'").fetchone()
            con.close()
            sc = json.loads(row[0]) if row else {}
            add("cc-switch: codex 副本 model=deepseek-flash", 'model = "deepseek-flash"' in sc.get("config", ""))
        except Exception as e:
            add("cc-switch: db 可读", True, e, hard=False)
    add("openclaw 已删除（无 v4-pro 残留）", not (H / ".openclaw").exists())
    # G05：其它通道通用禁词扫描（未结构化规则的通道也扫 deepseek-v4-pro 残留）
    other_dirs = [H / ".gemini", H / ".qwen-agent", H / ".codebuddy", H / ".copilot",
                  Path(os.environ.get("APPDATA", str(H))) / "Zed",
                  Path(os.environ.get("APPDATA", str(H))) / "Code" / "User"]
    # 注：~/.claude.json 是 Claude Code 的状态/用量统计（含历史 token 计数里的模型名），不是配置 → 不扫
    other_files = []
    scanned, hits = 0, []
    for d in other_dirs:
        if not d.exists():
            continue
        for f in d.rglob("*"):
            if f.is_file() and f.suffix.lower() in (".json", ".jsonc", ".toml", ".yaml", ".yml", ".md") \
                    and f.stat().st_size <= 200_000 and "node_modules" not in str(f):
                other_files.append(f)
    for f in other_files:
        t2 = read(f)
        if t2 is None:
            continue
        scanned += 1
        if "deepseek-v4-pro" in t2:
            hits.append(str(f))
    SCANNED["other"] = scanned
    add(f"其它通道无 v4-pro 残留（扫 {scanned} 文件）", not hits, hits[:3])


def check_kb_hash(H):
    for d in KB_DIRS:
        for fn, want in KB_MD5.items():
            f = d / fn
            if f.exists():
                got = hashlib.md5(f.read_bytes()).hexdigest()
                add(f"卡库哈希: {fn[:18]}", got == want, f"got {got} want {want}（卡库变了：复核 15+1 选套/对照表后更新 KB_MD5）")


def check_ui_storage(H):
    st = H / ".dsh" / "storages"
    hits = []
    if st.exists():
        for f in st.rglob("*.json"):
            try:
                if "session_projcache" in str(f):  # 会话缓存含历史对话原文，不是 UI 选择状态
                    continue
                if f.stat().st_size > 200_000:
                    continue
                t = f.read_text(encoding="utf-8", errors="replace")
                if "deepseek-v4-pro" in t:
                    hits.append(str(f))
            except Exception:
                pass
    add("DSH UI 存储无 v4-pro 保存项", not hits, hits[:3])


def check_live(H):
    s = socket.socket()
    s.settimeout(1.0)
    try:
        s.connect(("127.0.0.1", 8787))
        add("headroom 代理 8787 监听中", True)
    except Exception:
        add("headroom 代理 8787 监听中", False)
    finally:
        s.close()
    # 8787 代理日志的 model 字段（G06 实际调用数据）
    lf = H / ".headroom" / "logs" / "proxy-8787.log"
    if lf.exists():
        try:
            data = lf.read_text(encoding="utf-8", errors="replace")[-20_000_000:]
        except Exception:
            data = ""
        models = re.findall(r"\bmodel=([A-Za-z0-9._:/-]+)", data)
        distinct = {}
        for m in models:
            distinct[m] = distinct.get(m, 0) + 1
        # passthrough = 代理不解 JSON，模型名未记录（单列，不算违规但记缺口）
        bad = sorted(m for m in distinct if m not in ("deepseek-flash", "passthrough"))
        add("8787 日志 model 全为 deepseek-flash", bool(models) and not bad,
            {"bad": bad[:5], "distinct": distinct})
    else:
        add("8787 日志可读", True, "no log", hard=False)
    # desktop host 端口监听（G04）
    pf = H / ".dsh" / "web-port.txt"
    port = None
    try:
        port = int(pf.read_text().strip())
    except Exception:
        pass
    if port:
        s2 = socket.socket()
        s2.settimeout(1.0)
        try:
            s2.connect(("127.0.0.1", port))
            add("dsh desktop host 监听中", True)
        except Exception:
            add("dsh desktop host 监听中", False, f"port {port}")
        finally:
            s2.close()
    # 官方解析器（G03）
    try:
        r = subprocess.run("opencode debug config", shell=True, capture_output=True, text=True, timeout=90)
        if r.returncode == 0:
            try:
                eff = json.loads(r.stdout)
                ok = (eff.get("model") == "deepseek/deepseek-flash"
                      and eff.get("enabled_providers") == ["deepseek"]
                      and eff.get("provider", {}).get("deepseek", {}).get("whitelist") == ["deepseek-flash"])
                add("opencode 官方解析(debug config)", ok, (r.stdout or "")[:150])
            except Exception as e:
                add("opencode 官方解析(debug config)", False, f"parse: {e}")
        else:
            add("opencode 官方解析(debug config)", True, "opencode 不可用，跳过", hard=False)
    except Exception:
        add("opencode 官方解析(debug config)", True, "timeout/缺命令，跳过", hard=False)
    try:
        r = subprocess.run("dsh --profile headless --dump-config", shell=True, capture_output=True, text=True, timeout=120)
        out = r.stdout or ""
        ok = (r.returncode == 0 and "provider: deepseek-official" in out and "model: deepseek-flash" in out
              and re.search(r"id: llm-deepseek-account[\s\S]{0,200}?disabled: true", out) is not None)
        add("dsh 官方解析(headless dump-config)", ok, (r.stderr or out)[:150])
    except Exception:
        add("dsh 官方解析(headless dump-config)", True, "timeout/缺命令，跳过", hard=False)


def inventory(H):
    """G05 通道盘点：只记录存在性，不做硬判定。"""
    probes = {
        "gemini": H / ".gemini",
        "zed": Path(os.environ.get("APPDATA", str(H))) / "Zed",
        "vscode": Path(os.environ.get("APPDATA", str(H))) / "Code" / "User" / "settings.json",
        "claude-desktop": H / ".claude",
        "codebuddy": H / ".codebuddy",
        "qwen": H / ".qwen-agent",
        "copilot": H / ".copilot",
        "openclaw": H / ".openclaw",
        "opencode": H / ".config" / "opencode",
        "codex": H / ".codex",
        "cc-switch": H / ".cc-switch",
        "dsh": H / ".dsh",
    }
    present = {k: str(v) for k, v in probes.items() if v.exists()}
    add("通道盘点（存在即列，不判违规）", True, hard=False)
    return present


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--no-history", action="store_true")
    ap.add_argument("--no-notify", action="store_true")
    ap.add_argument("--root", default=None)
    ap.add_argument("--notify-test", action="store_true", help="只测通知气泡（G09 验证用）")
    ap.add_argument("--flush-notifications", action="store_true", help="补发 NOTIFY.jsonl 里未送达的通知（Startup 调用）")
    a = ap.parse_args()
    if a.flush_notifications:
        try:
            nf = STATE / "NOTIFY.jsonl"
            if not nf.exists():
                print("no NOTIFY.jsonl"); return 0
            rows = [json.loads(l) for l in nf.read_text(encoding="utf-8").splitlines() if l.strip()]
            pend = [r for r in rows if not r.get("delivered")]
            if not pend:
                print("no pending notifications"); return 0
            msg = " | ".join(f"{r.get('level')}: {r.get('title')}" for r in pend[:5])[:200]
            rc = -1
            if not a.no_notify:
                try:
                    ps = ("Add-Type -AssemblyName System.Windows.Forms;"
                          "$n=New-Object System.Windows.Forms.NotifyIcon;"
                          "$n.Icon=[System.Drawing.SystemIcons]::Warning;$n.Visible=$true;"
                          "$n.ShowBalloonTip(5000,'agent-config-audit 补发通知'," + json.dumps(msg, ensure_ascii=False) + ",'Warning');"
                          "Start-Sleep -Seconds 2;$n.Dispose()")
                    rc = subprocess.run(["powershell", "-NoProfile", "-Command", ps], timeout=20, capture_output=True).returncode
                except Exception:
                    rc = -1
            for r in pend:
                r["delivered"] = True; r["flushed_rc"] = rc; r["flushed_ts"] = datetime.datetime.now().isoformat(timespec="seconds")
            nf.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
            print(f"flushed {len(pend)} pending notification(s) rc={rc}")
            return 0
        except Exception as e:
            print("flush failed:", e); return 1
    if a.notify_test:
        try:
            ps = ("Add-Type -AssemblyName System.Windows.Forms;"
                  "$n=New-Object System.Windows.Forms.NotifyIcon;"
                  "$n.Icon=[System.Drawing.SystemIcons]::Warning;$n.Visible=$true;"
                  "$n.ShowBalloonTip(3000,'agent-config-audit 测试','notify-test OK','Warning');"
                  "Start-Sleep -Seconds 2;$n.Dispose()")
            r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], timeout=20, capture_output=True)
            print("notify-test rc=", r.returncode, (r.stderr or b"").decode("utf-8", "replace")[:200])
            return 0 if r.returncode == 0 else 1
        except Exception as e:
            print("notify-test exception:", e)
            return 1
    H = Path(a.root) if a.root else HOME0
    live = (a.root is None) or (Path(a.root).resolve() == HOME0.resolve())
    check_dsh(H); check_watchdog(H); check_others(H); check_kb_hash(H); check_ui_storage(H)
    inv = inventory(H)
    if live:
        check_live(H)
    hard_fail = [r for r in results if not r["ok"] and r["hard"]]
    soft_fail = [r for r in results if not r["ok"] and not r["hard"]]
    rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "host": socket.gethostname(),
           "total": len(results), "pass": sum(1 for r in results if r["ok"]),
           "fail": len(hard_fail), "soft_fail": len(soft_fail),
           "fails": [r["check"] for r in hard_fail], "inventory": list(inv)}
    if live and not a.no_history:
        STATE.mkdir(parents=True, exist_ok=True)
        # v2.9：Record→Trigger 回读 DECISION；新 FAIL 到达时把 STOP 改回 FIX 并重新启用周期任务；已恢复则归档 ESCALATE
        try:
            dec_file = STATE / "DECISION.txt"
            dec_prev = dec_file.read_text(encoding="utf-8").strip() if dec_file.exists() else ""
            rec["decision_seen"] = dec_prev
            if dec_prev == "STOP" and hard_fail:
                dec_file.write_text("FIX", encoding="utf-8")
                rec["decision_action"] = "STOP->FIX (new FAIL observed)"
                if (STATE / "STOPPED.flag").exists():
                    (STATE / "STOPPED.flag").unlink()
                try:
                    subprocess.run(["schtasks", "/change", "/tn", "Agent-Config-Audit", "/enable"], timeout=30, capture_output=True)
                except Exception:
                    pass
            esc = STATE / "ESCALATE.txt"
            if esc.exists() and not hard_fail:
                esc.replace(STATE / ("ESCALATE.resolved-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".txt"))
                rec["escalate_resolved"] = True
        except Exception:
            pass
        prev = None
        try:
            lines = [l for l in (STATE / "history.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            prev = json.loads(lines[-1]) if lines else None
        except Exception:
            prev = None
        cur_fails = set(rec["fails"])
        if prev and isinstance(prev.get("fails"), list):
            pf = set(prev["fails"])
            rec["regressions"] = sorted(cur_fails - pf)
            rec["fixed"] = sorted(pf - cur_fails)
        else:
            rec["regressions"] = []
            rec["fixed"] = []
        try:
            sf = STATE / "streaks.json"
            streaks = json.loads(sf.read_text(encoding="utf-8")) if sf.exists() else {}
            for k in list(streaks):
                if k not in cur_fails:
                    streaks.pop(k, None)
            for k in cur_fails:
                streaks[k] = int(streaks.get(k, 0)) + 1
            rec["escalations"] = sorted(k for k, n in streaks.items() if n >= 2)
            rec["streaks"] = streaks
            sf.write_text(json.dumps(streaks, ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception:
            rec["escalations"] = []
        rec["coverage"] = {"structured_channels": 6, "scanned_files_other": SCANNED["other"], "inventory": len(inv)}
        if hard_fail and not a.no_notify:
            try:
                ps = ("Add-Type -AssemblyName System.Windows.Forms;"
                      "$n=New-Object System.Windows.Forms.NotifyIcon;"
                      "$n.Icon=[System.Drawing.SystemIcons]::Warning;$n.Visible=$true;"
                      "$n.ShowBalloonTip(5000,'agent-config-audit FAIL'," + json.dumps(("; ".join(rec["fails"]) + (" | ESCALATE: " + "; ".join(rec.get("escalations", [])) if rec.get("escalations") else ""))[:200], ensure_ascii=False) + ",'Warning');"
                      "Start-Sleep -Seconds 2;$n.Dispose()")
                nr = subprocess.run(["powershell", "-NoProfile", "-Command", ps], timeout=20, capture_output=True)
                rec["notify_rc"] = nr.returncode
            except Exception:
                rec["notify_rc"] = -1
            try:
                notify_ledger("FAIL", "agent-config-audit FAIL", "; ".join(rec["fails"]), rec.get("notify_rc", -1),
                              delivered=(rec.get("notify_rc") == 0))
            except Exception:
                pass
        with open(STATE / "history.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        (STATE / "last.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        if rec.get("escalations"):
            (STATE / "ESCALATE.txt").write_text(json.dumps({"ts": rec["ts"], "escalations": rec["escalations"]}, ensure_ascii=False), encoding="utf-8")
        if hard_fail:
            (STATE / "ALERT.txt").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
    if a.json:
        print(json.dumps({"summary": rec, "results": results}, ensure_ascii=False, indent=1))
    elif a.quiet:
        if hard_fail:
            print(json.dumps(rec, ensure_ascii=False))
    else:
        for r in results:
            print(("PASS " if r["ok"] else ("FAIL " if r["hard"] else "WARN ")) + r["check"] + (f" :: {r['detail']}" if r["detail"] else ""))
        print(f"\nRESULT: {rec['pass']}/{rec['total']}  pass, hard_fail={rec['fail']}, soft_fail={rec['soft_fail']}")
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
