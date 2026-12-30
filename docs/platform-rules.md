# 跨平台全局规则落点

目标：让「交付前置闸门 + Agent 联合工作（默认）」成为每个 agent 平台的全局默认指令，而不是只在某一个工作区生效。

## 最终落点（2026-12-30）

| 平台 | 全局规则文件 | 合并方式 | 状态 |
|---|---|---|---|
| DSH | `~/.dsh/AGENTS.md` | 新建 | 系统注入确认（Additional instructions from: ~/.dsh/AGENTS.md） |
| Claude Code | `~/.claude/CLAUDE.md` | 新建 | headless 内容加载 ✅ |
| Codex | `~/.codex/AGENTS.md` | 新建 | headless 内容加载 ✅（进程环境需提供 provider API key） |
| OpenCode | `~/.config/opencode/AGENTS.md` | 新建 | headless 内容加载 ✅ |
| Hermes Agent | `%LOCALAPPDATA%/hermes/SOUL.md` | 追加（保留原 667 B 原文） | headless 内容加载 ✅（`--oneshot`） |
| Zed | `%APPDATA%/Zed/AGENTS.md` | 追加（保留原 908 B commit 规则） | 已写入；仅文件证据，无 headless 入口，未实测 |
| Gemini CLI | `~/.gemini/GEMINI.md` | 新建 | 已写入；未配置 Google/Gemini 认证，未做加载实测 |

- Windows 下 `%LOCALAPPDATA%` 通常为 `C:\Users\<用户>\AppData\Local`，`%APPDATA%` 通常为 `C:\Users\<用户>\AppData\Roaming`；Unix/macOS 路径按平台习惯调整。
- 规则正文见 [`templates/global-rules-template.md`](../templates/global-rules-template.md)；各平台文件头部的生效对象句按平台微调（例如「本文件对所有 Claude Code 对话生效」）。
- 对已有文件采用「追加」，必须保留原内容并按 UTF-8（无 BOM）、LF 行尾写入；不要覆盖原文件。

## 合并注意事项

1. **项目内规则优先，但不得削弱全局闸门**：项目自己的 `AGENTS.md` / `GEMINI.md` / `CLAUDE.md` 可补充更具体约束。
2. **避免重复与膨胀**：若项目规则与全局规则重复，以全局为基线、项目只写差异；定期清理旧版本。
3. **平台长度上限**：例如 DSH 的 agent-instructions 链有 65,536 字节上限；大段内容应放进可引用文档，不硬塞进全局文件。
4. **改动前先确认平台确实读取该路径**：不同版本可能改变路径或优先级；以官方文档/实测为准。
5. **不要把批次样例写进全局规则**：全局规则只写通用判据与流程，具体样例放在案例文档中。

## 加载实测方法（2026-12-30）

在隔离空目录启动各平台 headless 一次，用同一条提示（不读文件、不调工具）：

> 不读文件不调工具。请回答：1) 你的全局指令有没有「全局 agent 工作规则（用户定，2026-12-30）」这个标题？有就写"有"，没有就写"没有"。2) 如果上面组件名可见，原样引用其中主链「拆问题 → 映射到行业 → 对标行业标准」这 20 个字。3) 有没有「Agent 联合工作（默认）」这一节？有就写"有"。三行以内。

结果矩阵见 [`evidence/rule-load-test-20261230.md`](../evidence/rule-load-test-20261230.md)。

## 已知边界

- 实测只证明「headless 单次请求时该平台加载了该全局指令文件」；不证明所有 surface（IDE 插件、桌面端、远程会话、子代理）行为完全一致。
- Zed 没有可用的 headless 入口，仅有文件与路径证据；Gemini CLI 的规则文件已写入，但本机没有配置认证，未能实测加载。
- 平台更新、路径变更、优先级变化都会影响生效情况；如发现偏差，欢迎在 Issues 中反馈。
