# Compatibility History

[简体中文](#简体中文)

This document preserves compatibility tables after they are superseded in the root README. The current assessment remains in [README.md](../README.md), with application-specific setup in [Adapting to Agent Applications](ADAPTING_TO_AGENT_APPLICATIONS.md).

Historical entries are snapshots, not promises about current software. Before updating the current table, copy the table being replaced here unchanged and identify its assessment date. Do not silently revise an archived compatibility result; add a note if later evidence shows that it was inaccurate.

## English

### July 2026 — Initial Unversioned Assessment

This was the repository's first public compatibility table. It did not record exact application versions, tags, releases, or documentation commits. It was superseded on 2026-08-04 so that future results would have reproducible reference points.

| Agent application | Reads `AGENTS.md` | Discovers `.agents/skills/` | Compatibility |
|---|---:|---:|---|
| Codex | Yes | Yes | Works directly |
| OpenCode | Yes | Yes | Works directly |
| Cursor | Yes | Yes | Works directly |
| Windsurf / Cascade | Yes | Yes | Works directly |
| GitHub Copilot | Yes | Yes | Works directly locally; cloud use requires a GitHub repository |
| Gemini CLI | Adapter or configuration needed | Yes | Minor adaptation |
| Claude Code | Adapter needed | Adapter needed | Adaptation required |
| Aider | Manual loading needed | No automatic discovery | Manual adaptation |

## 简体中文

本文件保存被根目录 README 中新版本取代的兼容性表格。当前评估见 [README 中文版](README.zh-CN.md)，各应用的具体设置方法见[适配不同 Agent 应用](ADAPTING_TO_AGENT_APPLICATIONS.md)。

历史记录只是过去某个时间点的快照，不代表当前软件状态。更新当前表格前，应把即将被替换的表格原样复制到这里，并标明评估日期。不要悄悄修改已归档的兼容性结论；如果后来发现旧结论不准确，应另外添加说明。

### 2026 年 7 月——首次无版本评估

这是仓库首次公开发布的兼容性表格。它没有记录确切的应用版本、标签、发布记录或文档提交。2026-08-04 起使用带有可复查参考点的新表格，因此本表被取代。

| Agent 应用 | 读取 `AGENTS.md` | 发现 `.agents/skills/` | 兼容情况 |
|---|---:|---:|---|
| Codex | 是 | 是 | 直接可用 |
| OpenCode | 是 | 是 | 直接可用 |
| Cursor | 是 | 是 | 直接可用 |
| Windsurf / Cascade | 是 | 是 | 直接可用 |
| GitHub Copilot | 是 | 是 | 本地直接可用；云端使用需要 GitHub 仓库 |
| Gemini CLI | 需要适配文件或配置 | 是 | 少量适配 |
| Claude Code | 需要适配文件 | 需要适配目录 | 需要适配 |
| Aider | 需要手动加载 | 不会自动发现 | 手动适配 |
