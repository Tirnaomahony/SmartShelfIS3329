import pandas as pd

REQUIRED_COLUMNS = {
    "products": ["product_id", "name", "category"],
    "sales": ["date", "product_id", "units_sold"],
    "stock": ["product_id", "current_stock"]
}

class DataProcessor:
    def validate(self, products, sales, stock):
        errors = []
        tables = {"products": products, "sales": sales, "stock": stock}

        for table_name, table in tables.items():
            for col in REQUIRED_COLUMNS[table_name]:
                if col not in table.columns:
                    errors.append(f"Required column {col} not found in {table_name}")
        if errors:
            return errors

        for table_name, table in tables.items():
            if table.isnull().values.any():
                errors.append(f"Table {table_name} contains missing values")

        units = pd.to_numeric(sales["units_sold"], errors="coerce")
        if units.isnull().any() or (units < 0 ).any():
            errors.append("sales: units_sold must be a number of 0 or more")

        dates = pd.to_datetime(sales["date"], format="%Y-%m-%d", errors="coerce")
        if dates.isnull().any():
            errors.append(f"sales: every date must a real date")

        stock_quality = pd.to_numeric(stock["current_stock"], errors="coerce")
        if stock_quality.isnull().any() or (stock_quality < 0 ).any():
            errors.append("stock: current_stock must be a number of 0 or more")

        return errors


    def prepare_sales(self,sales,):

        sales = sales.copy()
        sales["date"] = pd.to_datetime(sales["date"])
        sales["units_sold"] = sales["units_sold"].astype(int)
        return sales.sort_values(by=["date", "units_sold"])
