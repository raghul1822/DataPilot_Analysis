"""Reproducible synthetic data for demos and tests."""

from __future__ import annotations

import numpy as np
import pandas as pd


def make_sales_sample(n: int = 500, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    units = rng.integers(1, 20, size=n)
    base_price = rng.choice([899.0, 699.0, 449.0, 129.0], size=n)
    unit_price = base_price * rng.uniform(0.9, 1.1, size=n)
    discount = np.where(rng.random(n) < 0.3, rng.uniform(0.05, 0.25, size=n), np.nan)
    revenue = units * unit_price * (1 - np.nan_to_num(discount))
    return pd.DataFrame(
        {
            "region": rng.choice(["North", "South", "East", "West"], size=n),
            "product": rng.choice(["Laptop", "Phone", "Tablet", "Headphones"], size=n),
            "units": units,
            "unit_price": unit_price.round(2),
            "discount": np.round(discount, 3),
            "revenue": revenue.round(2),
            "returned": rng.random(n) < 0.08,
        }
    )
