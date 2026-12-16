#!/usr/bin/env python3
"""Static validation for YurOTS War 760 repository invariants."""
from __future__ import annotations

import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORLD = ROOT / "World War" / "data"


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def parse_xml(path: Path) -> ET.Element:
    return ET.parse(path).getroot()


def main() -> int:
    failures: list[str] = []
    try:
        accounts_dir = WORLD / "accounts"
        accounts = sorted((p.name for p in accounts_dir.glob("*.xml")), key=lambda n: int(Path(n).stem))
        expected_accounts = [f"{n}.xml" for n in (1, 2, 3, 4, 5, 6, 7, 20)]
        check(accounts == expected_accounts, f"unexpected accounts: {accounts}")

        for n in range(1, 8):
            root = parse_xml(accounts_dir / f"{n}.xml")
            names = [c.attrib.get("name") for c in root.findall("./characters/character")]
            check(len(names) == 25, f"account {n} has {len(names)} chars (expected 25)")

        adm = parse_xml(accounts_dir / "20.xml")
        adm_chars = [c.attrib.get("name") for c in adm.findall("./characters/character")]
        check(adm_chars == ["Gamemaster"], f"admin account chars: {adm_chars}")

        gm = parse_xml(WORLD / "players" / "Gamemaster.xml")
        check(gm.attrib.get("account") == "20", "Gamemaster account != 20")
        check(gm.attrib.get("access") == "8", "Gamemaster access != 8")

        allowed_players = {"Gamemaster"}
        for n in range(1, 8):
            root = parse_xml(accounts_dir / f"{n}.xml")
            allowed_players.update(c.attrib.get("name") for c in root.findall("./characters/character"))
        for path in (WORLD / "players").glob("*.xml"):
            root = parse_xml(path)
            name = root.attrib.get("name")
            check(name in allowed_players, f"orphan player active: {name}")
            check(path.stem == name, f"duplicate/misnamed player file active: {path.name}")
            if name != "Gamemaster":
                check(root.attrib.get("access") == "0", f"unexpected privileged player: {name}")

        for rel in ["world/map.xml", "world/thais-spawn.xml", "world/npc.xml", "world/raids.xml"]:
            p = WORLD / rel
            text = p.read_text(encoding="utf-8", errors="ignore").lower()
            check("<monster" not in text, f"{rel} contains monster spawn")
            check("<npc " not in text and "<npc>" not in text, f"{rel} contains an npc entry")

        otbm = WORLD / "world" / "thais.otbm"
        digest = hashlib.sha256(otbm.read_bytes()).hexdigest().upper()
        check(len(otbm.read_bytes()) == 796594, "thais.otbm size changed")
        check(digest == "BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA", f"thais.otbm hash changed: {digest}")

        player_src = (ROOT / "World War Source" / "devcpp" / "obj" / "player.cpp").read_text(encoding="utf-8", errors="ignore")
        check("void Player::dropLoot" in player_src, "dropLoot missing")
        check("no ML/skill downgrade on death" in player_src, "war death code not present")
        check("no exp/skill/ml loss" in player_src, "war preSave code missing")

        config = (ROOT / "World War" / "config.lua").read_text(encoding="utf-8", errors="ignore")
        check(re.search(r'diepercent\s*=\s*\{"10",\s*"0",\s*"0",\s*"0",\s*"0"\}', config), "war diepercent not configured for 10% PvP XP reward")

        workflow = (ROOT / ".github" / "workflows" / "build.yml").read_text(encoding="utf-8", errors="ignore")
        check("actions/checkout@v4" in workflow, "checkout@v4 missing")
        check("actions/upload-artifact@v4" in workflow, "upload-artifact@v4 missing")
        check("yurotswar760-windows-x64.zip" in workflow, "package zip name missing")
        check("workflow_dispatch" in workflow, "manual workflow trigger missing")
        check('Remove-Item "$stage/data/accounts/20.xml"' in workflow, "admin account not excluded from package")
        check('Remove-Item "$stage/data/players/Gamemaster.xml"' in workflow, "admin player not excluded from package")

        for rel in ["README.md", "AUDIT_REPORT.md", "docs/ADMINISTRATION.md"]:
            text = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
            check("20/20" not in text and 'pass="20"' not in text, f"admin credential leaked in {rel}")

        cmake = (ROOT / "CMakeLists.txt").read_text(encoding="utf-8", errors="ignore")
        check("WOLV_LOAD_NPC" in cmake and "omitted" in cmake, "NPC build exclusion not documented in CMake")

        source_dir = ROOT / "World War Source" / "devcpp" / "obj"
        makefile = (ROOT / "World War Source" / "devcpp" / "Makefile.win").read_text(encoding="utf-8", errors="ignore")
        check("WOLV_LOAD_NPC" not in makefile, "WOLV_LOAD_NPC still enabled in legacy Makefile")
        obj_match = re.search(r"^OBJ\s*=\s*(.*)$", makefile, re.MULTILINE)
        check(obj_match is not None, "legacy Makefile OBJ list not found")
        make_sources = {f"{name}.cpp" for name in re.findall(r"obj/([A-Za-z0-9_]+)\.o", obj_match.group(1))}
        cmake_sources_match = re.search(r"set\(SOURCES\s*(.*?)\)", cmake, re.DOTALL)
        check(cmake_sources_match is not None, "CMake SOURCES list not found")
        cmake_sources = set(re.findall(r"([A-Za-z0-9_]+\.cpp)", cmake_sources_match.group(1)))
        check(make_sources == cmake_sources, f"CMake/Makefile source drift: {sorted(make_sources ^ cmake_sources)}")
        for source in sorted(cmake_sources):
            check((source_dir / source).exists(), f"CMake source file missing: {source}")

        luascript_header = (source_dir / "luascript.h").read_text(encoding="utf-8", errors="ignore")
        check('#include "lua50_compat.h"' in luascript_header, "Lua 5.0 compatibility header not included")
        check((source_dir / "lua50_compat.h").exists(), "lua50_compat.h missing")
        houses_src = (source_dir / "houses.cpp").read_text(encoding="utf-8", errors="ignore")
        check("boost/tokenizer" not in houses_src, "obsolete boost tokenizer still used")

        print("ALL STATIC CHECKS PASSED")
        return 0
    except Exception as exc:
        failures.append(str(exc))

    for f in failures:
        print(f"FAIL: {f}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
