#!/usr/bin/env python3
"""Remove UTF-8 BOM and normalize trailing newlines in repo text files."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", "backup"}
SUFFIXES = {".cpp", ".h", ".lua", ".xml", ".md", ".yml", ".py", ".ps1", ".txt", ".win"}
TRAILING_NEWLINE_FILES = {
    "World War Source/devcpp/Makefile.win",
    "World War/config.lua",
}


def main() -> None:
    changed = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in SUFFIXES:
            continue
        if any(part in SKIP for part in path.relative_to(ROOT).parts):
            continue
        data = path.read_bytes()
        original = data
        if data.startswith(b"\xef\xbb\xbf"):
            data = data[3:]
        rel = path.relative_to(ROOT).as_posix()
        if rel in TRAILING_NEWLINE_FILES:
            eol = b"\r\n" if b"\r\n" in data else b"\n"
            data = data.rstrip(b"\r\n") + eol
        if data != original:
            path.write_bytes(data)
            changed.append(rel)
    print(f"NORMALIZED={len(changed)}")
    for name in changed:
        print(name)


if __name__ == "__main__":
    main()
