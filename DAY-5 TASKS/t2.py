class Bank:
    def __init__(self,acc,name,balance):
        self.acc=acc
        self.name=name
        self.balance=balance
    def deposit(self,amt):
        self.balance+=amt
    def withdraw(self,amt):
        if amt<=self.balance:
            self.balance-=amt
        else:
            print("Insufficient Balance")
    def show(self):
        print(self.balance)
b=Bank(101,"Mukesh",5000)
b.deposit(1000)
b.withdraw(2000)
b.show()
