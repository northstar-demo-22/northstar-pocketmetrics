# Northstar Pocketmetrics

> Synthetic demo project. All names, amounts and data are made up — this is not a work
> account and contains no real customer data.

`pocketmetrics` is a tiny helper library for turning pasted expense text into numbers.
It is deliberately small: it exists so a GitHub workflow can be demonstrated end to end.

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

## Current behaviour

| Input | Result |
| --- | --- |
| `$1,234.56` | `1234.56` |
| `-$12.00` | `-12.0` |
| `not-an-amount` | raises `ValueError` |

## Accepted amount formats

| Input | Result |
| --- | --- |
| `$1,234.56` | `1234.56` |
| `-$12.00` | `-12.0` |
| `($1,234.56)` | `-1234.56` (refund) |
| `not-an-amount` | raises `ValueError` |


See the Issues tab for planned work.
