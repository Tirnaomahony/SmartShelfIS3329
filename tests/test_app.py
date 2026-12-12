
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
    assert rows["A"]["reorder_quantity"] == 28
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

def test_forecast_page_uses_ai_model():
    client = create_app().test_client()
    page = client.get("/forecast?generate=1").get_data(as_text=True)
    assert "Forecast source: <strong>AI model</strong>" in page
    assert "AI-generated estimate" in page


def test_reorder_page_lists_products_and_review_notice():
    client = create_app().test_client()
    page = client.get("/reorder").get_data(as_text=True)
    assert "Milk" in page
    assert "Review recommendations before placing orders" in page

def test_demo_bad_data_shows_errors_not_forecast():
    client = create_app().test_client()
    page = client.get("/forecast?generate=1&demo=bad_data").get_data(as_text=True)
    assert "no forecast was generated" in page
    assert "units_sold must be a number of 0 or more" in page
    assert "real date" in page


def test_demo_ai_crash_falls_back_and_warns():
    client = create_app().test_client()
    page = client.get("/forecast?generate=1&demo=ai_crash").get_data(as_text=True)
    assert "The AI forecast failed" in page
    assert "Forecast source: <strong>7-day average</strong>" in page
    assert "Milk" in page


def test_demo_ai_nonsense_is_not_shown():
    client = create_app().test_client()
    page = client.get("/forecast?generate=1&demo=ai_nonsense").get_data(as_text=True)
    assert "looked unrealistic" in page
    assert "-40" not in page