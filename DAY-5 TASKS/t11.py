class Ticket:
    def __init__(self,src,dest,dist):
        self.src=src
        self.dest=dest
        self.dist=dist
class Bus(Ticket):
    def fare(self):
        print(self.dist*5)
b=Bus("A","B",10)
b.fare()
