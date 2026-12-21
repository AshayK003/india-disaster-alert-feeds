# Methodology

## Status meanings (data/feeds.json)

- `json-ok-N` — JSON endpoint parsed; N = items returned at check time (SACHET count legitimately varies 0→hundreds by season; 0 in calm weather is healthy, not broken).
- `http-200` — landing portal reachable. For portal/PDF sources this verifies the *source exists and serves*, never that a specific bulletin parsed.
- `reset-here` — connection reset/TLS/DNS failure *from the checking network*. IMD-family servers are intermittently reachable from many networks; treat as "unverified here", retest on yours.
- `docs-only` — documented from provider pages; probe deliberately falls back (e.g. TEWS cert-chain issue) or no stable probe URL exists.

## Classification honesty

Each entry states its real format: **JSON API**, **portal/PDF**, **app-only**, or **portal pages**. We do not upgrade a PDF bulletin to "API" in prose, and we do not list scrapers as if they were the source. Where machine access is undocumented (CWC FloodWatch backend, Mausam warning JSON), the entry says undocumented.

## Cadence & care

- One polite GET per source per weekly CI run (SACHET included — its demo script documents 15-minute consumer caching; the checker is weekly).
- Live verification on day one included parsing real payloads (SACHET alerts, USGS features), not just status codes.
- Endpoint changes (portal redesigns, new auth walls, moved bulletins) get dated notes; dead entries move sections rather than vanish.
