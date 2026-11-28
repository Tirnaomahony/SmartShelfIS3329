import pytest
from smartshelf.data_storage import DataStorage

def test_load_all_csv_files():
    store = DataStorage()
    assert list(store.get_products().columns) == ["product_id", "name","category"]
    assert list(store.get_sales().columns) == ["date","product_id","units_sold"]
    assert list(store.get_stock().columns) == ["product_id", "current_stock"]


def test_preloaded_data_is_not_empty():
    store = DataStorage()
    assert len(store.get_products()) > 0
    assert len(store.get_sales()) > 0