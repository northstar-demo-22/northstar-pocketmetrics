# Changelog

## Unreleased
- Initial parser: `$1,234.56` and `-$12.00`, invalid input raises `ValueError`.

## v0.1.0
- Support parenthesized refund amounts like `($1,234.56)`.
- CI: test matrix across Python 3.10-3.12 with pip caching and tagged release deploy.
