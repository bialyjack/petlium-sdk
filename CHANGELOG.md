# Changelog

## 0.2.0 — 2026-12-19

- Documented language preferences, variant fallback and exact labels. Tested regional tags across all seven clients.
- Synced OpenAPI and exposed optional observed weight bounds on typed profiles. Rust callers constructing a Profile literal must supply observed_min_kg and observed_max_kg (use None when unknown).

## 0.1.0 — 2026-12-17

- Added measurements, sizes, life expectancy, life stages, coat types, eye colors and distinctive features to all seven SDKs with paginated profile results.
- Added Animal Colors to all seven clients, including category filters, breed fallback and source evidence.
- All seven clients can read the catalog without a key. An unset or empty `PETLIUM_API_KEY` omits the authorization header.
- Added TypeScript, Go, Rust, Python, PHP, Ruby and Java clients for the original seven catalog operations.
- Added shared HTTP tests, language-specific packages and independent release tags.
