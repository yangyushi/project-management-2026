# Agentic 项目管理工作区模板

[English](../README.md)

这是一组可复制的工作区模板，面向希望使用 Codex、OpenCode 等 agentic 应用管理长期、多项目工作的非编程用户。

模板为输入资料、相互隔离的项目、长期记忆、背景参考和跨项目成果提供固定位置。这个公开仓库只负责分发模板；真实工作应在模板的独立副本中进行。

## 选择模板

- `template/`：标准英文模板，也是内容维护的权威版本。
- `template-cn/`：简体中文本地化模板，用户可见目录和记忆文件使用中文名称。

## 快速开始

1. 下载或克隆本仓库。
2. 把 `template/` 或 `template-cn/` 复制到本仓库之外的新位置。
3. 给复制后的文件夹取一个适合你的工作区名称。
4. 用 agentic 应用打开复制后的文件夹。
5. 开始工作前，让 agent 先读取 `AGENTS.md`。

不要直接在这个分发仓库的模板目录中开展日常工作。公开模板的维护和复制后工作区的使用应彼此分开。

## 应用兼容性

兼容性快照日期：**2026-08-04**。应用提供正式版本或标签时，表格会链接到相应记录。“文档快照”表示该产品持续交付，没有一个能够代表所有相关使用方式的统一版本号。

| Agent 应用 | 参考版本、标签或快照 | 读取 `AGENTS.md` | 发现 `.agents/skills/` | 兼容情况 |
|---|---|---:|---:|---|
| Codex | [CLI `0.146.0`（`rust-v0.146.0`）](https://github.com/openai/codex/releases/tag/rust-v0.146.0) | 是 | 是 | 直接可用 |
| OpenCode | [`v1.18.12`](https://github.com/anomalyco/opencode/releases/tag/v1.18.12) | 是 | 是 | 直接可用 |
| Cursor | [桌面版 `3.11`](https://cursor.com/en-US/changelog) | 是 | 是 | 直接可用 |
| Windsurf / Cascade | [文档快照，2026-08-04](https://docs.devin.ai/desktop/cascade/agents-md) | 是 | 是 | 直接可用 |
| GitHub Copilot | GitHub Docs 提交 [`78efbb3`](https://github.com/github/docs/blob/78efbb3bf311747a63ee50cec7f0feaef84d609b/content/copilot/reference/custom-instructions-support.md) 和 [`9f5e5c8`](https://github.com/github/docs/blob/9f5e5c809fcc60731697e1ddebd3b1bc952284d9/content/copilot/concepts/agents/about-agent-skills.md) | 是 | 是 | 本地直接可用；云端使用需要 GitHub 仓库 |
| Gemini CLI | [`v0.53.1`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.53.1) | 需要适配文件或配置 | 是 | 少量适配 |
| Claude Code | [`v2.1.221`](https://github.com/anthropics/claude-code/releases/tag/v2.1.221) | 需要适配文件 | 需要适配目录 | 需要适配 |
| Aider | [标签 `v0.86.2`（提交 `253f036`）](https://github.com/Aider-AI/aider/tree/253f0368b873ba30d8ee26e463718f0c03614ddf) | 需要手动加载 | 不会自动发现 | 手动适配 |

请打开复制后的工作区根目录，而不是只打开某个项目目录，这样 agent 才能发现工作区说明和技能。具体设置方法和官方文档链接见[适配不同 Agent 应用](ADAPTING_TO_AGENT_APPLICATIONS.md)，已被取代的旧表格保存在[兼容性历史](COMPATIBILITY_HISTORY.md)中。

## 工作区模型

- 需要长期保留的项目工作放在 `projects/` 或 `工作区/` 下。
- 只有会产生或修改长期文件的任务才需要新建项目目录。
- 每个项目都可以独立初始化 Git；Git 不是强制要求。
- 多个 agent 可以在不同项目目录中并行工作，不共享分支或暂存区状态。
- 项目专属交付物留在对应项目中。
- `report/` 或 `成果/` 只用于跨项目或工作区层面的汇总。
- agent 在开始实质性工作时先读取记忆索引，再只读取相关条目。
- agent 必须先提出记忆更新建议，得到用户批准后才能写入。

## 隐私边界

任务需要时，agent 可以读取个人、保密和会议参考资料。把这些材料复制、引用、上传、发布或以其他方式披露到工作区之外前，必须获得用户明确批准。

任何模板都不能保证公开仓库适合保存密钥。请把凭据和访问令牌放在工作区之外，并在发布或分享前检查文件内容。

## 内置技能

核心模板只包含 `check-text-encoding`。它使用 Python 标准库检查文本是否符合严格 UTF-8 可移植性要求。本地还保存了一份已标明来源和许可的 Agent Skills 规范快照，供离线参考。

## 许可

原创内容采用 [MIT License](../LICENSE)。本地保存的 Agent Skills 规范继续遵循上游许可，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

另请参阅[应用适配说明](ADAPTING_TO_AGENT_APPLICATIONS.md)、[仓库维护说明](REPOSITORY_MAINTENANCE.md)、[贡献指南](CONTRIBUTING.md)和[安全政策](SECURITY.md)。
