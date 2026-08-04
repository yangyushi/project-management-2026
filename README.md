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

Do not put ongoing work directly inside this distribution repository. Updating the public templates should remain separate from using a copied Working Workspace.

## Application Compatibility

Compatibility snapshot: **2026-08-04**. A release or tag is linked when the application publishes one. “Docs snapshot” means the product is continuously delivered and has no single version that represents all covered surfaces.

| Agent application | Reference release, tag, or snapshot | Reads `AGENTS.md` | Discovers `.agents/skills/` | Compatibility |
|---|---|---:|---:|---|
| Codex | [CLI `0.146.0` (`rust-v0.146.0`)](https://github.com/openai/codex/releases/tag/rust-v0.146.0) | Yes | Yes | Works directly |
| OpenCode | [`v1.18.12`](https://github.com/anomalyco/opencode/releases/tag/v1.18.12) | Yes | Yes | Works directly |
| Cursor | [Desktop `3.11`](https://cursor.com/en-US/changelog) | Yes | Yes | Works directly |
| Windsurf / Cascade | [Docs snapshot, 2026-08-04](https://docs.devin.ai/desktop/cascade/agents-md) | Yes | Yes | Works directly |
| GitHub Copilot | GitHub Docs commits [`78efbb3`](https://github.com/github/docs/blob/78efbb3bf311747a63ee50cec7f0feaef84d609b/content/copilot/reference/custom-instructions-support.md) and [`9f5e5c8`](https://github.com/github/docs/blob/9f5e5c809fcc60731697e1ddebd3b1bc952284d9/content/copilot/concepts/agents/about-agent-skills.md) | Yes | Yes | Works directly locally; cloud use requires a GitHub repository |
| Gemini CLI | [`v0.53.1`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.53.1) | Adapter or configuration needed | Yes | Minor adaptation |
| Claude Code | [`v2.1.221`](https://github.com/anthropics/claude-code/releases/tag/v2.1.221) | Adapter needed | Adapter needed | Adaptation required |
| Aider | [tag `v0.86.2` (commit `253f036`)](https://github.com/Aider-AI/aider/tree/253f0368b873ba30d8ee26e463718f0c03614ddf) | Manual loading needed | No automatic discovery | Manual adaptation |

Open the copied workspace root—not only an individual project folder—so agents can discover its instructions and skills. See [Adapting to Agent Applications](docs/ADAPTING_TO_AGENT_APPLICATIONS.md) for exact setup instructions and official documentation links. Superseded tables are preserved in [Compatibility History](docs/COMPATIBILITY_HISTORY.md).

## Workspace Model

- Durable project work belongs under `projects/` or `工作区/`.
- A project folder is created only when a task produces or modifies lasting files.
- Each project may independently initialize Git. Git is optional.
- Multiple agents can work in separate project folders without sharing branch or index state.
- Project-specific deliverables stay with their project.
- `report/` or `成果/` is reserved for cross-project and workspace-level synthesis.
- Agents consult the memory index at the start of substantive work and read only relevant entries.
- Memory changes are proposed first and written only after user approval.

## Privacy Boundary

Agents may read private, confidential, and meeting references when they are relevant. They must obtain explicit approval before copying, quoting, uploading, publishing, or otherwise disclosing that material outside the Working Workspace.

No template can make a public repository safe for secrets. Keep credentials and access tokens outside the workspace and review files before publishing or sharing them.

## Included Skill

The Core Template includes only `check-text-encoding`, a standard-library Python skill for checking strict UTF-8 portability. The local Agent Skills specification is included as an attributed offline reference.

## License

Original material is licensed under the [MIT License](LICENSE). The vendored Agent Skills specification retains its upstream license; see [third-party notices](docs/THIRD_PARTY_NOTICES.md).

See [application adaptation](docs/ADAPTING_TO_AGENT_APPLICATIONS.md), [repository maintenance](docs/REPOSITORY_MAINTENANCE.md), the [contribution guide](docs/CONTRIBUTING.md), and the [security policy](docs/SECURITY.md).
