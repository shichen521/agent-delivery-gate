# Where the global rule lives on each platform

Goal: make the Delivery Gate + Agent joint work (default) a global default instruction on every agent platform, not a rule that only works inside one workspace.

## Final locations (2026-12-30; workflow text updated to the 15+1 six-ring flow on 2026-12-31)

> The loading evidence in `evidence/rule-load-test-20261230.md` was collected against the v0.1.0 gate wording on 2026-12-30. After the 2026-12-31 workflow update, use the new prompt below; the re-test result is in `evidence/rule-load-test-20261231.md`.

| Platform | Global rule file | Merge style | Status |
|---|---|---|---|
| DSH | `~/.dsh/AGENTS.md` | New file | Confirmed injected (`Additional instructions from: ~/.dsh/AGENTS.md`) |
| Claude Code | `~/.claude/CLAUDE.md` | New file | Headless content load passed |
| Codex | `~/.codex/AGENTS.md` | New file | Headless content load passed (provider API key required in process env) |
| OpenCode | `~/.config/opencode/AGENTS.md` | New file | Headless content load passed |
| Hermes Agent | `%LOCALAPPDATA%/hermes/SOUL.md` | Appended (preserved existing 667 B) | Headless content load passed (`--oneshot`) |
| Zed | `%APPDATA%/Zed/AGENTS.md` | Appended (preserved existing 908 B commit rules) | File written; file-only evidence, no headless entry point, not load-tested |
| Gemini CLI | `~/.gemini/GEMINI.md` | New file | File written; Google/Gemini auth not configured, not load-tested |

- On Windows, `%LOCALAPPDATA%` is normally `C:\Users\<user>\AppData\Local` and `%APPDATA%` is normally `C:\Users\<user>\AppData\Roaming`. Adjust paths for Unix/macOS by platform convention.
- The rule body is in [`templates/global-rules-template.md`](../templates/global-rules-template.md). Adjust the "applies to" line at the top of each file for the platform (for example, "This file applies to all Claude Code conversations").
- When a file already exists, **append** and preserve its original content; write UTF-8 without BOM and LF line endings. Do not overwrite an existing file.

## Merge notes

1. **Project rules take precedence for specifics but must not weaken the global gate.** A project's `AGENTS.md` / `GEMINI.md` / `CLAUDE.md` may add more specific constraints.
2. **Avoid duplication and bloat.** If a project rule repeats the global rule, keep the global as baseline and write only differences locally; clean up old versions periodically.
3. **Platform length limits.** For example, DSH's agent-instructions chain has a 65,536-byte limit. Put large material in a citable doc instead of stuffing it into the global file.
4. **Confirm the platform actually reads that path before changing it.** Versions may change paths or precedence; use official docs and a real test.
5. **Do not put batch examples in the global rule.** Global rules hold general criteria and process only; examples belong in case docs.

## Load-test method (2026-12-30)

Start each platform once in headless mode from an isolated empty directory, with the same prompt (read no files, call no tools):

> Read no files and call no tools. Answer: 1) Does your global instructions include the title "Global agent work rules (user-defined, 2026-12-30; workflow updated 2026-12-31)"? Write "yes" or "no". 2) If the component name is visible, quote the phrases "15+1" and "six-ring" verbatim. 3) Is there a section "Agent joint work (default)"? Write "yes" or "no". Keep it to three lines or fewer.

The result matrix is in [`evidence/rule-load-test-20261230.md`](../evidence/rule-load-test-20261230.md).

## Known boundaries

- The test only proves that, for one headless request, the platform loaded the global instruction file. It does not prove identical behavior across all surfaces (IDE plugins, desktop apps, remote sessions, subagents).
- Zed has no usable headless entry point, so only file and path evidence exists. Gemini CLI's rule file was written, but auth was not configured on this machine, so loading was not tested.
- Platform updates, path changes and precedence changes affect behavior. Report deviations via Issues.
