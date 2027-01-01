# Companion tools: the model-config audit script

This repository ships one small, dependency-free script that operationalizes the gate on a real surface —
**model configuration of local agent CLIs** (Codex CLI, Claude Code, OpenCode, DSH profiles, Hermes, cc-switch, headroom proxy logs).

- `tools/agent_config_audit.py` — 36 hard assertions, Python 3.8+ standard library only, exit code 0/1.
- `tools/test_agent_config_audit.py` — 9 fixture assertions (compliant root, violating root, UI-storage residue). Run: `python tools/test_agent_config_audit.py`.

## What it checks

| Area | Examples |
|---|---|
| DSH profiles (desktop / web / headless / superagent) | `agent-default-model` provider+model, single-model `llm-deepseek` catalog, account route disabled, `claude` route on `127.0.0.1:8787` |
| DSH watchdog | flash-only `patchValid` logic, `cordis.patch.good.yml` equals live patch |
| Other CLIs | OpenCode (`model` + `enabled_providers` + whitelist), Codex (`model`, base URL), Claude Code (model aliases), Hermes (`model.default`), cc-switch embedded codex copy |
| Runtime evidence | `opencode debug config`, `dsh --profile headless --dump-config`, 8787 proxy log `model=` counter (any model name; passthrough counted separately), desktop host port, UI storage scan |
| Hygiene | knowledge-base hash baseline (optional), generic forbidden-string scan across other channel dirs, inventory of present channels |

## Usage

```bash
python tools/agent_config_audit.py             # human-readable, appends history
python tools/agent_config_audit.py --json      # machine-readable
python tools/agent_config_audit.py --quiet     # print only on FAIL (for schedulers)
python tools/agent_config_audit.py --root DIR  # run against a fixture root (skips live checks)
python tools/agent_config_audit.py --no-history
```

State (history, streaks, trend, DECISION) is written under `%LOCALAPPDATA%\hermes\state\agent-config-audit\` on Windows or `$HOME/.local/state`-style paths via `LOCALAPPDATA`/`HOME`.
The script reads API keys only to probe the local 8787 proxy and never prints them.

## Scope and limits

- Windows-first (task scheduler / registry / notifier); the core checks are pure Python and work elsewhere, live probes degrade to "skipped".
- It verifies configuration and log evidence, not the behaviour of every UI. Untested paths are labelled "skipped" in the output.
- Point `AGENT_AUDIT_KB_DIRS` at your own knowledge-base dirs if you keep the hash baseline.
