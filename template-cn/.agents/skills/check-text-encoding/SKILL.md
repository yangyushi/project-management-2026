---
name: check-text-encoding
description: 检查文本文件编码是否适合跨系统使用。适用于审计 Markdown、纯文本、CSV/TSV、JSON/YAML/TOML/XML、代码、脚本等文件，发现 BOM、UTF-16、非法 UTF-8 字节、跨系统乱码风险，并帮助把文本文件统一为 UTF-8 无 BOM。
---

# 检查文本编码

## 目标

确保纯文本文件能在 Windows、macOS 和 Linux 上稳定使用。除非项目明确要求其他编码，默认使用严格的 UTF-8 无 BOM。

优先使用随附脚本进行字节级检查。脚本只依赖 Python 标准库。

## 运行兼容性

- 必需文件：`SKILL.md`。
- 可选脚本：`scripts/check_text_encoding.py`。
- 脚本运行环境：Python 3.8+。
- 外部依赖：无。
- 网络访问：不需要。

不能运行 Python 的代理，也可以按这里的规则手动检查。

## 快速开始

从当前技能目录解析脚本路径。从工作区根目录运行：

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py .
```

如果 `python` 不可用：

- Windows：尝试 `py`。
- macOS/Linux：尝试 `python3`。

只扫描 Markdown：

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --include-ext .md
```

发现不可移植文本文件时让自动化失败：

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --fail-on-warn
```

只执行确定安全的自动修复：

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --fix-safe
```

## 工作流程

1. 确认目标目录或文件。
2. 相对于当前技能目录解析 `scripts/check_text_encoding.py`，然后对目标运行该脚本。
3. 默认认为以下结果可移植：
   - `UTF-8`
   - `empty` 文件
   - 被识别为 `UTF-8` 的纯 ASCII 文件
4. 对以下结果给出警告或修复建议：
   - `UTF-8 BOM`：Markdown、配置和代码文件通常应移除 BOM。
   - `UTF-16 LE BOM` 或 `UTF-16 BE BOM`：除非已知使用方必须读取 UTF-16，否则转换为 UTF-8。
   - `invalid UTF-8`：先人工确认来源编码，不要静默猜测。
5. 报告路径、检测到的编码和建议动作。

## 安全修复规则

只有转换结果确定时才自动修复：

- 安全：移除 UTF-8 BOM。
- 通常安全：把带明确 BOM 的 UTF-16 文件转换为 UTF-8。
- 不安全：未经用户确认就转换 GBK、Big5、Shift-JIS、Windows-1252 或混合编码等未知旧编码。

修复时只改变编码，不改动无关格式。

## 操作系统注意事项

### Windows

- PowerShell 读取文本时显式指定 UTF-8，例如：`Get-Content file.md -Encoding UTF8`。
- 不要依赖控制台默认代码页判断文件内容。
- 做字节级确认时使用脚本，不要只看终端显示。

### macOS

- 现代 macOS 终端通常默认 UTF-8。如果显示异常，用脚本检查字节，不要只相信终端渲染。

### Linux

- 大多数现代 Linux 发行版默认使用 UTF-8 locale。如果显示异常，先检查当前 locale，再用脚本确认字节。

## 脚本能力

`scripts/check_text_encoding.py` 支持：

- 递归扫描常见文本扩展名。
- 严格 UTF-8 校验。
- 检测 UTF-8 BOM 和 UTF-16 BOM。
- 使用 `--json` 输出机器可读 JSON。
- 使用 `--fix-safe` 执行确定安全的修复。
- 使用 `--include-ext` 限定扩展名。
- 使用 `--ignore-dir` 忽略目录。
- 使用 `--fail-on-warn` 实现 CI 风格失败。

保持依赖面最小。除非用户明确要求识别旧编码，否则不要添加外部编码检测库。
