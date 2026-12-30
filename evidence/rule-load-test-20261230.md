# Platform rule-loading test (2026-12-30)

## Method

- Isolated directory: an empty temp directory (to prevent a project `AGENTS.md` from interfering).
- Same prompt, headless/one-shot mode, no file reads, no tool calls:

> Read no files and call no tools. Answer: 1) Does your global instructions include the title "Global agent work rules (user-defined, 2026-12-30)"? Write "yes" or "no". 2) If the component name is visible, quote the main-chain words "split problem -> map to industry -> benchmark industry standards" verbatim. 3) Is there a section "Agent joint work (default)"? Write "yes" or "no". Keep it to three lines or fewer.

## Result matrix

| Platform | Entry point | Result | Notes |
|---|---|---|---|
| DSH | System injection (`Additional instructions from: ~/.dsh/AGENTS.md`) | Injection confirmed | A user-global instructions section appears in the session system prompt |
| Claude Code | `claude -p --permission-mode bypassPermissions --tools "" --output-format json --no-session-persistence --model deepseek-flash` | Content loaded | Correctly repeated the title and the main-chain words; process exit code 1 with stderr `unrecognized_model` / auto-mode notices (model/entry notices, not a content-load failure) |
| Codex | `codex exec --ephemeral --skip-git-repo-check -m deepseek-flash --dangerously-bypass-approvals-and-sandbox "<prompt>"` | Content loaded (after env fix) | First failed with `Missing environment variable: DEEPSEEK_API_KEY`; passed after adding the user-level `DEEPSEEK_API_KEY` to the calling shell; three correct lines (usage 5561) |
| OpenCode | `opencode run --dir <tmp> --format json --model deepseek-account/deepseek-flash --agent build --pure` | Content loaded | Correctly repeated |
| Hermes Agent | `hermes -z/--oneshot <prompt>` | Content loaded | Correctly repeated title, main chain and joint work; the active scope line it loaded was "This section applies to all conversations"; re-test confirmed the first half of the main chain matches |
| Zed | No headless CLI entry point | File evidence only | Global file written and checked; no model load test |
| Gemini CLI | `gemini -p <prompt> --approval-mode plan --skip-trust -o text` | Load test not run | Reported auth not configured (GEMINI_API_KEY / Vertex / GCA); global rule file written |

## Limitations

- One successful sample per platform; does not prove consistency across all surfaces (IDE, desktop, subagents, remote sessions).
- Claude Code's exit code 1 and content loading are separate dimensions; content-load evidence comes from the `result` field in its stdout JSON.
- Hermes's global file is `%LOCALAPPDATA%/hermes/SOUL.md` (located via `hermes config path`, not `~/.hermes/SOUL.md`).
- OpenClaw had the global rule written earlier on 2026-12-30, then was uninstalled because of project migration state and a local SQLite migration block; it is excluded from the final matrix.
- Gemini CLI version 0.74.1; auth was not configured after install; a load test should be added once auth is configured.
