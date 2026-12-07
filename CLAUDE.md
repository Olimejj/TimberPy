# timberpy

A reskin of the open-source visual novel engine **Ren'Py**, made friendlier
for **high school students** in game development classes. The name is
**TimberPy** (written "timberpy" in file and folder names; it was "timpy" at
first). Keep it easy to rename anyway: one
constant or config value, not scattered through the code.

## Goals

1. **A launcher that feels approachable for teens.** Clear wording, a clean
   modern look, less jargon. Keep the features Ren'Py already has. This is a
   reskin, not a rewrite.
2. **A great built-in tutorial.** It replaces the default tutorial and
   guide character. No anime-girl guide. Pick a neutral, friendly approach
   (for example an original non-anime character, a mascot, or a narrator
   style) and propose options before building one.
3. The tutorial teaches by doing: short steps, each ending with something the
   student made that runs. Assume students are about 14–18, have little or
   no coding experience, and are working in a classroom.

## About the person you're working with

- Teaches game development. Knows Python fairly well. New to Ren'Py internals.
- Explain Ren'Py-specific concepts (screen language, ATL, the launcher being
  a Ren'Py project itself, etc.) briefly when they first come up.

## Environment: read this

- You are in a rootless Podman container. The project is mounted at
  `/workspace`. See the container rules you were given separately and follow
  them.
- **There is no display.** You can't open the launcher or play the game.
  The user tests visually on the host. When a change needs checking by eye,
  say exactly what to open and what to look for.
- Use Ren'Py's `lint` (run headless, e.g. with `SDL_VIDEODRIVER=dummy` and
  `SDL_AUDIODRIVER=dummy` if needed) to check scripts after changes. Get it
  working early.
- Tools you install during a session don't persist after it ends. If
  something is needed every time, tell the user so it can be added to the
  container image.

## How to work

- **Start by surveying, not changing.** First session: figure out how best
  to bring Ren'Py into this repo (upstream source from GitHub vs the
  prebuilt SDK, and how the user will run it on the host for testing). Map
  where the launcher UI, theme/GUI settings and the tutorial live. Then
  propose a plan and wait for approval.
- Keep our changes easy to tell apart from upstream Ren'Py, so upstream
  updates can be merged later. Note in this file where our changes live once
  that's decided.
- Small, reviewable steps. Commit after each working step with a clear
  message. Ask before deleting large amounts of upstream code or rewriting
  history.
- Check licensing: Ren'Py is mostly MIT, but bundled libraries, fonts and
  art may differ. Keep a `LICENSES.md` noting what we kept, replaced or
  added. Don't reuse the default tutorial art or character.
- Original art isn't available yet. Use simple placeholders and keep a list
  of art that's needed.

## Repo layout (where our changes live)

- Branch `upstream`: untouched copies of the Ren'Py SDK folders we modify
  (`launcher/`, `gui/`) plus `LICENSE-renpy.txt`. See `UPSTREAM.md`.
- Branch `main`: our work, merged on top of `upstream`.
- Our own files: `launcher/game/timberpy_*.rpy`, `scripts/`, `tutorial/`
  (to come), and the docs at the repo root.
- Edits to upstream files are marked with a `# timberpy:` comment, so
  `git diff upstream main` and grep both show them.
- The product name lives in `launcher/game/timberpy_brand.rpy`
  (`TIMBERPY_NAME`).
- The SDK itself is not committed: `scripts/fetch-sdk.sh` downloads the pinned
  version into `vendor/` (gitignored) and symlinks our folders into it.
- Launcher colors and fonts: `launcher/game/timberpy_theme.rpy` (runs right
  after upstream `style.rpy` and replaces its Default and Dark colors).
- Launcher wording: `launcher/game/timberpy_wording.rpy`, which uses a
  `translate None strings:` block to replace upstream English text without
  editing the screens. Run `scripts/check-wording.py` after changing it or
  merging a Ren'Py update; an `old` string that doesn't match does nothing.
- `gui/game/script.rpy` (the starter script copied into every new game) is
  fully replaced with a T-Wolf version. It has no `# timberpy:` marker
  because students see it.
- Tutorial: `tutorial/` is our own Ren'Py project (linked into the SDK by
  `fetch-sdk.sh`; the launcher finds it by the folder name). Lessons are
  `lesson_NN.rpy`; example code shown on screen lives in `game/examples/`
  (a lint hook checks each one exists). UI in `tutorial_ui.rpy`. Names in
  `brand.rpy`, plus `config.name` in `options.rpy`.
