import io

import pandas as pd
import pytest

from datapilot.loader import DataLoadError, clean_column_names, load_csv


def test_loads_simple_csv():
    df = load_csv(io.BytesIO(b"a,b\n1,x\n2,y\n"))
    assert list(df.columns) == ["a", "b"]
    assert len(df) == 2


def test_empty_file_raises():
    with pytest.raises(DataLoadError, match="empty"):
        load_csv(io.BytesIO(b""))


def test_too_many_rows_raises():
    with pytest.raises(DataLoadError, match="more than"):
        load_csv(io.BytesIO(b"a\n1\n2\n3\n"), max_rows=2)


def test_blank_and_unnamed_headers_are_renamed():
    assert clean_column_names(pd.Index([" sales ", "Unnamed: 1"])) == ["sales", "column_2"]
