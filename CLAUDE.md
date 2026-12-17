<!-- last-reviewed: 2026-12-16 -->
# feed-commons

A small Python library and CLI for home-lab projects. It polls one public RSS or Atom feed over HTTPS and returns the items in one fixed shape. See `docs/CONTRACT.md` for the design rules and `README.md` for use. Python imports it, and non-Python callers (a TypeScript app) use the CLI.

## What is built

- `poll.py`: `poll` fetches, parses and normalizes one feed.
- `fetch.py`: an HTTPS-only GET with no redirects, no credentials and a 10 MB cap.
- `parse.py` and `normalize.py`: feedparser output into `NormalizedItem` dicts.
- `cli.py`: the `poll` command. It prints one JSON line.

Each submodule is extracted from a real caller, never written ahead of need. `poll` came from the feed poller in `internal-monitor-app`.

## How it differs from its siblings

`scraper-commons` holds scraping logic for sites with no feed. `api-clients-commons` holds credentialed API clients. This repo polls public, unauthenticated feeds only, with no browser automation. A feed behind bot detection is out of scope. The sibling repos never import each other.

## Remotes

`origin` is the GitHub repo `preston-bernstein/feed-commons`. The repo is public.

## Secret scan

Run `scripts/install-hooks.sh` once per clone. It points git at `.githooks/`. The pre-commit hook runs the gates, which include a gitleaks scan. The pre-push hook scans the commits you push. Both fail closed when `gitleaks` is missing. The rules are in `.gitleaks.toml`.
