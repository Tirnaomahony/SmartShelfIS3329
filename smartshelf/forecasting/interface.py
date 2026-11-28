from abc import ABC, abstractmethod
import pandas as pd

class DemandForecaster(ABC):
    @abstractmethod
    def forecast(self, sales:pd.DataFrame, days: int = 3) -> dict[str, float]:
        pass