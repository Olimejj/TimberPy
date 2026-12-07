#!/usr/bin/env bash
# Lint every complete example script in the tutorial.
#
# Examples named *_full.txt in tutorial/game/examples/ are whole script.rpy
# files a student might copy. Each one is dropped into a fresh new game
# (made from our gui/ template) and run through Ren'Py lint. Any problem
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
GAME="$WORK/example_game"
mkdir -p "$GAME/game"
"$SDK_DIR/renpy.sh" "$SDK_DIR/launcher" generate_gui "$GAME" --start --template "$ROOT/gui" >/dev/null 2>&1

status=0
for ex in "$ROOT"/tutorial/game/examples/*_full.txt; do
    cp "$ex" "$GAME/game/script.rpy"
    rm -f "$GAME/game/script.rpyc"
    out="$("$SDK_DIR/renpy.sh" "$GAME" lint 2>&1 || true)"
    problems="$(printf '%s\n' "$out" | grep -E 'game/script\.rpy|Error|Exception' || true)"
    if [ -n "$problems" ]; then
        echo "FAIL $(basename "$ex")"
        printf '%s\n' "$problems" | sed 's/^/    /'
        status=1
    else
        echo "ok   $(basename "$ex")"
    fi
done
exit $status
