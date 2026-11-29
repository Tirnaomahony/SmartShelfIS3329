# SmartShelf - Deliverable 2 

SmartShelf is an application built to help small independent retailers, reduce product shortages and improve inventory management. 
It predicts demand for each product over the following 3 days, flags products at high or low risk of running out of stock. 
It also suggests how many units to reorder of the product.

This is the Deliverable 2 version - Every component from the Deliverable 1 design is in place and connected through defined interfaces. 
The forecasting component is a mock interface for now. (average daily sales over the last 7 days, multiplied by 3).
The real scikit-learn model is added in Deliverable 3. 
All data used is synthetic.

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
The app has 4 pages:
1. Dashboard - Shows the total products, products at risk, products needing attention.
2. Inventory - Every product with its category and current stock.
3. Forecast - By clicking generate forecast, you can see the predicted 3-day demand, current stock and risk levels.
4. Reorder - Suggested reorder quantity for each product that needs ordering.



# 3. Test

```bash
pytest
```

All tests should pass 

# Project Structure 
Project structure (matches the D1 architecture diagram)

Folder / file	                                    D1 component	                         Label
templates/ (base.html + four pages)	                User Interface	                         Simplified
app.py	                                            API Gateway	                             Simplified (Flask routes)
smartshelf/data_storage/storage.py	                Data Storage	                         Simplified (CSV files, not PostgreSQL)
smartshelf/data_processing/data_processor.py	    Data Processing Service	                 Simplified (includes data validation)
smartshelf/forecasting/	                            Demand Forecasting Model	             Mocked in D2 → Built in D3
smartshelf/stock_risk/	                            Out of Stock Risk Service	             Simplified
smartshelf/reorder/	                                Reorder Recommendation Service	         Simplified
smartshelf/pipeline.py	                            Message Queue	                         Simplified (direct function calls)
smartshelf/till_system/	                            Till System	                             Deferred (interface only)
—	                                                Supplier Integration	                 Mocked (retailer orders manually)
data/	                                            Synthetic sales, stock and product data	
tests/	                                            pytest tests, one file per component


# Risk Rule:
A product is High risk if predicted 3-day demand is more than current stock.
# Reorder Rule:
Predicted demand minus current stock, rounded up and not below 0.

# Swapping out the mock for the real model - Deliverable 3 
1. Finish SklearnForecaster.forecast() in SmartShelf/forecasting/ml_forecaster.py
2. In SmartShelf/forecasting/__init__.py, change return MockForecaster() to return SklearnForecaster().

# Notes
- No passwords are used
- No real personal or shop data was used - all synthetic data.  

# AI
Ai was used in this project. See the GenAI Declaration in the technical Document. 

# Repository
https://github.com/Tirnaomahony/SmartShelfIS3329

# Technical Document 
see 'SmartShelf_technical_document.pdf' in the zipped file.

