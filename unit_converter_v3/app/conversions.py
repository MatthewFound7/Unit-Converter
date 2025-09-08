# app/conversions.py
from .constants import POUND_TO_DOLL, DOLL_TO_POUND, unit_stores

class UnitConversion:
    def __init__(self, value):
        self._value = value

    def make_calc(self, measure, from_val, to_val):
        base_first = unit_stores[measure][to_val]["from_base"]
        base_second = unit_stores[measure][from_val]["to_base"]
        if from_val == list(unit_stores[measure])[1]:
            return self.format_calc(base_first(self._value), measure)
        elif to_val == list(unit_stores[measure])[1]:
            return self.format_calc(base_second(self._value), measure)
        else:
            return self.format_calc(base_first(base_second(self._value)), measure)
    
    @staticmethod
    def format_calc(num, measure):
        if measure == "Currency":
            ans = round(num, 2)
            if str(ans)[-2] == ".":
                return str(ans) + "0"
            return str(ans)
            
        return round(num, 3)
    


