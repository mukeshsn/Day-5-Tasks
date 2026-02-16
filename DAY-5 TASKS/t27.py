class Reservation:
    def __init__(self, name, time):
        self.name = name
        self.time = time
    def check(self):
        pass
class FirstComePolicy(Reservation):
    def check(self):
        print("Reserved on first-come basis")
class VIPPolicy(Reservation):
    def check(self):
        print("Reserved with VIP priority")
VIPPolicy("A", "7PM").check()
