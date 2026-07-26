---
name: check-text-encoding
description: Check text document encodings for cross-OS portability. Use when an agent needs to audit Markdown, text, CSV/TSV, JSON/YAML/TOML/XML, code, scripts, or other plain-text files for strict UTF-8 compatibility, detect BOMs, identify UTF-16 or invalid byte sequences, avoid OS-specific mojibake, or prepare text files for consistent use across Windows, macOS, and Linux with minimal external dependencies.
---

# Check Text Encoding

## Goal

Ensure plain-text documents are portable across Windows, macOS, and Linux by preferring strict UTF-8 without BOM unless a project explicitly requires another encoding.

Use the bundled script first for deterministic byte-level checks. It uses only the Python standard library.

## Runtime Compatibility

This skill follows the portable Agent Skills directory format:

- Required file: `SKILL.md`.
- Optional resource: `scripts/check_text_encoding.py`.
- Script runtime: Python 3.8+.
- External dependencies: none.
- Network access: not required.

Agents that cannot run Python can still follow the policy and workflow manually.

## Quick Start

Resolve the script from this skill directory. From the workspace root:

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py .
```

If `python` is not available:

- Windows: try `py`.
- macOS/Linux: try `python3`.

To scan only Markdown:

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --include-ext .md
```

To fail automation when non-portable text files are found:

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --fail-on-warn
```

To apply only deterministic fixes:

```sh
python .agents/skills/check-text-encoding/scripts/check_text_encoding.py . --fix-safe
```

## Workflow

1. Identify the target directory or files.
2. Resolve `scripts/check_text_encoding.py` relative to this skill directory and run it on the target.
3. Treat these as portable by default:
   - `UTF-8`
   - `empty` files
   - ASCII-only files reported as `UTF-8`
4. Treat these as warnings or fixes:
   - `UTF-8 BOM`: usually remove the BOM for Markdown/config/code files.
   - `UTF-16 LE BOM` or `UTF-16 BE BOM`: convert to UTF-8 unless the file must remain UTF-16 for a known consumer.
   - `invalid UTF-8`: inspect before conversion; do not guess silently.
5. Report paths, detected encoding, and recommended action.

## Safe Fix Policy

Only apply automatic fixes when the conversion is deterministic:

- Safe: remove UTF-8 BOM.
- Usually safe: convert UTF-16 with an explicit BOM to UTF-8.
- Unsafe: convert unknown legacy encodings such as GBK, Big5, Shift-JIS, Windows-1252, or mixed encodings without user confirmation.

When fixing, preserve file content and avoid changing unrelated formatting.

## OS Notes

### Windows

- Prefer explicit UTF-8 reads in PowerShell, for example: `Get-Content file.md -Encoding UTF8`.
- Avoid relying on console default code pages for interpreting file content.
- For byte-level verification, use the script rather than visual terminal output.

### macOS

- Modern macOS terminals usually default to UTF-8. If output looks wrong, verify bytes with the script instead of trusting terminal rendering.

### Linux

- Most modern Linux distributions default to UTF-8 locales. If output looks wrong, check the active locale and verify bytes with the script.

## Script Reference

`scripts/check_text_encoding.py` supports:

- Recursive scan of common text extensions.
- Strict UTF-8 validation.
- Detection of UTF-8 BOM and UTF-16 BOM.
- Optional JSON output with `--json`.
- Optional deterministic fixes with `--fix-safe`.
- Optional extension filters with `--include-ext`.
- Directory ignores with `--ignore-dir`.
- CI-style failure with `--fail-on-warn`.

Keep the dependency surface minimal. Do not add external encoding detection libraries unless the user explicitly asks for best-effort legacy encoding identification.
