"""Column-level and dataset-level profiling for DataFrames."""

from __future__ import annotations

import pandas as pd


def infer_kind(series: pd.Series) -> str:
    """Classify a column as numeric, boolean, datetime, categorical, text, or empty."""
    if pd.api.types.is_bool_dtype(series):
        return "boolean"
    if pd.api.types.is_numeric_dtype(series):
        return "numeric"
    if pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"
    non_null = series.dropna()
    if non_null.empty:
        return "empty"
    unique_ratio = non_null.nunique() / len(non_null)
    avg_len = non_null.astype(str).str.len().mean()
    if unique_ratio > 0.5 and avg_len > 30:
        return "text"
    return "categorical"


def dataset_overview(df: pd.DataFrame) -> dict[str, float | int]:
    """High-level numbers shown as metric cards."""
    cells = df.size
    missing_cells = int(df.isna().sum().sum())
    return {
        "rows": len(df),
        "columns": df.shape[1],
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells_pct": round(100 * missing_cells / cells, 2) if cells else 0.0,
        "memory_mb": round(df.memory_usage(deep=True).sum() / 1e6, 2),
    }


def _example(series: pd.Series) -> str:
    non_null = series.dropna()
    if non_null.empty:
        return ""
    text = str(non_null.iloc[0])
    return text if len(text) <= 40 else text[:37] + "..."


def profile_columns(df: pd.DataFrame) -> pd.DataFrame:
    """One row per column: type, kind, missing values, cardinality, example."""
    n = len(df)
    rows = []
    for col in df.columns:
        s = df[col]
        missing = int(s.isna().sum())
        rows.append(
            {
                "column": col,
                "dtype": str(s.dtype),
                "kind": infer_kind(s),
                "missing": missing,
                "missing_pct": round(100 * missing / n, 2) if n else 0.0,
                "unique": int(s.nunique(dropna=True)),
                "example": _example(s),
            }
        )
    return pd.DataFrame(rows)


def numeric_summary(df: pd.DataFrame) -> pd.DataFrame:
    numeric = df.select_dtypes("number")
    if numeric.empty:
        return pd.DataFrame()
    return numeric.describe().T.round(2)


def find_warnings(df: pd.DataFrame, profile: pd.DataFrame) -> list[str]:
    """Human-readable data-quality issues."""
    warnings = []
    dupes = int(df.duplicated().sum())
    if dupes:
        warnings.append(f"{dupes:,} duplicate rows found.")
    for row in profile.itertuples(index=False):
        if row.missing_pct >= 50:
            warnings.append(f"'{row.column}' is {row.missing_pct}% empty.")
        if row.unique == 1:
            warnings.append(f"'{row.column}' has one distinct value, so it adds little signal.")
    return warnings
