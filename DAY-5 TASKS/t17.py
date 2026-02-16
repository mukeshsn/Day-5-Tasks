class Bill:
    def __init__(self, customer, units):
        self.customer = customer
        self.units = units
    def calculate(self):
        pass
class ElectricityBill(Bill):
    def calculate(self):
        return self.units * 6
class WaterBill(Bill):
    def calculate(self):
        return self.units * 3
print(ElectricityBill("A", 100).calculate())
