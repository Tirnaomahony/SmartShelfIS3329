import pytest
from smartshelf.stock_risk import StockRiskService

risk = StockRiskService()

def test_not_enough_stock_is_high_risk():
    assert risk.assess(predicted_demand=30, current_stock=10) == "High"

def test_enough_stock_is_low_risk():
    assert risk.assess(predicted_demand=30, current_stock=50) == "Low"


def test_zero_stock_is_high_risk():
    assert risk.assess(predicted_demand=1, current_stock=0) == "High"