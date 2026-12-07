#!/usr/bin/env bash
# Lint every complete example script in the tutorial.
#
# Examples named *_full.txt in tutorial/game/examples/ are whole script.rpy
# files a student might copy. Each one is dropped into a fresh new game
# (made from our gui/ template, with the starter pack copied in) and run
# through Ren'Py lint. Any problem
# lint reports in script.rpy fails the check.
#
#   scripts/check-examples.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RENPY_VERSION="$(sed -n 's/^RENPY_VERSION="\(.*\)"/\1/p' "$ROOT/scripts/fetch-sdk.sh")"
SDK_DIR="$ROOT/vendor/renpy-$RENPY_VERSION-sdk"
"$ROOT/scripts/fetch-sdk.sh" >/dev/null

export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# Keep test saves out of the real Ren'Py save folders (and work where the
# home folder is read-only).
SAVES="$WORK/saves"
GAME="$WORK/example_game"
mkdir -p "$GAME/game"
"$SDK_DIR/renpy.sh" "$SDK_DIR/launcher" generate_gui "$GAME" --start --template "$ROOT/gui" >/dev/null 2>&1

# Students copy the starter pack into their game's images and audio folders
# (Lesson 7), so examples can use those pictures and sounds.
cp "$ROOT"/tutorial/game/starter_pack/images/* "$GAME/game/images/"
cp "$ROOT"/tutorial/game/starter_pack/audio/* "$GAME/game/audio/"

status=0
for ex in "$ROOT"/tutorial/game/examples/*_full.txt; do
    cp "$ex" "$GAME/game/script.rpy"
    rm -f "$GAME/game/script.rpyc"
    rc=0
    out="$("$SDK_DIR/renpy.sh" "$GAME" --savedir "$SAVES" lint 2>&1)" || rc=$?
    problems="$(printf '%s\n' "$out" | grep -E 'game/script\.rpy|Error|Exception' || true)"
    if [ "$rc" -ne 0 ]; then
        echo "FAIL $(basename "$ex") (lint exited with status $rc)"
        printf '%s\n' "$out" | tail -n 15 | sed 's/^/    /'
        status=1
    elif [ -n "$problems" ]; then
        echo "FAIL $(basename "$ex")"
        printf '%s\n' "$problems" | sed 's/^/    /'
        status=1
    else
        echo "ok   $(basename "$ex")"
    fi
done
exit $status
