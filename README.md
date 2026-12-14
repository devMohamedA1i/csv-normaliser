# data-csv-normaliser

Auto-detects delimiters, encodings, and BOMs, repairs ragged rows, and emits strict RFC-4180 CSV (CRLF line endings, minimal quoting). A Python package for data pipelines, data quality, and analytics that runs locally, with a test suite designed to pass completely offline.

## Problem

Exported CSVs arrive semicolon-delimited from Excel locales, Latin-1 encoded, or ragged from buggy writers. This normaliser detects and repairs all three into one predictable shape.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Normalise a messy export:

```bash
data-csv-normaliser messy.csv --output clean.csv --stats
```

3. Force a tab delimiter from stdin:

```bash
cat export.tsv | data-csv-normaliser --delimiter "\t"
```

## Architecture

Decoding tries UTF-8 (stripping BOM) then Latin-1 fallback. Delimiter detection counts candidates in the header line. Rows shorter than the header are padded, longer rows truncated, with counts reported in stats.

## Usage

```python
from data_csv_normaliser import normalise_file

clean, stats = normalise_file("messy.csv")
print(stats)
```

CLI flags: positional `input` (or `-`), `--output/-o`, `--delimiter`, and `--stats`.

## License

Apache-2.0. See [LICENSE](LICENSE).
