# Adapting to Agent Applications

The templates use two cross-agent conventions as their canonical sources:

- Workspace instructions: `AGENTS.md`
- Reusable skills: `.agents/skills/<skill-name>/SKILL.md`

Some applications recognize both conventions directly. Others require a small adapter in the copied workspace. These adapters do not change the workspace workflow; they only help an application discover the canonical instructions and skills.

Compatibility was checked against the releases, tags, and official-documentation snapshots recorded in the root README on 2026-08-04. Superseded assessments are preserved in [Compatibility History](COMPATIBILITY_HISTORY.md).

## English

### Start from the Workspace Root

Open or launch the agent application from the copied workspace root. This is the directory containing `AGENTS.md`, `projects/` or `工作区/`, and `.agents/`.

Individual Project Workspaces may have independent Git repositories. If an application is launched from inside one of those repositories, its discovery process may stop at that project boundary and miss the parent workspace instructions and skills.

For local multi-agent work, keep each agent scoped to a separate Project Workspace while launching it with the copied workspace root available. If an application or cloud service can see only an individual project repository, make that project self-contained by adding its own instructions and any required skills.

### Codex

No adapter is required. Codex reads `AGENTS.md` and discovers project skills under `.agents/skills/`.

Launch Codex from the copied workspace root. If Codex is launched inside an independently initialized project repository, add project-local instructions and skills because discovery may stop at that Git root.

