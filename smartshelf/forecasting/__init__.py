from .interface import DemandForecaster
from .mock_forecaster import MockForecaster
from .ml_forecaster import SklearnForecaster
from .backup_forecast import BackupForecast

def get_forecaster():
    return BackupForecast(primary=SklearnForecaster(), backup=MockForecaster())


