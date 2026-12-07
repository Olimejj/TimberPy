#!/usr/bin/env bash
# Start the timberpy launcher (Linux or macOS, on the host — needs a display).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RENPY_VERSION="$(sed -n 's/^RENPY_VERSION="\(.*\)"/\1/p' "$ROOT/scripts/fetch-sdk.sh")"
SDK_DIR="$ROOT/vendor/renpy-$RENPY_VERSION-sdk"

[ -x "$SDK_DIR/renpy.sh" ] || "$ROOT/scripts/fetch-sdk.sh"

exec "$SDK_DIR/renpy.sh" "$@"
