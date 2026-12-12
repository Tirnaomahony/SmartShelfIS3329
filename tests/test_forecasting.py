import pytest
import pandas as pd
from smartshelf.data_processing import DataProcessor
from smartshelf.forecasting import DemandForecaster, MockForecaster, SklearnForecaster, get_forecaster


def test_mock_forecast_is_average_times_days(sales):
    prepared = DataProcessor().prepare_sales(sales)
    result = MockForecaster().forecast(prepared, days=3)
    assert result == {"A": 30.0, "B": 6.0} #10/days * 3 and 2/days * 3

def test_forecast_return_one_value_per_product(sales):
    prepared = DataProcessor().prepare_sales(sales)
    result = MockForecaster().forecast(prepared)
    assert set(result.keys()) == {"A", "B"}

def test_mock_give_same_answer(sales):
    prepared = DataProcessor().prepare_sales(sales)
    f = MockForecaster()
    assert f.forecast(prepared) == f.forecast(prepared)

def test_ml_forecaster_returns_forecast():
    # 60 days of sales for two products: enough history for the AI model to train on
    dates = list(pd.date_range("2026-08-01", periods=60))
    long_sales = pd.DataFrame({
        "date": dates * 2,
        "product_id": ["A"] * 60 + ["B"] * 60,
        "units_sold": [10] * 60 + [2] * 60,
    })
    result = SklearnForecaster().forecast(long_sales)
    assert len(result) == 2                          # one forecast per product
    assert all(v >= 0 for v in result.values())      # no negative demand