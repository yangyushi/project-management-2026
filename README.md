# Agentic Project Workspace Templates

[简体中文](docs/README.zh-CN.md)

Copyable workspace templates for non-programmers who want to manage durable, multi-project work with agents such as Codex or OpenCode.

The templates give agents predictable places for inputs, isolated projects, long-term memory, supporting references, and cross-project outputs. The public repository distributes the templates; your real work happens in a separate copy.

## Choose a Template

- `template/`: canonical English template.
- `template-cn/`: Simplified Chinese localization with Chinese user-facing folder and memory names.

## Quick Start

1. Download or clone this repository.
2. Copy either `template/` or `template-cn/` to a new location outside this repository.
3. Rename the copied folder for your workspace.
4. Open the copied folder in your agentic application.
5. Ask the agent to read `AGENTS.md` before starting work.

PowerShell example:

```powershell
Copy-Item -Recurse -LiteralPath .\template -Destination C:\Work\my-workspace
```

Do not put ongoing work directly inside this distribution repository. Updating the public templates should remain separate from using a copied Working Workspace.

## Workspace Model

- Durable project work belongs under `projects/` or `项目工作区/`.
- A project folder is created only when a task produces or modifies lasting files.
- Each project may independently initialize Git. Git is optional.
- Multiple agents can work in separate project folders without sharing branch or index state.
- Project-specific deliverables stay with their project.
- `report/` or `正式成果/` is reserved for cross-project and workspace-level synthesis.
- Agents consult the memory index at the start of substantive work and read only relevant entries.
- Memory changes are proposed first and written only after user approval.

## Privacy Boundary

Agents may read private, confidential, and meeting references when they are relevant. They must obtain explicit approval before copying, quoting, uploading, publishing, or otherwise disclosing that material outside the Working Workspace.

No template can make a public repository safe for secrets. Keep credentials and access tokens outside the workspace and review files before publishing or sharing them.

## Included Skill

The Core Template includes only `check-text-encoding`, a standard-library Python skill for checking strict UTF-8 portability. The local Agent Skills specification is included as an attributed offline reference.

## Repository Maintenance

English is canonical. Changes to `template/` must be reflected semantically in `template-cn/`.

Run validation locally:

```powershell
python .\scripts\validate_templates.py
```

The same validation runs in GitHub Actions.

## License

Original material is licensed under the [MIT License](LICENSE). The vendored Agent Skills specification retains its upstream license; see [third-party notices](docs/THIRD_PARTY_NOTICES.md).

See the [contribution guide](docs/CONTRIBUTING.md) and [security policy](docs/SECURITY.md).
