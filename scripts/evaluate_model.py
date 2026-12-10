import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from smartshelf.data_processing import DataProcessor
from smartshelf.data_storage import DataStorage
from smartshelf.forecasting import MockForecaster, SklearnForecaster

TEST_DAYS = 21

store = DataStorage()
sales = DataProcessor().prepare_sales(store.get_sales())
names = dict(zip(store.get_products()["product_id"], store.get_products()["name"]))
dates = sorted(sales["date"].unique())

ml_errors = {pid: [] for pid in names}
mock_errors = {pid: [] for pid in names}

for start in range(len(dates) - TEST_DAYS, len(dates), 3):
    train = sales[sales["date"] < dates[start]]
    test = sales[(sales["date"] >= dates[start]) & (sales["date"] < dates[start] + 3 * (dates[1] - dates[0]))]
    actual = test.groupby("product_id")["units_sold"].sum()
    ml = SklearnForecaster().forecast(train, days=3)
    mock = MockForecaster().forecast(train, days =3)
    for pid in names:
        ml_errors[pid].append(abs(ml[pid] - actual[pid]))
        mock_errors[pid].append(abs(mock[pid] - actual[pid]))

print(f"{'Product': <10}{'ML error': >10}{'Mock error': >12}{'Better': >8}")
all_ml, all_mock = [],[]
for pid, name, in names.items():
    m = sum(ml_errors[pid]) / len(ml_errors[pid])
    b = sum(mock_errors[pid]) / len(mock_errors[pid])
    all_ml += ml_errors[pid]
    print(f"{name:<10}{m:>10.1f}{b:>12.1f}{'ML'if m < b else 'Mock':>8}")

m = sum(all_ml) / len(all_ml)
b = sum(all_mock) / len(all_mock)
print(f"{'ALL':<10}{m:>10.1f}{b:>12.1f}   ML error is {100 * (b - m) / b:.0f}% lower than the D2 mock")

