import pandas as pd
from .interface import DemandForecaster

class MockForecaster(DemandForecaster):
    def __init__(self, recent_days: int = 7):
        self.recent_days = recent_days

    def forecast(self, sales: pd.DataFrame, days: int = 3) -> dict[str,float]:
        result = {}
        for product_id, rows in sales.groupby("product_id"):
            recent = rows.sort_values("date").tail(self.recent_days)
            daily_average = recent["units_sold"].mean()
            result[product_id] = round(float(daily_average) * days, 1)
        return result

