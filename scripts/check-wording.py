#!/usr/bin/env python3
"""Check that every `old` string in timberpy_wording.rpy exists in the launcher.

A translation whose `old` text doesn't match an upstream string exactly does
nothing, silently. Run this after editing the wording or merging a new
Ren'Py version:

    python3 scripts/check-wording.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GAME = ROOT / "launcher" / "game"
WORDING = GAME / "timberpy_wording.rpy"

STRING = r'"((?:[^"\\]|\\.)*)"'

olds = re.findall(r'^\s*old ' + STRING, WORDING.read_text(encoding="utf-8-sig"), re.M)

# Search for the quoted text itself; a regex over whole files can get out of
# step on stray quote characters.
upstream = "\n".join(
    path.read_text(encoding="utf-8-sig")
    for path in GAME.glob("*.rpy")
    if not path.name.startswith("timberpy_"))

missing = [s for s in olds if '"' + s + '"' not in upstream]
dupes = sorted({s for s in olds if olds.count(s) > 1})

for s in missing:
    print("NOT FOUND in launcher:", s)
for s in dupes:
    print("DUPLICATE old:", s)

print(f"{len(olds)} strings checked, {len(missing)} missing, {len(dupes)} duplicated.")
sys.exit(1 if missing or dupes else 0)
