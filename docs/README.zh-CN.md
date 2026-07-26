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

PowerShell 示例：

```powershell
Copy-Item -Recurse -LiteralPath .\template-cn -Destination C:\Work\我的工作区
```

不要直接在这个分发仓库的模板目录中开展日常工作。公开模板的维护和复制后工作区的使用应彼此分开。

## 工作区模型

- 需要长期保留的项目工作放在 `projects/` 或 `项目工作区/` 下。
- 只有会产生或修改长期文件的任务才需要新建项目目录。
- 每个项目都可以独立初始化 Git；Git 不是强制要求。
- 多个 agent 可以在不同项目目录中并行工作，不共享分支或暂存区状态。
- 项目专属交付物留在对应项目中。
- `report/` 或 `正式成果/` 只用于跨项目或工作区层面的汇总。
- agent 在开始实质性工作时先读取记忆索引，再只读取相关条目。
- agent 必须先提出记忆更新建议，得到用户批准后才能写入。

## 隐私边界

任务需要时，agent 可以读取个人、保密和会议参考资料。把这些材料复制、引用、上传、发布或以其他方式披露到工作区之外前，必须获得用户明确批准。

任何模板都不能保证公开仓库适合保存密钥。请把凭据和访问令牌放在工作区之外，并在发布或分享前检查文件内容。

## 内置技能

核心模板只包含 `check-text-encoding`。它使用 Python 标准库检查文本是否符合严格 UTF-8 可移植性要求。本地还保存了一份已标明来源和许可的 Agent Skills 规范快照，供离线参考。

## 仓库维护

英文模板是权威版本。修改 `template/` 后，必须对 `template-cn/` 做语义一致的中文更新。

本地运行验证：

```powershell
python .\scripts\validate_templates.py
```

GitHub Actions 会运行相同的检查。

## 许可

原创内容采用 [MIT License](../LICENSE)。本地保存的 Agent Skills 规范继续遵循上游许可，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)，安全问题报告方式见 [SECURITY.md](SECURITY.md)。
