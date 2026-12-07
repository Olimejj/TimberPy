#!/usr/bin/env bash
# Check a project's scripts with Ren'Py lint, without needing a display.
#
#   scripts/lint.sh            # lint the launcher
#   scripts/lint.sh tutorial   # lint another project in the SDK folder
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RENPY_VERSION="$(sed -n 's/^RENPY_VERSION="\(.*\)"/\1/p' "$ROOT/scripts/fetch-sdk.sh")"
SDK_DIR="$ROOT/vendor/renpy-$RENPY_VERSION-sdk"
PROJECT="${1:-launcher}"

# Always run fetch-sdk: it only downloads when needed, and it refreshes the
# links so the SDK uses this checkout's launcher/, gui/ and tutorial/.
"$ROOT/scripts/fetch-sdk.sh" >/dev/null

export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
exec "$SDK_DIR/renpy.sh" "$SDK_DIR/$PROJECT" lint
