<!-- last-reviewed: 2026-12-16 -->
# Agent guide: feed-commons

Read `CLAUDE.md` for what this repo is. This repo is public: put no hostname, IP address, vault path or key in it. Other repos pin this library by git SHA, so keep every public function, file path and package version as it is.

## Commands

- The gates: `bash scripts/gates.sh run core shell gha writing layout repo-governance logging agent-safety supply-chain`. CI runs the same list. Add `py` once the gate bundle ships its noqa check (1.3.4 omits it); the `ci` job runs ruff and pytest until then. The first run downloads the bundle pinned in `.gates-pin`.
- Install: `uv sync` (dev group included). Run anything with `uv run <command>`. Never `pip install` into the environment.
- Set up once per clone: `scripts/install-hooks.sh`. The pre-commit hook runs the gates. The pre-push hook scans history with gitleaks. Never commit with `--no-verify`.
- Add a dependency: `uv add <pkg>`, or `uv add --dev <pkg>`. Ask before adding a production dependency. Commit `uv.lock`.

## Rules

- Reuse before you write. Extend an existing function instead of adding a near copy.
- A function does one thing. Use guard clauses. Keep it under 50 lines, under 10 branches, at most 4 parameters.
- No boolean flag arguments. Two behaviors are two functions.
- Names say what a thing is or does. No `data`, `info`, `tmp`, `handle`, `process` as a whole name.
- Fail loudly: raise `PollError` with a short code. Never swallow an error. Never put a feed URL or a response body in an error.
- New code is fully typed. Public functions have a docstring line. Log with `logging.getLogger(__name__)`. No `print` in library code.
- Every behavior change ships with a test in `tests/` that fails without it.
- Fix what a tool reports. Never edit a limit or a config to make a gate pass. A one-line exception is `# noqa: CODE -- reason`.
- A shell script has `#!/usr/bin/env bash`, `set -euo pipefail` and quoted expansions, and runs on bash 3.2.
- Docs and comments are short, plain, American English. Put the point first. A comment says why.
