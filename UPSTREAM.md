# Upstream Ren'Py

This branch (`upstream`) holds **untouched** copies of the Ren'Py SDK folders
that timberpy modifies. Our changes live on `main`.

- Version: Ren'Py 8.6.2 (renpy-8.6.2-sdk.tar.bz2)
- SHA-256: 7a687929dc1db3672c92f2f2d950629ea0651dd72677d2e2fd1b59bfdbec7406
- Folders copied: `launcher/`, `gui/` (compiled `.rpyc` files and caches removed)
- `LICENSE-renpy.txt` is the SDK's `LICENSE.txt`.

To update: replace these folders with the ones from a newer SDK, commit here,
then merge `upstream` into `main`.
