# SmartShelf - Deliverable 3

SmartShelf is an application built to help small independent retailers, reduce product shortages and improve inventory management. 
It predicts demand for each product over the following 3 days, flags products at high or low risk of running out of stock. 
It also suggests how many units to reorder of the product.

## Deliverable 2
Every component from the Deliverable 1 design is in place and connected through defined interfaces.
In D2 the forecasting component was a mock (average daily sales over the last 7 days, multiplied by 3).
All data used is synthetic.

## Deliverable 3
D3 builds on D2: the structure, components and interfaces are the same.
- The forecasting component is now a real machine learning model (scikit-learn Random Forest).
- The D2 `MockForecaster` is kept as the backup, used if the AI fails, and as the baseline to compare the model against.
- `BackupForecast` handles AI failure. If the model crashes, gives unrealistic numbers or there is not enough sales history, the 7-day average backup is used and a warning is shown.
- The synthetic data now covers more days, so the model has enough history to learn from.
- Data validation now also checks that every sale date is a real date.
- A Demo page shows how the app handles bad data, an AI crash and unrealistic AI output.

### Change since Deliverable 2: safety buffer
The 10% safety buffer on reorder quantities, removed in D2, was added back in D3. Once the real ML model replaced the mock,
forecasts became estimates that can be too low, so the buffer reduces the risk of running out of stock.
Two test expectations were updated to match (20 → 23 and 25 → 28).


# 1. Install
Needs Python 3.10 or newer 

```bash
pip install -r requirements.txt
```

# 2. Run

```bash
python app.py
```

Open <http://127.0.0.1:5000> in a browser. 
The app has 5 pages:
1. Dashboard - Shows the total products, products at risk, products needing attention.
2. Inventory - Every product with its category and current stock.
3. Forecast - By clicking Generate Forecast, you can see the predicted 3-day demand, current stock and risk levels, and whether the forecast came from the AI model or the 7-day average ('Backup_forecaster')
4. Reorder - Suggested reorder quantity for each product that needs ordering.
5. Demo - Buttons that trigger bad data, an AI crash and unrealistic AI output, to show how the app responds safely.



# 3. Test
From the project folder:

```bash
pytest -v
```

All tests should pass 

# Project Structure 
Project structure (matches the D1 architecture diagram)

Folder / file	                                    D1 component	                                 Label
templates/ (base.html + five pages)	                User Interface	                                 Simplified
app.py	                                            API Gateway	                                     Simplified (Flask routes)
demo.py                                             Demo Scenarios                                   Built (for demonstration only)
smartshelf/data_storage/storage.py	                Data Storage	                                 Simplified (CSV files, not PostgreSQL)
smartshelf/data_processing/data_processor.py	    Data Processing Service	                         Simplified (includes data validation)
smartshelf/forecasting/	                            Demand Forecasting Model	                     Mocked in D2 → Built in D3
smartshelf/stock_risk/	                            Out of Stock Risk Service	                     Simplified
smartshelf/reorder/	                                Reorder Recommendation Service	                 Simplified
smartshelf/pipeline.py	                            Message Queue	                                 Simplified (direct function calls)
smartshelf/till_system/	                            Till System	                                     Deferred (interface only)
—	                                                Supplier Integration	                         Mocked (retailer orders manually)
data/	                                            Synthetic sales, stock product data	and bad sales
tests/	                                            pytest tests, one file per component


# Risk Rule:
A product is High risk if predicted 3-day demand is more than current stock.
# Reorder Rule:
Predicted demand plus a 10% saftey buffer, minus current stock, rounded up and not below 0.

# Swapping the mock for the real model
In D3 the mock was replaced by the real model by changing one line in `smartshelf/forecasting/__init__.py`
(`MockForecaster()` → `SklearnForecaster()`). No other component needed to change, because every component uses the same forecasting interface.

# Notes
- No passwords are used
- No real personal or shop data was used - all synthetic data.  

# AI
Ai was used in this project. See the GenAI Declaration in Deliverable 3 report. 

# Repository
https://github.com/Tirnaomahony/SmartShelfIS3329



