class Order:
    def __init__(self,id,name,amount):
        self.id=id
        self.name=name
        self.amount=amount
class CardPayment(Order):
    def pay(self):
        print("Paid by Card:",self.amount)
o=CardPayment(1,"Mukesh",2000)
o.pay()
