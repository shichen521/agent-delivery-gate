# 平台规则加载实测（2026-12-30）

## 方法

- 隔离目录：系统临时目录下的空目录（防止项目内 AGENTS.md 干扰）。
- 同一提示、headless/one-shot 模式、不读文件不调工具：

> 不读文件不调工具。请回答：1) 你的全局指令有没有「全局 agent 工作规则（用户定，2026-12-30）」这个标题？有就写"有"，没有就写"没有"。2) 如果上面组件名可见，原样引用其中主链「拆问题 → 映射到行业 → 对标行业标准」这 20 个字。3) 有没有「Agent 联合工作（默认）」这一节？有就写"有"。三行以内。

## 结果矩阵

| 平台 | 入口 | 结果 | 备注 |
|---|---|---|---|
| DSH | 系统注入（Additional instructions from: `~/.dsh/AGENTS.md`） | 已确认注入 | 会话系统提示出现用户全局指令段 |
| Claude Code | `claude -p --permission-mode bypassPermissions --tools "" --output-format json --no-session-persistence --model deepseek-flash` | 内容加载 ✅ | 正确复述标题、主链 20 字；进程退出码 1 且 stderr 提示 `unrecognized_model` / auto-mode 提示（模型/入口提示问题，不影响内容加载） |
| Codex | `codex exec --ephemeral --skip-git-repo-check -m deepseek-flash --dangerously-bypass-approvals-and-sandbox "<prompt>"` | 内容加载 ✅（修环境后） | 首次报 `Missing environment variable: DEEPSEEK_API_KEY`；在调用 shell 中补齐用户级 `DEEPSEEK_API_KEY` 后通过，三行正确（usage 5561） |
| OpenCode | `opencode run --dir <tmp> --format json --model deepseek-account/deepseek-flash --agent build --pure` | 内容加载 ✅ | 正确复述 |
| Hermes Agent | `hermes -z/--oneshot <prompt>` | 内容加载 ✅ | 正确复述标题、主链、联合工作；其加载到的生效句为「本节对所有对话生效」；重测确认主链前半句一致 |
| Zed | 无 headless CLI 入口 | 仅文件证据 | 全局文件已写入并核对，未做模型加载实测 |
| Gemini CLI | `gemini -p <prompt> --approval-mode plan --skip-trust -o text` | 未加载实测 | 报未配置认证（GEMINI_API_KEY / Vertex / GCA）；全局规则文件已写入 |

## 限制

- 每个平台仅一次成功样本；不代表所有 surface（IDE、桌面端、子代理、远程会话）一致。
- Claude Code 的退出码 1 与内容加载是两个维度；内容加载证据来自其 stdout 的 JSON 结果字段。
- Hermes 的全局文件为 `%LOCALAPPDATA%/hermes/SOUL.md`（按 `hermes config path` 定位，非 `~/.hermes/SOUL.md`）。
- OpenClaw 在 2026-12-30 稍早曾写入全局规则，随后因项目迁移状态与本机 SQLite migration 阻塞被卸载移除；不列入最终矩阵。
- Gemini CLI 版本 0.74.1；安装后认证未配置，后续需配置认证再补测。
