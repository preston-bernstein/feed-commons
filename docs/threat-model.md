---
reviewed: 2026-12-16
---
# Threat model

This covers the `feed_commons` library and CLI. They fetch a public feed over HTTPS and return normalized items. This repo is public.

## Assets
- The caller's process and its logs: the library reads data from a server it does not control.
- Internal network services: a caller on the home network could be made to fetch an internal URL.

## Entry points / trust boundaries
- E1 The feed URL. A caller or a CLI argument supplies it.
- E2 The feed response: headers, body and entries. The remote server controls all of it.
- E3 The CLI JSON on stdout. A non-Python caller parses it.

## Threats
- T1 (E1, tampering) A non-HTTPS URL, or a URL for an internal host, makes the library fetch something it should not.
- T2 (E2, denial of service) A huge or never-ending response uses up memory or time.
- T3 (E2, spoofing) A redirect sends the fetch to another host.
- T4 (E2, information disclosure) An error message puts the feed URL or the response body into a caller's logs.
- T5 (E2, tampering) HTML in an entry reaches a caller that renders it.

## Mitigations
- T1 open: `src/feed_commons/fetch.py` accepts only `https` URLs with a host, but it does not block private addresses. A caller that takes URLs from users must filter them.
- T2 mitigated: `src/feed_commons/fetch.py` sets a request timeout, streams the body and stops at 10 MB.
- T3 mitigated: `src/feed_commons/fetch.py` sets `allow_redirects=False`, so a redirect becomes an `http_error`.
- T4 mitigated: `src/feed_commons/errors.py` has a fixed set of short codes, and the CLI prints only the code.
- T5 mitigated: `src/feed_commons/normalize.py` strips tags from the description excerpt. The title and link are not escaped, so a caller that renders them must escape them.
