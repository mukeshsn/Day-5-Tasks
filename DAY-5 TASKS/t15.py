class Character:
    def __init__(self,health,power):
        self.health=health
        self.power=power
class Warrior(Character):
    def attack(self):
        print("Strong Attack")