Official documentation: [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [skills](https://learn.chatgpt.com/docs/build-skills).

### OpenCode

No adapter is required. OpenCode reads `AGENTS.md` and discovers `.agents/skills/`.

Launch OpenCode from the copied workspace root. Its project-local discovery walks only to the current Git worktree boundary.

Official documentation: [rules](https://opencode.ai/docs/rules/) and [skills](https://opencode.ai/docs/skills/).

### Cursor

No adapter is required. Cursor supports root and nested `AGENTS.md` files and discovers `.agents/skills/`.

Open the copied workspace root as the Cursor project so the workspace-level instructions remain in scope.

Official documentation: [rules](https://cursor.com/docs/rules.md) and [skills](https://cursor.com/docs/skills.md).

### Windsurf / Cascade

No adapter is required. Cascade supports directory-scoped `AGENTS.md` files and cross-agent skills under `.agents/skills/`.

Open the copied workspace root so its root instructions apply across all Project Workspaces.

Official documentation: [AGENTS.md](https://docs.devin.ai/desktop/cascade/agents-md) and [skills](https://docs.devin.ai/desktop/cascade/skills).

### GitHub Copilot

No adapter is required for supported local Copilot surfaces. Copilot recognizes `AGENTS.md` and `.agents/skills/`.

Copilot cloud agents operate on GitHub repositories. Do not create a workspace-level Git repository solely for this purpose. If a single Project Workspace is the repository sent to GitHub, include an `AGENTS.md` and the required `.agents/skills/` inside that project repository because the cloud agent cannot see its parent workspace.

Official documentation: [custom-instruction support](https://docs.github.com/en/copilot/reference/custom-instructions-support) and [agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills).

### Gemini CLI

Gemini CLI discovers `.agents/skills/`, but its default instruction filename is `GEMINI.md`.

Choose one adaptation:

1. Add `GEMINI.md` to the copied workspace root with this content:

   ```markdown
   @./AGENTS.md
   ```

2. Configure Gemini CLI's `context.fileName` setting to include `AGENTS.md`.

The first option travels with the copied workspace. The second keeps the core scaffold unchanged on disk.

Official documentation: [context files](https://geminicli.com/docs/cli/gemini-md/) and [skills](https://geminicli.com/docs/cli/using-agent-skills/).

### Claude Code

Claude Code reads `CLAUDE.md`, not `AGENTS.md`, and discovers project skills under `.claude/skills/`, not `.agents/skills/`.

Add `CLAUDE.md` to the copied workspace root with this content:

```markdown
@AGENTS.md
```

For automatic skill discovery, mirror each required skill:

```text
.agents/skills/check-text-encoding/
└── canonical skill

.claude/skills/check-text-encoding/
└── Claude Code copy of the same skill
```

Keep `.agents/skills/` canonical and update the Claude copy when the canonical skill changes. A directory symlink is another option on systems that support it, but copying is more portable on Windows.

Official documentation: [project instructions](https://code.claude.com/docs/en/memory) and [skills](https://code.claude.com/docs/en/skills).

### Aider

Aider does not automatically load `AGENTS.md` or Agent Skills.

- Load `AGENTS.md` as read-only context with Aider's `--read AGENTS.md` option.
- When working without Git, use Aider's `--no-git` option.
- Add a required `SKILL.md` as read-only context when you want Aider to follow that workflow.

Aider works with one Git repository at a time. Run separate Aider sessions for separate Project Workspaces.

Official documentation: [convention files](https://aider.chat/docs/usage/conventions.html) and [Git options](https://aider.chat/docs/config/options.html).

### Rules for Adapter Files

- Add adapters only after copying a template into a Working Workspace.
- Add only the adapter required by the selected application.
- Keep `AGENTS.md` and `.agents/skills/` canonical.
- Prefer imports or references over duplicated instructions.
- When duplication is unavoidable, keep the adapter synchronized with its canonical source.
- Tool-specific adapter files and directories are permitted exceptions to the Core Template's top-level scaffold.

## 简体中文

### 从工作区根目录启动

请从复制后的工作区根目录打开或启动 agent 应用。这个目录包含 `AGENTS.md`、`projects/` 或 `工作区/`，以及 `.agents/`。

每个项目工作区可以拥有独立的 Git 仓库。如果应用从其中一个项目仓库内部启动，它的发现过程可能会在项目边界停止，因而看不到上级工作区中的说明和技能。

在本地使用多个 agent 时，让每个 agent 只负责一个独立项目工作区，同时确保它能够访问复制后的工作区根目录。如果应用或云服务只能看到单个项目仓库，就需要在该项目中放入自己的说明文件和所需技能，使项目可以独立使用。

### Codex

无需适配。Codex 会读取 `AGENTS.md`，并发现 `.agents/skills/` 下的项目技能。

请从复制后的工作区根目录启动 Codex。如果从拥有独立 Git 仓库的项目目录内启动，需要在项目内放置说明和技能，因为发现过程可能会在该 Git 根目录停止。

官方文档：[AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) 和[技能](https://learn.chatgpt.com/docs/build-skills)。

### OpenCode

无需适配。OpenCode 会读取 `AGENTS.md` 并发现 `.agents/skills/`。

请从复制后的工作区根目录启动 OpenCode。它的项目级发现范围只会向上延伸到当前 Git 工作树边界。

官方文档：[规则](https://opencode.ai/docs/rules/)和[技能](https://opencode.ai/docs/skills/)。

### Cursor

无需适配。Cursor 支持根目录和嵌套的 `AGENTS.md`，也会发现 `.agents/skills/`。

请把复制后的工作区根目录作为 Cursor 项目打开，以确保工作区级说明始终处于作用范围内。

官方文档：[规则](https://cursor.com/docs/rules.md)和[技能](https://cursor.com/docs/skills.md)。

### Windsurf / Cascade

无需适配。Cascade 支持按目录生效的 `AGENTS.md`，也支持 `.agents/skills/` 中的跨应用技能。

请打开复制后的工作区根目录，使根目录说明能够应用于所有项目工作区。

官方文档：[AGENTS.md](https://docs.devin.ai/desktop/cascade/agents-md) 和[技能](https://docs.devin.ai/desktop/cascade/skills)。

### GitHub Copilot

在受支持的本地 Copilot 使用方式中无需适配。Copilot 能够识别 `AGENTS.md` 和 `.agents/skills/`。

Copilot 云端 agent 只能处理 GitHub 仓库。不要仅为了使用它而给整个工作区建立 Git 仓库。如果上传到 GitHub 的仓库只是某个项目工作区，请在该项目仓库中放入 `AGENTS.md` 和所需的 `.agents/skills/`，因为云端 agent 无法看到项目的上级工作区。

官方文档：[自定义说明支持范围](https://docs.github.com/en/copilot/reference/custom-instructions-support)和[Agent Skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)。

### Gemini CLI

Gemini CLI 会发现 `.agents/skills/`，但其默认说明文件名是 `GEMINI.md`。

请选择一种适配方式：

1. 在复制后的工作区根目录添加 `GEMINI.md`，内容如下：

   ```markdown
   @./AGENTS.md
   ```

2. 在 Gemini CLI 的 `context.fileName` 设置中加入 `AGENTS.md`。

第一种方式会随复制后的工作区一起保留；第二种方式不会在工作区中增加文件。

官方文档：[上下文文件](https://geminicli.com/docs/cli/gemini-md/)和[技能](https://geminicli.com/docs/cli/using-agent-skills/)。

### Claude Code

Claude Code 读取 `CLAUDE.md` 而不是 `AGENTS.md`，并且从 `.claude/skills/` 而不是 `.agents/skills/` 发现项目技能。

在复制后的工作区根目录添加 `CLAUDE.md`，内容如下：

```markdown
@AGENTS.md
```

为了让 Claude Code 自动发现技能，需要镜像每个所需技能：

```text
.agents/skills/check-text-encoding/
└── 权威技能

.claude/skills/check-text-encoding/
└── 供 Claude Code 使用的同内容副本
```

以 `.agents/skills/` 为权威来源；权威技能变化时同步更新 Claude 副本。支持目录符号链接的系统也可以使用链接，但在 Windows 上直接复制更容易移植。

官方文档：[项目说明](https://code.claude.com/docs/en/memory)和[技能](https://code.claude.com/docs/en/skills)。

### Aider

Aider 不会自动加载 `AGENTS.md` 或 Agent Skills。

- 使用 Aider 的 `--read AGENTS.md` 选项把 `AGENTS.md` 作为只读上下文载入。
- 不使用 Git 时，使用 Aider 的 `--no-git` 选项。
- 需要某个技能工作流时，把对应的 `SKILL.md` 作为只读上下文载入。

Aider 每次只能处理一个 Git 仓库。不同项目工作区应分别启动 Aider 会话。

官方文档：[约定文件](https://aider.chat/docs/usage/conventions.html)和[Git 选项](https://aider.chat/docs/config/options.html)。

### 适配文件规则

- 只在模板复制为工作区之后添加适配文件。
- 只添加当前所选应用需要的适配内容。
- 继续以 `AGENTS.md` 和 `.agents/skills/` 为权威来源。
- 优先通过导入或引用使用权威内容，避免复制整份说明。
- 无法避免复制时，保持适配副本和权威来源同步。
- 工具专用的适配文件和目录属于核心模板顶层骨架的允许例外。
