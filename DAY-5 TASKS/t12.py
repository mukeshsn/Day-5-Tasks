class Food:
    def __init__(self,name,price):
        self.name=name
        self.price=price
class Veg(Food):
    def bill(self):
        print(self.price)
class NonVeg(Food):
    def bill(self):
        print(self.price+50)
