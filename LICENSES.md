# Licenses

timberpy is built on the Ren'Py SDK. This file records what we kept,
replaced or added. The full upstream license text is in `LICENSE-renpy.txt`
(the SDK's `LICENSE.txt`).

## Ren'Py (kept)

| Part | License | Notes |
|---|---|---|
| Ren'Py engine, launcher code, `gui/` template | MIT | Some engine parts are LGPL. Ren'Py-made games must be distributed in a way that meets the LGPL (shipping the SDK unchanged does). |
| Files Ren'Py generates for a new project (`game/gui.rpy`, `options.rpy`, `screens.rpy`, `script.rpy`, `game/gui` images) | CC0 | Students can license their games however they like. |
| Bundled libraries (SDL3, FFmpeg, Python, etc.) | Various: LGPL, Zlib, BSD, Apache 2.0, PSF | Listed in `LICENSE-renpy.txt`. We don't change them. |
| Launcher fonts: Roboto | Apache 2.0 | `launcher/game/fonts/`. Still in the repo but no longer used by our themes (Custom theme aside). |
| SDK fonts: Source Han Sans, Vazirmatn, DejaVu, Quicksand, OpenDyslexic, Twemoji | OFL 1.1 / Bitstream Vera / CC-BY 4.0 | In the SDK (`sdk-fonts/`, `renpy/common/`); not copied into this repo. |

## Replaced or not used

| Part | Why |
|---|---|
| Default tutorial (`tutorial/`, Eileen and all its art and music) | Replaced by our own tutorial with T-Wolf. Not copied into this repo, and none of its art is reused. |
| Ren'Py logo in the launcher (`launcher/game/images/logo*.png`) | To be replaced with timberpy art (see `ART-NEEDED.md`). |

## Added by timberpy

| File | License | Author |
|---|---|---|
| `launcher/game/fonts/AtkinsonHyperlegible-*.ttf` | SIL OFL 1.1 (`AtkinsonHyperlegible-OFL.txt`) | Braille Institute of America; from github.com/google/fonts |
| `launcher/game/timberpy_brand.rpy`, `scripts/` | TBD (MIT suggested, matching Ren'Py) | timberpy project |
| T-Wolf character and art | TBD: school mascot; confirm the school's terms before distributing | |
