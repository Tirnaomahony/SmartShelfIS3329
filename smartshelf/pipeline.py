from smartshelf.data_processing import DataProcessor
from smartshelf.data_storage import DataStorage
from smartshelf.forecasting import get_forecaster
from smartshelf.reorder import ReorderService
from smartshelf.stock_risk import StockRiskService

class ForecastPipeline:
    def __init__(self, store=None, processor=None, forecaster=None, risk=None, reorder=None):
        self.store = store or DataStorage()
        self.processor = processor or DataProcessor()
        self.forecaster = forecaster or get_forecaster()
        self.risk = risk or StockRiskService()
        self.reorder = reorder or ReorderService()

    def run(self, days: int = 3):
        products = self.store.get_products()
        sales = self.store.get_sales()
        stock = self.store.get_stock()

        errors = self.processor.validate(products, sales, stock)
        if errors:
            return {"errors": errors, "rows": []}
        sales = self.processor.prepare_sales(sales)
        predictions = self.forecaster.forecast(sales, days=days)
        stock_lookup = dict(zip(stock["product_id"], stock["current_stock"]))


        rows = []
        for _, product in products.iterrows():
            product_id = product["product_id"]
            demand = predictions.get(product_id, 0.0)
            current = int(stock_lookup[product_id])
            rows.append({
                "product_id": product_id,
                "name": product["name"],
                "category": product["category"],
                "current_stock": current,
                "predicted_demand": demand,
                "risk": self.risk.assess(demand, current),
                "reorder_quantity": self.reorder.suggest(demand, current),
            })

        rows.sort(key=lambda r: r["risk"] !="High")
        return {"errors": [], "rows": rows,
                "source": getattr(self.forecaster, "source", None),
                "warning": getattr(self.forecaster, "warning", None),}



