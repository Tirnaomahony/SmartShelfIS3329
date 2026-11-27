import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

DATA_DIR = Path(__file__).resolve().parent / "data"

PRODUCTS = [
    ("P001", "Milk", "Dairy", 30, 70),
    ("P002", "Bread", "Bakery", 25, 90),
    ("P003", "Butter", "Dairy", 8, 40),
    ("P004", "Eggs", "Dairy", 12, 20),
    ("P005", "Bananas","Fruit & Veg",15, 60),
    ("P006", "Crisps", "Ambient", 6, 35),
    ("P007", "Water", "Drinks", 20, 45),
    ("P008", "Cereal", "Ambient", 4, 25)
]

START = date(2026, 10,1)
DAYS = 28

def main():
    DATA_DIR.mkdir(exist_ok=True)

    with open(DATA_DIR / "products.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["product_id", "name","category"])
        for pid, name, cat in PRODUCTS:
            w.writerow([pid, name, cat])

    with open(DATA_DIR / "stock.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["product_id", "current_stock"])
        for pid, name, cat in PRODUCTS:
            w.writerow([pid, name, cat])

    with open(DATA_DIR / "sales.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date","product_id", "units_sold"])
        for day in range(DAYS):
            d = START + timedelta(days=day)
            weekend = d.weekday() >= 5
            for pid, _, _, avg, _ in PRODUCTS:
                units = avg * (1.3 if weekend else 1.0) + random.randint(-3, 3)
                w.writerow([d.isoformat(), pid, max(0, round(units))])

    print("Synthetic data written", DATA_DIR)

if __name__ == "__main__":
    main()


