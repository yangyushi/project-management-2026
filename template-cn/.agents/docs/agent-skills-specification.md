# Agent Skills 规范

> 本文是 [Agent Skills specification](https://agentskills.io/specification) 的中文本地化快照，获取日期为 2026-07-26。
> 上游文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。
> 本快照用于离线参考；如需了解后续变更，请查阅上游规范。

技能用于把可复用的工作流程沉淀下来，让 AI 助手在类似任务中稳定复用。

## 目录结构

一个技能至少是一个包含 `SKILL.md` 的目录：

```text
skill-name/
|-- SKILL.md          # 必需：元数据和操作说明
|-- scripts/          # 可选：可执行脚本
|-- references/       # 可选：补充文档
|-- assets/           # 可选：模板、图片、配置等资源
`-- ...               # 其他配套文件
```

## `SKILL.md` 格式

`SKILL.md` 必须先写 YAML frontmatter，再写 Markdown 正文。

### Frontmatter 字段

| 字段 | 是否必需 | 约束 |
| --- | --- | --- |
| `name` | 是 | 最多 64 个字符。只能使用小写字母、数字和连字符。不能以连字符开头或结尾。 |
| `description` | 是 | 最多 1024 个字符。不能为空。说明技能做什么、什么时候使用。 |
| `license` | 否 | 许可证名称，或指向随附许可证文件。 |
| `compatibility` | 否 | 最多 500 个字符。说明环境要求，例如目标产品、系统依赖、网络要求。 |
| `metadata` | 否 | 任意键值映射，用于补充元数据。 |
| `allowed-tools` | 否 | 以空格分隔的预批准工具列表。该字段仍属实验能力。 |

最小示例：

```markdown
---
name: skill-name
description: 说明这个技能做什么，以及用户在什么任务中应该使用它。
---
```

带可选字段的示例：

```markdown
---
name: pdf-processing
description: 提取 PDF 文本和表格、填写 PDF 表单、合并多个 PDF。适用于处理 PDF、表单或文档抽取任务。
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

### `name` 字段

`name` 必须：

- 长度为 1 到 64 个字符。
- 只包含小写英文字母、数字和连字符。
- 不能以连字符开头或结尾。
- 不能包含连续连字符。
- 必须与父目录名一致。

有效示例：

```yaml
name: pdf-processing
```

```yaml
name: data-analysis
```

```yaml
name: code-review
```

无效示例：

```yaml
name: PDF-Processing  # 不允许大写
```

```yaml
name: -pdf  # 不能以连字符开头
```

```yaml
name: pdf--processing  # 不能有连续连字符
```

### `description` 字段

`description` 应该同时说明：

- 技能能做什么。
- 什么时候应该使用它。
- 哪些关键词能帮助 AI 助手判断它是否相关。

好的示例：

```yaml
description: 从 PDF 文件中提取文本和表格，填写 PDF 表单，并合并多个 PDF。适用于用户提到 PDF、表单、文档抽取或文件合并的任务。
```

较差示例：

```yaml
description: 帮助处理 PDF。
```

### 可选字段

- `license`：写许可证名称，或指向许可证文件。保持简短即可。
- `compatibility`：只有技能有明确环境要求时才写，例如需要 Python 3.14+、Docker、网络访问等。
- `metadata`：用于补充作者、版本等自定义信息。
- `allowed-tools`：预批准工具列表，支持情况取决于具体代理实现。

## 正文内容

frontmatter 后面的 Markdown 正文就是技能说明。它可以自由组织，但建议包含：

- 分步骤操作流程。
- 输入和输出示例。
- 常见边界情况。
- 需要读取哪些参考文件或运行哪些脚本。

AI 助手决定启用技能后，会读取整个 `SKILL.md`。如果正文过长，应把细节拆到 `references/` 里。

## 可选目录

### `scripts/`

存放可执行脚本。脚本应：

- 尽量自包含，或清楚说明依赖。
- 提供容易理解的错误信息。
- 能处理常见边界情况。

### `references/`

存放按需读取的补充文档，例如：

- `REFERENCE.md`：详细技术参考。
- `FORMS.md`：表单或结构化数据格式。
- 领域文档，如 `finance.md`、`legal.md`。

每个参考文件应聚焦一个主题，便于按需加载。

### `assets/`

存放静态资源，例如：

- 文档模板或配置模板。
- 图片、图表、示例素材。
- 查找表、schema、样例数据。

## 渐进式披露

技能应该让 AI 助手按需加载信息：

1. 元数据：启动时只读取 `name` 和 `description`。
2. 主说明：技能被启用时读取完整 `SKILL.md`。
3. 资源文件：只有任务需要时才读取 `scripts/`、`references/` 或 `assets/`。

建议主 `SKILL.md` 控制在 500 行以内。更长的内容拆到独立参考文件。

## 文件引用

在技能中引用其他文件时，使用相对于技能根目录的路径：

```markdown
详见 [参考指南](references/REFERENCE.md)。

运行脚本：
scripts/extract.py
```

优先引用 `SKILL.md` 同级或下一层文件，避免过深的引用链。

## 校验

可以使用 `skills-ref` 参考库校验技能：

```bash
skills-ref validate ./my-skill
```

它会检查 `SKILL.md` frontmatter 是否有效，以及命名约定是否符合规范。
