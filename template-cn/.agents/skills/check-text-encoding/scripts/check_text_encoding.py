#!/usr/bin/env python3
"""Check text files for portable UTF-8 encoding.

Uses only the Python standard library. The default policy is strict:
UTF-8 without BOM is portable; UTF-8 BOM and UTF-16 BOM are reported
as warnings; invalid UTF-8 is reported as an error.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Set


DEFAULT_EXTENSIONS = {
    ".bat",
    ".c",
    ".cc",
    ".cfg",
    ".cmd",
    ".cpp",
    ".cs",
    ".css",
    ".csv",
    ".h",
    ".hpp",
    ".html",
    ".ini",
    ".java",
    ".js",
    ".json",
    ".jsx",
    ".log",
    ".md",
    ".mjs",
    ".ps1",
    ".py",
    ".r",
    ".rs",
    ".sh",
    ".sql",
    ".srt",
    ".svg",
    ".toml",
    ".ts",
    ".tsx",
    ".txt",
    ".xml",
    ".yaml",
    ".yml",
}

DEFAULT_IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".tox",
    ".venv",
    "__pycache__",
    "dist",
    "node_modules",
}


@dataclass
class Result:
    path: str
    status: str
    encoding: str
    bytes: int
    action: str
    detail: str = ""


def relative_display(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root))
    except ValueError:
        return str(path)


def normalize_exts(values: Optional[Iterable[str]]) -> Set[str]:
    if not values:
        return set(DEFAULT_EXTENSIONS)
    exts = set()
    for value in values:
        for raw in value.split(","):
            ext = raw.strip().lower()
            if not ext:
                continue
            if not ext.startswith("."):
                ext = "." + ext
            exts.add(ext)
    return exts


def iter_files(paths: List[Path], include_ext: Set[str], ignore_dirs: Set[str]) -> Iterable[Path]:
    for path in paths:
        if path.is_file():
            if path.suffix.lower() in include_ext:
                yield path
            continue
        if not path.is_dir():
            continue
        for child in path.rglob("*"):
            if not child.is_file():
                continue
            if any(part in ignore_dirs for part in child.parts):
                continue
            if child.suffix.lower() in include_ext:
                yield child


def check_file(path: Path, root: Path, fix_safe: bool = False) -> Result:
    display_path = relative_display(path, root)
    data = path.read_bytes()
    size = len(data)

    if size == 0:
        return Result(display_path, "ok", "empty", size, "none")

    if data.startswith(b"\xef\xbb\xbf"):
        payload = data[3:]
        try:
            payload.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            return Result(display_path, "error", "UTF-8 BOM + invalid payload", size, "inspect manually", str(exc))
        if fix_safe:
            path.write_bytes(payload)
            return Result(display_path, "fixed", "UTF-8", len(payload), "removed BOM")
        return Result(display_path, "warn", "UTF-8 BOM", size, "remove BOM")

    if data.startswith(b"\xff\xfe"):
        try:
            text = data[2:].decode("utf-16-le", errors="strict")
        except UnicodeDecodeError as exc:
            return Result(display_path, "error", "UTF-16 LE BOM + invalid payload", size, "inspect manually", str(exc))
        if fix_safe:
            payload = text.encode("utf-8")
            path.write_bytes(payload)
            return Result(display_path, "fixed", "UTF-8", len(payload), "converted from UTF-16 LE BOM")
        return Result(display_path, "warn", "UTF-16 LE BOM", size, "convert to UTF-8")

    if data.startswith(b"\xfe\xff"):
        try:
            text = data[2:].decode("utf-16-be", errors="strict")
        except UnicodeDecodeError as exc:
            return Result(display_path, "error", "UTF-16 BE BOM + invalid payload", size, "inspect manually", str(exc))
        if fix_safe:
            payload = text.encode("utf-8")
            path.write_bytes(payload)
            return Result(display_path, "fixed", "UTF-8", len(payload), "converted from UTF-16 BE BOM")
        return Result(display_path, "warn", "UTF-16 BE BOM", size, "convert to UTF-8")

    try:
        data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        return Result(display_path, "error", "invalid UTF-8", size, "inspect or convert with confirmed source encoding", str(exc))

    return Result(display_path, "ok", "UTF-8", size, "none")


def print_table(results: List[Result]) -> None:
    if not results:
        print("No matching text files found.")
        return

    headers = ("STATUS", "ENCODING", "BYTES", "ACTION", "PATH")
    rows = [(r.status, r.encoding, str(r.bytes), r.action, r.path) for r in results]
    widths = [len(h) for h in headers]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    print("  ".join(h.ljust(widths[i]) for i, h in enumerate(headers)))
    print("  ".join("-" * widths[i] for i in range(len(headers))))
    for row in rows:
        print("  ".join(value.ljust(widths[i]) for i, value in enumerate(row)))


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description="Check text files for portable UTF-8 encoding.")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan.")
    parser.add_argument("--include-ext", action="append", help="Extensions to include, comma-separated or repeated. Example: --include-ext .md,.txt")
    parser.add_argument("--ignore-dir", action="append", default=[], help="Directory names to ignore, comma-separated or repeated.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    parser.add_argument("--fix-safe", action="store_true", help="Remove UTF-8 BOM and convert UTF-16 BOM files to UTF-8.")
    parser.add_argument("--fail-on-warn", action="store_true", help="Exit non-zero on warnings as well as errors.")
    args = parser.parse_args(argv)

    roots = [Path(p).expanduser().resolve() for p in args.paths]
    include_ext = normalize_exts(args.include_ext)
    ignore_dirs = set(DEFAULT_IGNORE_DIRS)
    for value in args.ignore_dir:
        ignore_dirs.update(part.strip() for part in value.split(",") if part.strip())

    common_root = roots[0] if len(roots) == 1 and roots[0].is_dir() else Path.cwd().resolve()
    files = sorted(set(iter_files(roots, include_ext, ignore_dirs)), key=lambda p: str(p))
    results = [check_file(path, common_root, fix_safe=args.fix_safe) for path in files]

    if args.json:
        print(json.dumps([asdict(r) for r in results], ensure_ascii=False, indent=2))
    else:
        print_table(results)
        counts = {"ok": 0, "fixed": 0, "warn": 0, "error": 0}
        for result in results:
            counts[result.status] = counts.get(result.status, 0) + 1
        print()
        print(f"Summary: ok={counts.get('ok', 0)} fixed={counts.get('fixed', 0)} warn={counts.get('warn', 0)} error={counts.get('error', 0)}")

    has_error = any(r.status == "error" for r in results)
    has_warn = any(r.status == "warn" for r in results)
    if has_error or (args.fail_on_warn and has_warn):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
