#!/usr/bin/env python3
"""Move player XML files that are not referenced by active accounts into archive.

This is non-destructive: files are moved from the active data/players folder into
backup/removed-active-.../players-removed.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORLD = ROOT / "World War" / "data"
ARCHIVE = ROOT / "backup" / "removed-active-20261216-054157" / "players-removed"


def main() -> None:
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    allowed: set[str] = set()
    for n in list(range(1, 8)) + [20]:
        root = ET.parse(WORLD / "accounts" / f"{n}.xml").getroot()
        for character in root.findall("./characters/character"):
            allowed.add(character.attrib["name"])

    moved = []
    for path in sorted((WORLD / "players").glob("*.xml")):
        name = ET.parse(path).getroot().attrib.get("name")
        if name in allowed and path.name == f"{name}.xml":
            continue
        destination = ARCHIVE / path.name
        if destination.exists():
            destination = ARCHIVE / f"duplicate-{path.name}"
        path.rename(destination)
        moved.append((path.name, name))

    print(f"MOVED_COUNT={len(moved)}")
    for filename, player in moved:
        print(f"{filename} -> player={player}")


if __name__ == "__main__":
    main()
