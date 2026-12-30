# 交付前置闸门 · Delivery Gate

> 先过闸门再动手：把「拆问题 → 映射到行业 → 对标标准/头部/论文 → 套收益曲线与组合架构 → grill → 动手 → Record 环」固化为跨平台 agent 默认规则。
>
> **English:** A practical, cross-agent "delivery gate" workflow: define deliverables and acceptance criteria, grill the plan before acting, then execute and run a Record loop (record outputs, review deviations, upgrade criteria, stop at the plateau). This repository packages an experiment from 2026-12-30. Feedback welcome via Issues.

## 这是什么

- **闸门不是交付物**：它产出的是「动手资格」——方案与验收标尺冻结后，才允许动手。
- **默认规则**：适用于所有 agent 工作（简单问答/单步读取不强行拆车道，但闸门与 Record 环仍默认执行）。
- **Agent 联合工作**：非平凡任务默认「先落闸门 → 并行车道 ≤3 → 各车道只写约定输出 → lead 合并、交叉质询 → 到平台期即停 → 交付报告并推送」。
- **Record 环**：记录产出 → 复盘偏差 → 升级判据 → 平台期判定 → 继续/降级/停。

## 仓库里有什么

| 文件 | 内容 |
|---|---|
| [`docs/delivery-gate.md`](docs/delivery-gate.md) | 交付前置闸门的完整规则、逐项交付清单、「意思对了」5 条判据、Agent 联合工作与 Record 环定义 |
| [`docs/platform-rules.md`](docs/platform-rules.md) | 跨平台全局规则落点（DSH / Claude Code / Codex / OpenCode / Hermes / Zed / Gemini CLI）、合并注意事项与加载实测状态 |
| [`docs/record-20261230.md`](docs/record-20261230.md) | 一次完整 Record 环实例（脱敏）：验收打勾、产出清单、偏差与升级、平台期判定 |
| [`docs/13-sets-variant-table.md`](docs/13-sets-variant-table.md) | L5 候选池 13 套骨架 × 变体卡对照表（J01 硬分界、28197 平局说明） |
| [`docs/13-sets-detail.md`](docs/13-sets-detail.md) | 上述 13 套的详细介绍（结构、标准、变体、用法） |
| [`docs/pending-card-draft.md`](docs/pending-card-draft.md) | 五段式蒸馏草稿（原工作区状态：pending，待审批；未代审） |
| [`templates/global-rules-template.md`](templates/global-rules-template.md) | 可直接复制的全局规则模板 |
| [`templates/gate-template.md`](templates/gate-template.md) | 可直接复制的闸门填写模板 |
| [`evidence/rule-load-test-20261230.md`](evidence/rule-load-test-20261230.md) | 2026-12-30 跨平台规则加载实测矩阵与限制 |

## 快速开始

1. 动手前复制 [`templates/gate-template.md`](templates/gate-template.md)，填清问题定义/边界、验收标尺、收益曲线与停点、组合架构、未决问题，并对方案做一轮 grill。
2. 把 [`templates/global-rules-template.md`](templates/global-rules-template.md) 的内容写入各平台全局指令文件；各平台路径见 [`docs/platform-rules.md`](docs/platform-rules.md)。项目内 AGENTS.md 可更具体，但不应削弱闸门要求。
3. 按闸门执行；结束后按 [`docs/record-20261230.md`](docs/record-20261230.md) 的格式写 Record：验收打勾、产出、偏差、判据升级、平台期判定、继续/降级/停。
4. 非平凡任务使用 agent 联合工作：≤3 条并行车道，只写约定输出路径，lead 合并并交叉质询，到平台期即停。

## 2026-12-30 实测状态（快照）

| 平台 | 全局规则文件 | 状态 |
|---|---|---|
| DSH | `~/.dsh/AGENTS.md` | 系统注入确认（Additional instructions from: ~/.dsh/AGENTS.md） |
| Claude Code | `~/.claude/CLAUDE.md` | headless 内容加载 ✅ |
| Codex | `~/.codex/AGENTS.md` | headless 内容加载 ✅（进程环境需提供 provider API key） |
| OpenCode | `~/.config/opencode/AGENTS.md` | headless 内容加载 ✅ |
| Hermes Agent | `%LOCALAPPDATA%/hermes/SOUL.md` | headless 内容加载 ✅（`--oneshot`） |
| Zed | `%APPDATA%/Zed/AGENTS.md` | 已写入；仅文件证据，无 headless 入口 |
| Gemini CLI | `~/.gemini/GEMINI.md` | 已写入；认证未配置，未做加载实测 |

细节、命令形态、退出码与原始返回见 [`evidence/rule-load-test-20261230.md`](evidence/rule-load-test-20261230.md) 与 [`docs/platform-rules.md`](docs/platform-rules.md)。

## 已知不足 / 希望听到的反馈

- **规则是不是太长/太重？** 如何在不损失判据的前提下，让简单任务不被拖慢。
- **「意思对了」5 条判据**如何变成更客观、可打分的验收尺？
- **平台差异**：各平台全局规则优先级、字符上限、追加 vs 新文件策略，是否还有未覆盖的入口。
- **模板可操作性**：`gate-template.md` 能否直接用于不同任务（研究、写代码、数据治理、运营）。
- **平台期判定**：不同任务的 ε/patience 阈值该如何选择，避免过早停或无效重复。
- **Record 环**：如何让复盘偏差真正触发「升级判据」，而不是变成形式化文档。

欢迎通过 Issues 提交反馈、反例、改进模板或其它平台的适配。

## 说明

- 本仓库是流程实践与方法论文档包，不包含 70015 词库原始数据、设备信息、内部路径或凭据。
- 案例中的数字与结论保留自原工作区；相关路径仅作为上下文描述。
