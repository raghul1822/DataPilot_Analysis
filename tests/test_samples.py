from datapilot.samples import make_sales_sample


def test_sales_sample_shape():
    df = make_sales_sample(n=100)

    assert len(df) == 100
    assert len(df.columns) == 7


def test_sales_sample_reproducibility():
    df1 = make_sales_sample(n=50, seed=42)
    df2 = make_sales_sample(n=50, seed=42)

    assert df1.equals(df2)
