import pytest
from smartshelf.reorder import ReorderService

def test_reorder_covers_predicted_demand():
    #need 30, have 10, so order 20
    assert ReorderService().suggest(predicted_demand=30, current_stock=10) ==20

def test_no_reorder_when_stock_is_full():
    assert ReorderService().suggest(predicted_demand=30, current_stock=100) == 0

def test_reorder_never_negative():
    assert ReorderService().suggest(predicted_demand=-0, current_stock=50) >= 0

def test_reorder_rounded_up():
    #need 10.5, have 0, order 11 as you can't order a half unit 
    assert ReorderService().suggest(predicted_demand=10.5, current_stock=0) == 11

