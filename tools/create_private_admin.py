#!/usr/bin/env python3
"""Create the private administrator account after installing the public package.

The password is never stored in this repository: it is typed interactively or
provided via the YUR_ADMIN_PASSWORD environment variable in a private shell.
"""
from __future__ import annotations

import argparse
import getpass
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "World War" / "data" if (ROOT / "World War" / "data").exists() else ROOT / "data"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", default="20")
    parser.add_argument("--character", default="Gamemaster")
    parser.add_argument("--access", type=int, default=8)
    args = parser.parse_args()

    password = os.environ.get("YUR_ADMIN_PASSWORD") or getpass.getpass("Senha da conta administrativa: ")
    if not password:
        print("ERRO: senha vazia", file=sys.stderr)
        return 1
    if not args.account.isdigit() or not args.character.strip():
        print("ERRO: conta e personagem invalidos", file=sys.stderr)
        return 1

    accounts = DATA / "accounts"
    players = DATA / "players"
    accounts.mkdir(parents=True, exist_ok=True)
    players.mkdir(parents=True, exist_ok=True)

    account_path = accounts / f"{args.account}.xml"
    player_path = players / f"{args.character}.xml"
    if account_path.exists() or player_path.exists():
        print("ERRO: conta/personagem ja existe; remova os arquivos antigos manualmente", file=sys.stderr)
        return 1

    attr_escape = lambda value: escape(value, {'"': "&quot;"})
    account_xml = (
        '<?xml version="1.0"?>\n'
        f'<account pass="{attr_escape(password)}" type="1" premDays="999">\n'
        '  <characters>\n'
        f'    <character name="{attr_escape(args.character)}" />\n'
        '  </characters>\n'
        '</account>\n'
    )
    player_xml = (
        '<?xml version="1.0"?>\n'
        f'<player name="{attr_escape(args.character)}" account="{args.account}" sex="1" lookdir="2" '
        'exp="0" voc="0" level="1" '
        f'access="{args.access}" cap="400">\n'
        '  <spawn x="32369" y="32241" z="7" />\n'
        '  <temple x="32369" y="32241" z="7" />\n'
        '  <skull type="0" kills="0" ticks="0" absolve="0" />\n'
        '  <health now="150" max="150" food="0" />\n'
        '  <mana now="0" max="0" spent="0" />\n'
        '  <look type="75" head="0" body="0" legs="0" feet="0" />\n'
        '  <skills>\n'
        + "".join(f'    <skill skillid="{i}" level="10" tries="0" />\n' for i in range(7))
        + '  </skills>\n'
        '  <spells />\n  <deaths />\n  <inventory />\n  <depots />\n  <storage />\n'
        '</player>\n'
    )

    ET.fromstring(account_xml)
    ET.fromstring(player_xml)
    account_path.write_text(account_xml, encoding="utf-8")
    player_path.write_text(player_xml, encoding="utf-8")
    os.chmod(account_path, 0o600)
    print(f"CRIADO: {account_path}")
    print(f"CRIADO: {player_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
