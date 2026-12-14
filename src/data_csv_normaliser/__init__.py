"""CSV normalisation to RFC-4180."""

from .core import decode_bytes, detect_delimiter, normalise_csv_text, normalise_file, normalise_rows

__version__ = "0.1.0"
__all__ = [
    "decode_bytes",
    "detect_delimiter",
    "normalise_csv_text",
    "normalise_file",
    "normalise_rows",
]
