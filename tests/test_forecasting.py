import pytest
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


def test_ml_forecaster_not_built_yet(sales):
    with pytest.raises(NotImplementedError):
        SklearnForecaster().forecast(sales)