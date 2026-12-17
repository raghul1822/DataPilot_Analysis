import pandas as pd

from datapilot.profiler import (
    dataset_overview,
    find_warnings,
    infer_kind,
    profile_columns,
)


def sample_df():
    return pd.DataFrame(
        {
            "amount": [1.0, 2.0, None, 4.0],
            "city": ["Pune", "Chennai", "Pune", "Delhi"],
            "active": [True, False, True, True],
            "note": ["x"] * 4,
            "mostly_empty": [None, None, None, 5.0],
        }
    )


def test_infer_kind():
    df = sample_df()
    assert infer_kind(df["amount"]) == "numeric"
    assert infer_kind(df["city"]) == "categorical"
    assert infer_kind(df["active"]) == "boolean"


def test_overview_counts_duplicates():
    overview = dataset_overview(pd.DataFrame({"a": [1, 1, 2]}))
    assert overview["rows"] == 3
    assert overview["duplicate_rows"] == 1


def test_profile_reports_missing():
    profile = profile_columns(sample_df()).set_index("column")
    assert profile.loc["amount", "missing"] == 1
    assert profile.loc["amount", "missing_pct"] == 25.0


def test_warnings_flag_empty_and_constant_columns():
    df = sample_df()
    messages = find_warnings(df, profile_columns(df))
    assert any("mostly_empty" in m for m in messages)
    assert any("'note'" in m for m in messages)
