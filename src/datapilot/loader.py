"""Turn an uploaded CSV into a clean DataFrame, with guard rails."""

from __future__ import annotations

from typing import IO

import pandas as pd

MAX_ROWS = 500_000


class DataLoadError(ValueError):
    """Raised when a file cannot be turned into a usable table."""


def clean_column_names(columns: pd.Index) -> list[str]:
    """Strip whitespace and give blank or auto-named headers a readable name."""
    cleaned = []
    for i, name in enumerate(columns, start=1):
        text = str(name).strip()
        if not text or text.startswith("Unnamed:"):
            text = f"column_{i}"
        cleaned.append(text)
    return cleaned


def load_csv(source: IO[bytes], *, max_rows: int = MAX_ROWS) -> pd.DataFrame:
    """Parse a CSV stream, reading at most max_rows + 1 rows to detect oversize files."""
    try:
        df = pd.read_csv(source, nrows=max_rows + 1)
    except pd.errors.EmptyDataError as exc:
        raise DataLoadError("The file is empty.") from exc
    except (pd.errors.ParserError, UnicodeDecodeError) as exc:
        raise DataLoadError(f"Could not parse this file as CSV: {exc}") from exc

    if len(df) > max_rows:
        raise DataLoadError(f"File has more than {max_rows:,} rows. Please sample it first.")
    if df.shape[1] == 0:
        raise DataLoadError("No columns found in the file.")

    df.columns = clean_column_names(df.columns)
    return df
