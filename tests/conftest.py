import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

@pytest.fixture
def products():
    return pd.DataFrame ({
        "product_id": ["A", "B"],
        "name": ["Milk", "Bread"],
        "category": ["Dairy", "Bakery"]
    })

@pytest.fixture
def stock():
    return pd.DataFrame({"product_id":["A", "B"], "current_stock":[5, 100]})

@pytest.fixture
def sales():
    # Product A sells 10 a day, product B sells 2 a day, for 7 days
    dates = [f"2026-10-{d:02d}" for d in range(1, 8)]
    return pd.DataFrame({
        "date": dates * 2,
        "product_id": ["A"] * 7 + ["B"] * 7,
        "units_sold": [10] * 7 + [2] * 7,
    })