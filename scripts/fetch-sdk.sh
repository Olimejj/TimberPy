#!/usr/bin/env bash
# Download the pinned Ren'Py SDK into vendor/ and link timberpy's folders into it.
#
# Run from anywhere (Linux or macOS):   scripts/fetch-sdk.sh
# Then start timberpy with:             scripts/run.sh
#
# Our folders (launcher/, gui/, and later tutorial/) are symlinked into the
# SDK, so edits in the repo show up the next time the launcher starts.
set -euo pipefail

RENPY_VERSION="8.6.2"
SDK_SHA256="7a687929dc1db3672c92f2f2d950629ea0651dd72677d2e2fd1b59bfdbec7406"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENDOR="$ROOT/vendor"
SDK_DIR="$VENDOR/renpy-$RENPY_VERSION-sdk"
TARBALL="$VENDOR/renpy-$RENPY_VERSION-sdk.tar.bz2"
URL="https://www.renpy.org/dl/$RENPY_VERSION/renpy-$RENPY_VERSION-sdk.tar.bz2"

# Folders from this repo that replace the SDK's own copies.
OVERLAY=(launcher gui)
[ -d "$ROOT/tutorial" ] && OVERLAY+=(tutorial)

sha256() {
    if command -v sha256sum >/dev/null; then sha256sum "$1" | cut -d' ' -f1
    else shasum -a 256 "$1" | cut -d' ' -f1; fi
}

mkdir -p "$VENDOR"

if [ ! -x "$SDK_DIR/renpy.sh" ]; then
    if [ ! -f "$TARBALL" ] || [ "$(sha256 "$TARBALL")" != "$SDK_SHA256" ]; then
        echo "Downloading Ren'Py $RENPY_VERSION SDK..."
        curl -fL --progress-bar -o "$TARBALL.part" "$URL"
        mv "$TARBALL.part" "$TARBALL"
    fi
    if [ "$(sha256 "$TARBALL")" != "$SDK_SHA256" ]; then
        echo "Checksum mismatch for $TARBALL; refusing to extract." >&2
        exit 1
    fi
    echo "Extracting..."
    tar -xjf "$TARBALL" -C "$VENDOR"
fi

for name in "${OVERLAY[@]}"; do
    target="$SDK_DIR/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
        # Keep the SDK's own copy out of the way (never inside an older backup).
        backup="$target.upstream"
        [ -e "$backup" ] && backup="$target.old-$(date +%Y%m%d%H%M%S)"
        mv "$target" "$backup"
        echo "Moved the SDK's $name to $(basename "$backup")"
    fi
    ln -sfn "../../$name" "$target"
    echo "Linked $name -> repo"
done

echo "Ready: $SDK_DIR"
