# Agentic Project Workspace Templates

This repository distributes copyable workspace templates for agent-assisted project management. Users copy one template to create a separate working workspace for an agentic application.

## Language

**Distribution Repository**:
The public open-source repository containing workspace templates and repository-level documentation.
_Avoid_: Working repository, project workspace

**Workspace Template**:
A copyable starter folder, such as `template` or `template-cn`, containing the structure and agent instructions for a new workspace.
_Avoid_: Project, repository

**Working Workspace**:
A user-created copy of a Workspace Template where projects, references, memory, and outputs accumulate over time.
_Avoid_: Template, distribution repository

**Project Workspace**:
An isolated unit of work inside a Working Workspace. Multiple Project Workspaces may be handled concurrently, and each may independently use its own Git repository.
_Avoid_: Working Workspace, global repository

**Sensitive Reference**:
Private, confidential, or meeting-related material that an agent may read locally when relevant but may not copy, quote, upload, publish, or otherwise disclose outside the Working Workspace without explicit user approval.
_Avoid_: Public reference, unrestricted context

**Project Memory**:
Human-approved, cross-task knowledge stored in a Working Workspace and consulted selectively through its index at the start of substantive work.
_Avoid_: Chat history, automatic transcript, archive

**Core Template**:
The minimal Workspace Template shipped in the first public release, without specialized optional skills.
_Avoid_: Full bundle, skill pack

**Specialized Skill**:
An optional reusable agent workflow that is not required for the Core Template to function.
_Avoid_: Core instruction, required skill
