# Changelog

All notable changes to `scrapier-amazon-keyword-suggestion` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `amazon-keyword-suggestion` endpoint.

### Added

- `AmazonKeywordSuggestion` and `AsyncAmazonKeywordSuggestion`, with identical surfaces.
- `keyword_suggestion` and `keyword_suggestion_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- Accepted values exported as `LOCATION_VALUES`, so a caller can validate before spending a request.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-amazon-keyword-suggestion` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `query` for the wire's `queries`.
- `location` for the wire's `location_name`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **The envelope key holds an object, not a list.** This endpoint
answers with ``result`` as a single object of ``{query, success,
suggestions}``, so the suggestions are one level in: result =
client.keyword_suggestion("usb-c") for phrase in result["suggestions"]:
...

- It does not paginate: one request, one object.

[0.1.0]: https://github.com/devscraper-007/scrapier-amazon-keyword-suggestion/releases/tag/v0.1.0
