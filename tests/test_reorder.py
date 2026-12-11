import pytest
from smartshelf.reorder import ReorderService


def test_reorder_covers_predicted_demand_plus_buffer():
    #need 30 + 10% buffer = 33, have 10, so order 23
    assert ReorderService().suggest(predicted_demand=30, current_stock=10) == 23

def test_reorder_without_buffer():
    assert ReorderService(safety_buffer=0).suggest(predicted_demand=30, current_stock=10) == 20

def test_small_top_up_when_stock_is_just_enough():
    #need 30 + 3 buffer = 33, have 31, so order 2 even though risk is Low
    assert ReorderService().suggest(predicted_demand=30, current_stock=31) == 2

def test_reorder_covers_predicted_demand():
    #need 30, have 10, so order 20
    assert ReorderService().suggest(predicted_demand=30, current_stock=10) ==20

def test_no_reorder_when_stock_is_full():
    assert ReorderService().suggest(predicted_demand=30, current_stock=100) == 0

def test_reorder_never_negative():
    assert ReorderService().suggest(predicted_demand=-0, current_stock=50) >= 0

def test_reorder_rounded_up():
    #need 10.5 * 1.1 = 11.55, have 0, order 12 as you can't order part of a unit
    assert ReorderService().suggest(predicted_demand=10.5, current_stock=0) == 12
