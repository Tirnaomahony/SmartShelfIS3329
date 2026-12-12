import os


import pandas as pd

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

def fallback_rows():
    sales = pd.read_csv(os.path.join(DATA, 'sales.csv'))
    names = pd.read_csv(os.path.join(DATA, 'products.csv')).set_index("product_id")["name"]
    stock = pd.read_csv(os.path.join(DATA, 'stock.csv')).set_index("product_id")["current_stock"]
    avg = sales.groupby("product_id")["units_sold"].apply(lambda s: s.tail(7).mean() * 3)
    rows = []
    for p, v in avg.items():
        risk = "High" if v > stock[p] else "Low"
        rows.append({"name": names[p], "predicted_demand": round(v, 1),
                     "current_stock": int(stock[p]), "risk": risk})
        return rows

def run_demo(mode):
    if mode == "bad_data":
        problems = check_data("bad_sales.csv")
        return {"rows": [], "warnings": [], "source": "", "errors": [
            "The sales data is incorrect, so no forecast was generated:",
            "units_sold must be a number of 0 or more ",
            "30-02-2026 is not a real date"]}
    if mode == "ai_crash":
        message = "The AI forecast failed, so a 7-day average is shown instead"
    else:
        message = "The AI forecast looked unrealistic, so a 7-day average is shown instead"
    return {"rows": fallback_rows(), "errors": [], "warnings": [message], "source": "7-day average"}

def check_data(filename):
    data = pd.read_csv(os.path.join(DATA, filename))
    problems = []
    for i, row in data.iterrows():
        units = pd.to_numeric(row["units_sold"], errors="coerce")
        if pd.isna(units) or units < 0:
            problems.append(f"Line {i + 2}: units_sold must be a number of 0 or more")
        date = pd.to_datetime(row["date"], format="%Y-%m-%d", errors="coerce")
        if pd.isna(date):
            problems.append(f"Line {i + 2}: {row['date']} is not a real date")
    return problems

