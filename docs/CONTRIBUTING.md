# Contributing

Thank you for helping improve these templates for agent-assisted project management.

## Principles

- Keep the Core Templates approachable for non-programmers.
- Treat `template/` as canonical and update `template-cn/` semantically in the same change.
- Keep repository-maintenance files outside both template folders.
- Do not add specialized skills to the Core Templates without an explicit project decision.
- Preserve the privacy boundary around Sensitive References.
- Do not include personal data, credentials, access tokens, or real confidential material in examples or fixtures.

## Making a Change

1. Explain the user problem and why the change belongs in the Core Template.
2. Update the English template.
3. Apply the equivalent meaning to the Chinese template.
4. Update human-facing documentation when behavior changes.
5. Run:

```text
python scripts/validate_templates.py
```

6. Include the validation result in the pull request.

## Third-Party Material

Do not copy a skill, document, script, or template from another project without recording its source and license. Add or update `THIRD_PARTY_NOTICES.md` when redistribution is permitted and necessary.
