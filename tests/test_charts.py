import pandas as pd
import plotly.graph_objects as go

from datapilot import charts


def test_histogram():
    df = pd.DataFrame({"revenue": [100, 200, 300]})

    fig = charts.histogram(df, "revenue")

    assert isinstance(fig, go.Figure)


def test_top_categories():
    df = pd.DataFrame({"region": ["North", "South", "North"]})

    fig = charts.top_categories(df, "region")

    assert isinstance(fig, go.Figure)


def test_scatter():
    df = pd.DataFrame(
        {
            "x": [1, 2, 3],
            "y": [10, 20, 30],
        }
    )

    fig = charts.scatter(df, "x", "y")

    assert isinstance(fig, go.Figure)


def test_correlation_heatmap():
    df = pd.DataFrame(
        {
            "x": [1, 2, 3],
            "y": [10, 20, 30],
        }
    )

    fig = charts.correlation_heatmap(df)

    assert isinstance(fig, go.Figure)
