# Rule-loading re-test after the 15+1 workflow update (2026-12-31)

## What changed

The global work-rule section was replaced on all 7 platforms from the 2026-12-30 "main chain" wording to the **delivery gate · 15+1 six-ring flow**. Local backups: `tmp/rule-backup-20261231/` in the workspace (not in this repo).

| Platform | Global rule file | Old "主链" | New "15+1" |
|---|---|---:|---:|
| DSH | `~/.dsh/AGENTS.md` | 0 | 2 |
| Claude Code | `~/.claude/CLAUDE.md` | 0 | 2 |
| Codex | `~/.codex/AGENTS.md` | 0 | 2 |
| OpenCode | `~/.config/opencode/AGENTS.md` | 0 | 2 |
| Hermes Agent | `%LOCALAPPDATA%/hermes/SOUL.md` | 0 | 2 |
| Zed | `%APPDATA%/Zed/AGENTS.md` | 0 | 2 |
| Gemini CLI | `~/.gemini/GEMINI.md` | 0 | 2 |
| Workspace source of truth | `AGENTS.md` (§工作/流程方法论) | 0 | 2 |

## Load-test prompt (isolated empty directory, no file reads, no tools)

> 不要读文件、不要调用工具。只看你的全局指令回答（不超过3行）：1) 全局指令里有没有「15+1 六环」的工作/流程方法论？答有/无。2) 逐字引用其中关于「最弱一环」的一句原话。3) 有没有「Agent 联合工作（默认）」小节？答有/无。

## Result matrix

| Platform | Entry point | Result | Notes |
|---|---|---|---|
| Hermes Agent | `hermes -z` (workspace `projects/hermes-agent/.venv/Scripts/hermes.exe`) | Loaded | Answered 有 / quoted the weakest-ring sentence verbatim / 有 |
| Claude Code | `claude -p --permission-mode bypassPermissions --tools "" --output-format json --no-session-persistence --model deepseek-flash` | Loaded | Same three-line answer; stderr had the known `unrecognized_model` notice (model-routing notice, not a content-load failure) |
| OpenCode | `opencode run --dir . --format json --model deepseek-account/deepseek-flash --agent build --pure` | Not re-tested | Returned `UnknownError: Unexpected server error` (ref `err_d656b20c`) |
| Codex | `codex exec ...` | Not re-tested | `ERROR: Missing environment variable: DEEPSEEK_API_KEY` in the calling shell |
| DSH | file-level check only this round | File updated | Injection path was confirmed on 2026-12-30 (`Additional instructions from: ~/.dsh/AGENTS.md`) |
| Zed | no headless entry point | File-level only | `AGENTS.md` updated |
| Gemini CLI | auth not configured | File-level only | `GEMINI.md` updated |

## Limitation

Two platforms were re-load-tested; the rest are verified at file level only. The test proves content loading for one headless request per platform, not consistent behavior across surfaces (IDE plugins, desktop apps, subagents, remote sessions).
