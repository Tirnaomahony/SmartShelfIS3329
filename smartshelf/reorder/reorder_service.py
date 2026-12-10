import math

SAFETY_BUFFER = 0.10


class ReorderService:
    def __init__(self, safety_buffer=SAFETY_BUFFER):
        self.safety_buffer = safety_buffer

    def suggest(self, predicted_demand, current_stock):
        units_required = predicted_demand * (1 + self.safety_buffer) - current_stock
        if units_required <= 0:
            return 0
        return math.ceil(units_required)