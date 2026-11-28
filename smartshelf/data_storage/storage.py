from pathlib import Path
import pandas as pd

DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / 'data'

class DataStorage:
    def __init__(self, data_dir=DEFAULT_DATA_DIR):
        self.data_dir = data_dir

    def get_products(self):
        return pd.read_csv(self.data_dir / 'products.csv')

    def get_sales(self):
        return pd.read_csv(self.data_dir / 'sales.csv')

    def get_stock(self):
        return pd.read_csv(self.data_dir / 'stock.csv')
