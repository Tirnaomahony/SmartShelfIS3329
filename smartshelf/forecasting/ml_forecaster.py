import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

from .interface import DemandForecaster


def make_features(units, dates):
    x, y = [], []
    for i in range(7,len(units)):
        x.append([dates[i].dayofweek, np.mean(units[i - 7:i]), units[i - 7]])
        y.append(units[i])
    return x, y

class SklearnForecaster(DemandForecaster):
    def forecast(self, sales: pd.DataFrame, days: int = 3) -> dict[str, float]:
        result = {}
        for product_id, rows in sales.groupby('product_id'):
            rows = rows.sort_values("date")
            units = [float(u) for u in rows['units_sold']]
            dates = list(rows["date"])

            x, y = make_features(units, dates)
            model = RandomForestRegressor(n_estimators=100, random_state=0)
            model.fit(x, y)

            total = 0.0

            for _ in range(days):
                next_date = dates[-1] + pd.Timedelta(days=1)
                prediction = float(model.predict([[next_date.dayofweek, np.mean(units[-7]), units[-7]]])[0])
                total += prediction
                units.append(prediction)
                dates.append(next_date)

            result[product_id] = round(total, 1)
        return result

