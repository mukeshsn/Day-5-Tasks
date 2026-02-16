class Vehicle:
    def __init__(self,brand,fuel):
        self.brand=brand
        self.fuel=fuel
class Car(Vehicle):
    def drive(self):
        print("Car Driving")
class Bike(Vehicle):
    def drive(self):
        print("Bike Riding")
c=Car("Honda","Petrol")
c.drive()
