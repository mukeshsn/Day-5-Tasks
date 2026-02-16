class Package:
    def __init__(self, sender, receiver):
        self.sender = sender
        self.receiver = receiver
        self.status = "Processing"
    def update_status(self):
        pass
class StandardDelivery(Package):
    def update_status(self):
        self.status = "Delivered in 5 days"
class ExpressDelivery(Package):
    def update_status(self):
        self.status = "Delivered in 2 days"
p = ExpressDelivery("A", "B")
p.update_status()
print(p.status)
