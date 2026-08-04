#!/usr/bin/env python3
"""Validate the distributable English and Chinese workspace templates."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / "template"
CN = ROOT / "template-cn"

TEXT_SUFFIXES = {
    ".css",
    ".html",
    ".js",
    ".json",
    ".md",
    ".py",
    ".toml",
    ".txt",
    ".yaml",
    ".yml",
}
TEXT_NAMES = {".gitignore", ".gitkeep", "LICENSE"}

EXPECTED_TOP_LEVEL = {
    EN: {".agents", "data", "memory", "projects", "reference", "report", "AGENTS.md"},
    CN: {".agents", "数据", "工作区", "记忆", "资料", "成果", "AGENTS.md"},
}

EXPECTED_FILES = {
    EN: {
        "AGENTS.md",
        ".agents/docs/agent-skills-specification.md",
        ".agents/skills/README.md",
        ".agents/skills/check-text-encoding/SKILL.md",
        ".agents/skills/check-text-encoding/scripts/check_text_encoding.py",
        "memory/INDEX.md",
        "memory/blockers.md",
        "memory/decisions.md",
        "memory/milestones.md",
        "memory/priorities.md",
        "data/code/.gitkeep",
        "data/image/.gitkeep",
        "data/video/.gitkeep",
        "data/misc/.gitkeep",
        "projects/.gitkeep",
        "reference/confidential/.gitkeep",
        "reference/minutes/.gitkeep",
        "reference/private/.gitkeep",
        "reference/public/.gitkeep",
        "report/.gitkeep",
    },
    CN: {
        "AGENTS.md",
        ".agents/docs/agent-skills-specification.md",
        ".agents/skills/README.md",
        ".agents/skills/check-text-encoding/SKILL.md",
        ".agents/skills/check-text-encoding/scripts/check_text_encoding.py",
        "记忆/索引.md",
        "记忆/阻塞问题.md",
        "记忆/决策.md",
        "记忆/里程碑.md",
        "记忆/优先级.md",
        "数据/代码资料/.gitkeep",
        "数据/图片资料/.gitkeep",
        "数据/视频资料/.gitkeep",
        "数据/其他资料/.gitkeep",
        "工作区/.gitkeep",
        "资料/保密资料/.gitkeep",
        "资料/会议记录/.gitkeep",
        "资料/个人笔记/.gitkeep",
        "资料/公开资料/.gitkeep",
        "成果/.gitkeep",
    },
}

ROOT_REQUIRED_FILES = {
    ".github/workflows/validate.yml",
    ".gitignore",
    "AGENTS.md",
    "LICENSE",
    "README.md",
    "docs/ADAPTING_TO_AGENT_APPLICATIONS.md",
    "docs/COMPATIBILITY_HISTORY.md",
    "docs/CONTEXT.md",
    "docs/CONTRIBUTING.md",
    "docs/README.zh-CN.md",
    "docs/REPOSITORY_MAINTENANCE.md",
    "docs/SECURITY.md",
    "docs/THIRD_PARTY_NOTICES.md",
    "scripts/validate_templates.py",
}

ALLOWED_SKILLS = {"check-text-encoding"}

FRONTMATTER_RE = re.compile(r"\A---\r?\n(?P<body>.*?)\r?\n---\r?\n", re.DOTALL)
NAME_RE = re.compile(r"(?m)^name:\s*(?P<value>.+?)\s*$")
DESCRIPTION_RE = re.compile(r"(?m)^description:\s*(?P<value>.+?)\s*$")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SECRET_RE = re.compile(
    r"""(?ix)
    (?:api[_-]?key|password|passwd|client[_-]?secret|access[_-]?token)
    \s*[:=]\s*
    ["'][^"'{}\s]{8,}["']
    |
    -----BEGIN\ (?:RSA|OPENSSH|EC|DSA|PGP)\ PRIVATE\ KEY-----
    """
)


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def text_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in {".git", "__pycache__"} for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in TEXT_NAMES:
            files.append(path)
    return files


def validate_utf8(errors: list[str]) -> dict[Path, str]:
    decoded: dict[Path, str] = {}
    for path in text_files():
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{relative(path)}: UTF-8 BOM is not allowed")
            raw = raw[3:]
        try:
            decoded[path] = raw.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            errors.append(f"{relative(path)}: invalid UTF-8 ({exc})")
    return decoded


def validate_structure(errors: list[str]) -> None:
    for root, expected_names in EXPECTED_TOP_LEVEL.items():
        actual_names = {path.name for path in root.iterdir()}
        if actual_names != expected_names:
            missing = sorted(expected_names - actual_names)
            extra = sorted(actual_names - expected_names)
            if missing:
                errors.append(f"{relative(root)}: missing top-level entries: {missing}")
            if extra:
                errors.append(f"{relative(root)}: unexpected top-level entries: {extra}")

        actual_files = {
            path.relative_to(root).as_posix()
            for path in root.rglob("*")
            if path.is_file()
        }
        missing_files = sorted(EXPECTED_FILES[root] - actual_files)
        extra_files = sorted(actual_files - EXPECTED_FILES[root])
        if missing_files:
            errors.append(f"{relative(root)}: missing required files: {missing_files}")
        if extra_files:
            errors.append(f"{relative(root)}: unexpected files in Core Template: {extra_files}")

    missing_root = sorted(path for path in ROOT_REQUIRED_FILES if not (ROOT / path).is_file())
    if missing_root:
        errors.append(f"repository: missing required files: {missing_root}")


def validate_skills(errors: list[str], decoded: dict[Path, str]) -> None:
    for root in (EN, CN):
        skills_root = root / ".agents" / "skills"
        skill_dirs = {
            path.name
            for path in skills_root.iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        }
        if skill_dirs != ALLOWED_SKILLS:
            errors.append(
                f"{relative(skills_root)}: expected skills {sorted(ALLOWED_SKILLS)}, "
                f"found {sorted(skill_dirs)}"
            )

        for skill_name in skill_dirs:
            skill_file = skills_root / skill_name / "SKILL.md"
            text = decoded.get(skill_file)
            if text is None:
                continue
            match = FRONTMATTER_RE.match(text)
            if not match:
                errors.append(f"{relative(skill_file)}: missing YAML frontmatter")
                continue
            frontmatter = match.group("body")
            name_match = NAME_RE.search(frontmatter)
            description_match = DESCRIPTION_RE.search(frontmatter)
            name = name_match.group("value").strip(" \"'") if name_match else ""
            description = (
                description_match.group("value").strip(" \"'")
                if description_match
                else ""
            )
            if name != skill_name:
                errors.append(
                    f"{relative(skill_file)}: name {name!r} does not match directory"
                )
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                errors.append(f"{relative(skill_file)}: invalid skill name {name!r}")
            if not 1 <= len(description) <= 1024:
                errors.append(
                    f"{relative(skill_file)}: description must be 1-1024 characters"
                )


def validate_attribution(errors: list[str], decoded: dict[Path, str]) -> None:
    for root in (EN, CN):
        path = root / ".agents" / "docs" / "agent-skills-specification.md"
        text = decoded.get(path, "")
        for marker in ("https://agentskills.io/specification", "CC BY 4.0", "2026-07-26"):
            if marker not in text:
                errors.append(f"{relative(path)}: missing attribution marker {marker!r}")


def validate_links(errors: list[str], decoded: dict[Path, str]) -> None:
    excluded = {
        EN / ".agents" / "docs" / "agent-skills-specification.md",
        CN / ".agents" / "docs" / "agent-skills-specification.md",
    }
    for path, text in decoded.items():
        if path.suffix.lower() != ".md" or path in excluded:
            continue
        for target in MARKDOWN_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean_target = target.split("#", 1)[0].strip()
            if not clean_target:
                continue
            if not (path.parent / clean_target).exists():
                errors.append(f"{relative(path)}: broken relative link {target!r}")


def validate_sensitive_content(errors: list[str], decoded: dict[Path, str]) -> None:
    for path, text in decoded.items():
        if SECRET_RE.search(text):
            errors.append(f"{relative(path)}: possible embedded credential or private key")


def main() -> int:
    errors: list[str] = []
    decoded = validate_utf8(errors)
    validate_structure(errors)
    validate_skills(errors, decoded)
    validate_attribution(errors, decoded)
    validate_links(errors, decoded)
    validate_sensitive_content(errors, decoded)

    if errors:
        print("Template validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Template validation passed: structure, UTF-8, skill metadata, "
        "attribution, links, and sensitive-content checks are clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
