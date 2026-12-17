"""Plotly chart builders. Each returns a figure so the UI and tests can reuse it."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def histogram(df: pd.DataFrame, column: str) -> go.Figure:
    return px.histogram(df, x=column, nbins=30, title=f"Distribution of {column}")


def top_categories(df: pd.DataFrame, column: str, top_n: int = 15) -> go.Figure:
    counts = (
        df[column]
        .astype(str)
        .value_counts()
        .head(top_n)
        .rename_axis("value")
        .reset_index(name="count")
    )
    return px.bar(counts, x="value", y="count", title=f"Top {top_n} values in {column}")


def scatter(df: pd.DataFrame, x: str, y: str, color: str | None = None) -> go.Figure:
    return px.scatter(df, x=x, y=y, color=color, opacity=0.7, title=f"{y} vs {x}")


def correlation_heatmap(df: pd.DataFrame) -> go.Figure:
    corr = df.select_dtypes("number").corr().round(2)
    return px.imshow(
        corr,
        text_auto=True,
        zmin=-1,
        zmax=1,
        color_continuous_scale="RdBu_r",
        title="Correlation matrix",
    )
