class Subscription:
    def __init__(self, user):
        self.user = user
    def bill(self):
        pass
    def validity(self):
        pass
class BasicPlan(Subscription):
    def bill(self):
        return 500
    def validity(self):
        return 30
class PremiumPlan(Subscription):
    def bill(self):
        return 1000
    def validity(self):
        return 90
s = PremiumPlan("Mukesh")
print("Bill:", s.bill())
print("Validity:", s.validity(), "days")