- `scripts/check-examples.sh` lints every complete example
  (`examples/*_full.txt`) inside a fresh new game. Run it after editing
  examples.
- Placeholder art: `scripts/make-placeholders.py` writes SVGs into
  `tutorial/game/images/` (T-Wolf) and `tutorial/game/starter_pack/images/`.
  `scripts/make-sounds.py` synthesizes `starter_pack/audio/`. The starter
  pack is what students copy into their own games (Lessons 7 and 9); the
  tutorial loads it under the same names (`starter_pack.rpy`).
- When deleting an `.rpy` file, also delete its `.rpyc`: Ren'Py still loads
  a compiled file whose source is gone.
- The game can't be *run* headless in the container (it waits for a
  display); only lint works. Screens must be checked by eye on the host.
- Launcher presents itself as TimberPy: `TIMBERPY_HIDE_RENPY_LINKS` (in
  `timberpy_brand.rpy`) hides the Ren'Py website/sponsor footer links via
  marked edits in `interface.rpy` and `preferences.rpy`; the footer's About
  label is set in `interface.rpy`. Ren'Py's own `NO_LAUNCHER_LINKS` opt-out
  and the web-docs preference keep working. Ren'Py is credited on About
  (`about.rpy`, marked).
- Ren'Py's self-updater is off: `launcher/game/timberpy_no_update.rpy`.
- Lint: `scripts/lint.sh [project]`. Run on host: `scripts/run.sh`.

## Decisions log

Record decisions here as they're made (date, decision, why).

- 2026-12-07: project started; working name "timpy".
- 2026-12-07: renamed from "timpy" to **timberpy**.
- 2026-12-07: the tutorial guide is an original **timber wolf** mascot (the
  school's mascot). For now the wolf is also the narrator, so the tutorial
  has a single guide voice. Placeholder art until real art is available.
- 2026-12-07: the wolf is called **"T-Wolf"** for now (placeholder; keep the
  name in one constant).
- 2026-12-07: platforms: the teacher tests on **macOS**; students use
  **Windows** at school and likely **Linux** at home. Scripts and instructions
  must work on all three.
- 2026-12-07: build on the prebuilt Ren'Py 8.6.2 SDK (runs on Windows, macOS
  and Linux without compiling) rather than GitHub source. Pristine upstream
  files are kept on the `upstream` branch for merging updates.
- 2026-12-07: launcher wording changes go through Ren'Py's translation
  system (`translate None strings`) rather than editing upstream screens,
  so upstream updates merge cleanly. Ren'Py terms students will learn
  (labels, screens, file names) are kept.
- 2026-12-07: Ren'Py's built-in updater is disabled; it would replace the
  timberpy launcher with upstream. Students update by getting a new timberpy
  download.
- 2026-12-07: tone and theme. The goal is a **Timber Wolf themed reskin**,
  not a rewrite; the teacher likes Ren'Py. Remove the anime / romance feel:
  the tutorial and the example demo should be **funny and relevant to high
  schoolers**, never romantic ("lovey-dovey"). The upstream demo "The
  Question" (a romance) will be replaced by our own example game as well as
  the tutorial.
- 2026-12-07: display name is spelled **TimberPy**. The launcher identifies
  itself as TimberPy: footer is Documentation / About TimberPy / settings /
  quit; no Ren'Py website or sponsor links there. About credits Ren'Py with
  a thank-you line and an optional "Support the original project" link.
  (Requested by the teacher via the Codex review; approved by the teacher.)
- 2026-12-07: students are mostly Python programmers, so the tutorial gets
  to Python early. Lesson order: 0 Meet T-Wolf, 1 Say Something, 2 Who's
  Talking?, 3 Make a Choice, 4 Python in Your Story, 5 Python Power Tools
  (blocks, functions, renpy.random, a mini-game), then 6 Oops! Fixing
  Mistakes, 7 Set the Scene, 8 Lights Camera Action, 9 Sound On, 10 Make
  It Yours, 11 Share It.
- 2026-12-07: all 12 tutorial lessons written (0-11). Ends with a
  certificate once every lesson is done. Starter pack (raccoon Jordan, owl
  Sam, school backgrounds, synthesized sounds) is original placeholder
  content students may use in their games.
