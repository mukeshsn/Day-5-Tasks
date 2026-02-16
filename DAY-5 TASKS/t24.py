class Wallet:
    def __init__(self, user):
        self.user = user
    def pay(self, amount):
        pass
class CreditCard(Wallet):
    def pay(self, amount):
        print("Paid", amount, "using Credit Card")
class UPI(Wallet):
    def pay(self, amount):
        print("Paid", amount, "using UPI")
u = UPI("Mukesh")
u.pay(2000)
