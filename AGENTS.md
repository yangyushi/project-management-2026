# Distribution Repository Guidance

This repository distributes two copyable Workspace Templates. Human-facing supporting documentation belongs under `docs/`; keep only conventional entry-point and configuration files at the repository root. Repository-maintenance material must remain outside `template/` and `template-cn/`.

## Canonical Sources

- `template/` is the canonical English Core Template.
- `template-cn/` is its Simplified Chinese localization.
- Apply behavior changes to English first, then update Chinese with equivalent meaning.
- Do not mechanically translate file or folder names that are intentionally localized.

## Scope

- Keep the Core Templates minimal.
- The only bundled skill is `check-text-encoding`.
- Do not add specialized skills without explicit user approval and a documented packaging decision.
- Keep examples generic and free of personal, organizational, confidential, or credential-like data.
- Preserve the privacy rule: Sensitive References may be read locally when relevant but require explicit approval before disclosure outside a Working Workspace.

## Validation

Run `python scripts/validate_templates.py` after changing either template or repository-maintenance documentation. Fix all errors before considering the change complete.

Use UTF-8 without BOM for text files.
