class StockRiskService:
    def assess(self, predicted_demand, current_stock):
        if predicted_demand > current_stock:
            return "High"
        else:
            return "Low"
