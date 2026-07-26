## Introduction

This is a reusable workspace template for managing projects in an AI-native way.

## Required Structure

Keep the Core Template scaffold exact. The only Core Template top-level entries are:

```text
.
|-- .agents
|   |-- docs
|   |-- skills
|-- data
|   |-- code
|   |-- image
|   |-- video
|   |-- misc
|-- memory
|   |-- decisions.md
|   |-- milestones.md
|   |-- blockers.md
|   |-- priorities.md
|   |-- INDEX.md
|-- projects
|-- reference
|   |-- confidential
|   |-- minutes
|   |-- private
|   |-- public
|-- report
|-- AGENTS.md
```

After this template is copied into a Working Workspace, tool-specific adapter files and directories are permitted top-level exceptions when the selected agent application requires them. Examples include `CLAUDE.md`, `GEMINI.md`, `.claude/`, and other application configuration. Add only the adapters that are needed. Keep `AGENTS.md` and `.agents/skills/` canonical, and prefer adapters that import or reference them instead of duplicating their contents.

The scaffold is exact, but these controlled-growth locations may receive normal contents:

- `.agents/docs/`: agent-facing specifications and operating references.
- `.agents/skills/`: local reusable skills and their supporting files.
- `data/code/`, `data/image/`, `data/video/`, `data/misc/`: user-provided assets, only when explicitly instructed.
- `projects/`: project/session workspaces.
- `reference/confidential/`, `reference/minutes/`, `reference/private/`, `reference/public/`: reference material.
- `report/`: cross-project summaries and portfolio-level results.

## Folder Purposes

- `.agents`: local agent resources.
  - `docs`: specifications and references for agent operations.
  - `skills`: reusable local skills. A skill is a directory containing `SKILL.md`.
- `data`: assets for analysis and processing. Do not list, inspect, read, or summarize anything under `data/` unless the user explicitly instructs you to use it.
  - `code`: source-code repositories or code snapshots.
  - `image`: images.
  - `video`: videos.
  - `misc`: other assets.
- `memory`: shared project knowledge that persists across work.
  - `decisions.md`: technical or strategic decisions.
  - `milestones.md`: completed major deliverables.
  - `blockers.md`: blockers and resolutions.
  - `priorities.md`: current focus and priority changes.
  - `INDEX.md`: chronological one-line index of memory updates.
- `projects`: workspaces for project or session work.
- `reference`: documents and notes used as supporting material.
  - `confidential`: confidential reports and related material.
  - `minutes`: meeting or conference notes.
  - `private`: personal notes.
  - `public`: publicly available resources.
- `report`: cross-project summaries, portfolio-level reports, and results that do not belong to one Project Workspace.
- `AGENTS.md`: workspace instructions for agents.

## General Rules

- Use UTF-8 without BOM for all text files.
- Create a Project Workspace under `projects/` when a task will create or modify durable files. Read-only questions, explanations, and trivial inspections do not require a project folder.
- Keep project-specific working files and deliverables inside their Project Workspace. Use `report/` only for cross-project or portfolio-level outputs.
- When creating a project folder, use `YYYYMMDD-summary`, where `YYYYMMDD` is the current local date and `summary` is a short lowercase hyphenated description. If the name already exists, append a short numeric suffix.
- For every new project folder, include at minimum:
  1. `README.md`
  2. `progress.md`
- Each Project Workspace may independently use its own git repository. Git is optional: do not initialize a repository unless the user asks.
- Concurrent agents should work in separate Project Workspaces unless the user explicitly coordinates shared edits within one project.
- A workspace-level git repository is neither initialized nor prohibited by this template. If one exists, respect its boundaries and the user's intended tracking scope.
- When a Project Workspace is already a git repository, commit after completing a task that materially changes its files. Read-only audits or inspections do not require a commit.

## Sensitive References

- Material under `reference/confidential/`, `reference/minutes/`, and `reference/private/` may be read when relevant to the current task.
- Treat that material as sensitive. Obtain explicit user approval before copying, quoting, uploading, publishing, or otherwise disclosing it outside this workspace.
- Do not place secrets, credentials, or access tokens in agent prompts, reports, external tools, or public outputs.

## OS Specific Notes

Always check the operating system before writing or executing scripts.

### Windows

- When using PowerShell to read Markdown files, explicitly specify UTF-8, for example: `Get-Content AGENTS.md -Encoding UTF8`.

## Agentic Workflow

### Skill Management

- Use `.agents/skills` as the single canonical project-local skills directory.
- Create or modify local skills only after explicit user approval.
- When proposing a new local skill, explain the reusable workflow it would capture and confirm that it follows `.agents/docs/agent-skills-specification.md`.

### Project Memory

At the start of substantive work, read `memory/INDEX.md`, then read only the memory entries relevant to the current task.

After completing significant work in a Project Workspace, propose memory updates when they would help preserve important context. Do not edit `memory/` until the user explicitly approves the proposed entries.

- Propose memory updates after completing a project, making a key decision, resolving or discovering a blocker, or shifting priorities.
- If approved, update the relevant file:
  - `memory/decisions.md`: new technical or strategic decisions.
  - `memory/milestones.md`: completed milestones or major achievements.
  - `memory/blockers.md`: newly discovered blockers or resolutions.
  - `memory/priorities.md`: changes in project focus or priority order.
- Every time you append an entry to any `memory/*.md` file except `INDEX.md`, also append one line to `memory/INDEX.md`:

```text
YYYY-MM-DD | [decisions|milestones|blockers|priorities] | [Short Title]
```
