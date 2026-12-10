import math

import pandas as pd
from sklearn.decomposition import non_negative_factorization

from .interface import DemandForecaster

MIN_HISTORY_DAYS = 28

class BackupForecast(DemandForecaster):

    def __init__(self, primary:DemandForecaster,backup: DemandForecaster):
        self.primary = primary
        self.backup = backup
        self.source = None
        self.warning = None

    def forecast(self, sales:pd.DataFrame, days: int = 3) -> dict[str, float]:
        shortest = sales.groupby("product_id")["date"].nunique().min()
        if shortest < MIN_HISTORY_DAYS:
            return self._use_backup(sales, days, f"Only {shortest} days of sales history" f"(The AI model needs {MIN_HISTORY_DAYS}).")
        try:
            result = self.primary.forecast(sales, days)
        except Exception:
            return self.use_backup(sales, days, "The AI forecast failed")
        if not self._looks_sensible(result, sales, days):
            return self.use_backup(sales, days, "the AI forecast was not realistic, so it was not used")

        self.source, self.warning = "AI model", None
        return result

    def use_backup(self, sales, days, reason):
        self.source = "7 day average"
        self.warning = reason + "Showing a 7 day average instead. Make sure to check figures carefully"
        return self.backup.forecast(sales, days)

    @staticmethod
    def looks_sensible(result, sales, days):
        best_day = sales.groupby("product_id")["units_sold"].max()
        for product_id, biggest in best_day.items():
            value = result.get(product_id) if isinstance(result, dict) else None
            if value is None or not math.isfinite(value) or value < 0 or value > 3 * biggest * days:
                return False
        return True


