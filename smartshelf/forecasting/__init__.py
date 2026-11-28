from .interface import DemandForecaster
from .mock_forecaster import MockForecaster
from .ml_forecaster import SklearnForecaster

def get_forecaster():
    return MockForecaster()
