class Storage:
    def __init__(self, user, used_space):
        self.user = user
        self.used_space = used_space
    def check_limit(self):
        pass
class FreePlan(Storage):
    def check_limit(self):
        return self.used_space <= 5
class ProPlan(Storage):
    def check_limit(self):
        return self.used_space <= 100
s = FreePlan("Mukesh", 4)
print("Within Limit:", s.check_limit())
