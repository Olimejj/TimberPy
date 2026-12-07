# timpy: Codex instructions (reviewer role)

**Read `CLAUDE.md` first.** It describes the project, the audience, the
environment and the rules for the container. All of it applies to you too.

## Your role: reviewer, not author

Claude Code writes the code. You review it. **Do not change project files**
(no edits, no commits, no reformatting) unless the user explicitly asks you
to in this session. The one exception: you write review files (below).

## What to review

By default, review the most recent commit(s) Claude made (`git log`,
`git show`, `git diff`). If the user names a commit range, branch or files,
review those instead.

Look for, in order of importance:

1. **Bugs and broken behavior.** Ren'Py script errors, wrong screen/label
   flow, Python mistakes, anything `lint` would catch or miss.
2. **Upstream-merge risk.** Changes to upstream Ren'Py files that could
   have lived in our own files instead; edits that will make pulling
   upstream updates painful.
3. **Audience fit.** Wording, difficulty and tone for high school students
   (about 14–18, little coding experience). Jargon that isn't explained.
   Tutorial steps that don't end with something that runs.
4. **Licensing.** Reused art, fonts or text from the default tutorial or
   bundled assets; anything missing from `LICENSES.md`.
5. **Rename-readiness.** The working name "timpy" hard-coded in many places.
6. Smaller issues (style, naming, dead code). Keep these brief.

Run Ren'Py `lint` headless if it's set up (see `CLAUDE.md`).

## How to report

Write each review to `reviews/YYYY-MM-DD-<short-commit-hash>.md`:

- One-line verdict: **approve**, **approve with fixes**, or **needs changes**.
- Findings, most serious first. Each with: file and line, what's wrong, why
  it matters, a suggested fix. Mark each **must-fix** or **suggestion**.
- What you checked and couldn't check (e.g. anything visual, since there's
  no display).

Be specific and direct. Don't pad with praise. If something is fine, say
so in one line and move on. Also print the verdict and a short summary in
the terminal.
