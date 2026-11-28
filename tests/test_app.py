
from app import create_app
from smartshelf.forecasting import DemandForecaster
from smartshelf.pipeline import ForecastPipeline

class FakeStore:
    def __init__(self, products, sales, stock):
        self.products = products
        self.sales = sales
        self.stock = stock

    def get_products(self):
        return self.products
    def get_sales(self):
        return self.sales
    def get_stock(self):
        return self.stock


class BrokenForecaster(DemandForecaster):
    def forecast(self, sales, days = 3):
        raise RuntimeError ("model unavailable")


def test_pipeline_end_to_end(products, sales, stock):
    result = ForecastPipeline(store=FakeStore(products, sales, stock)).run()
    rows = {r["product_id"]: r for r in result["rows"]}
    assert result["errors"] == []
    assert rows["A"]["risk"] == "High"
    assert rows["A"]["reorder_quantity"] == 25
    assert rows["B"]["risk"] == "Low"
    assert result["rows"][0]["product_id"] == "A"

def test_pipeline_stops_on_bad_data(products, sales, stock):
    sales.loc[0,"units_sold"] = -1
    result = ForecastPipeline(store=FakeStore(products, sales, stock)).run()
    assert result["rows"] == []
    assert result["errors"]

def test_dashboard_with_real_data():
    client = create_app().test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Products Needing Attention" in response.data
    assert b"Milk" in response.data

def test_api_return_json():
    client = create_app().test_client()
    data = client.get("/api/forecast").get_json()
    assert len(data["rows"]) == 8

def test_app_does_not_crash_when_ai_fails(products, sales, stock):
    pipeline = ForecastPipeline(store=FakeStore(products, sales, stock), forecaster=BrokenForecaster())
    client = create_app(pipeline).test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"could not be generated" in response.data

