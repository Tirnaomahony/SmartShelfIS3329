import pandas as pd
from .interface import DemandForecaster

class SklearnForecaster(DemandForecaster):
    def forecast(self, sales: pd.DataFrame, days: int = 3) -> dict[str, float]:
        raise NotImplementedError

