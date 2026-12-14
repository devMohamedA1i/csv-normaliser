"""CSV normalisation: delimiter/encoding detection and ragged-row repair."""

from __future__ import annotations

import csv
import io
from pathlib import Path


def decode_bytes(raw):
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig"), "utf-8-sig (BOM stripped)"
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("latin-1"), "latin-1 (fallback)"


def detect_delimiter(sample):
    candidates = [",", ";", "\t", "|"]
    first = sample.splitlines()[0] if sample.splitlines() else ""
    best = max(candidates, key=lambda d: first.count(d))
    return best if first.count(best) else ","


def normalise_rows(rows):
    rows = [list(r) for r in rows if any(str(c).strip() for c in r)]
    if not rows:
        return [], {"rows_out": 0, "padded": 0, "truncated": 0}
    width = len(rows[0])
    padded = truncated = 0
    out = []
    for row in rows:
        if len(row) < width:
            padded += 1
            row = row + [""] * (width - len(row))
        elif len(row) > width:
            truncated += 1
            row = row[:width]
        out.append(row)
    return out, {"rows_out": len(out), "padded": padded, "truncated": truncated}


def normalise_csv_text(text, delimiter=None):
    dialect_delim = delimiter or detect_delimiter(text)
    reader = csv.reader(io.StringIO(text), delimiter=dialect_delim)
    rows, stats = normalise_rows(list(reader))
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
    writer.writerows(rows)
    stats = dict(stats)
    stats["delimiter"] = dialect_delim
    return buffer.getvalue(), stats


def normalise_file(path):
    raw = Path(path).read_bytes()
    text, encoding = decode_bytes(raw)
    output, stats = normalise_csv_text(text)
    stats["encoding"] = encoding
    return output, stats
