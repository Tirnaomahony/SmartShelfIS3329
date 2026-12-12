import pytest
from smartshelf.data_processing import DataProcessor

processor = DataProcessor()

def test_valid_data_has_no_errors(products, sales, stock):
    assert processor.validate(products, sales, stock) == []

def test_missing_value(products, sales, stock):
    sales.loc[0, "units_sold"] = None
    errors = processor.validate(products, sales, stock)
    assert any("missing values" in e for e in errors)

def test_negative_value(products, sales, stock):
    sales.loc[0, "units_sold"] = -5
    errors = processor.validate(products, sales, stock)
    assert any("units_sold" in e for e in errors)

def test_missing_column_is_reported(products, sales, stock):
    sales = sales.drop(columns=["units_sold"])      # remove a required column
    errors = processor.validate(products, sales, stock)
    assert "Required column units_sold not found in sales" in errors


