import math

class ReorderService:
    def suggest(self, predicted_demand, current_stock):
        units_required = predicted_demand - current_stock
        if units_required <= 0:
            return 0
        return math.ceil(units_required)