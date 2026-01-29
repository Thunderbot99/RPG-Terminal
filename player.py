from entity import *

class Player(Entity):
    def __init__(self, max_health=10, name="Hero", attack=4, dialogue="I am the mighty hero of justice!"):
        super().__init__(max_health, name, dialogue)
        self.attack = attack
    
    def heal(self):
        self.health = self.max_health
        print(f"{self.name} heals back to {self.health}.")
        
    def levelup(self):
        self.max_health += 2
        self.attack += 1
        print(f"{self.name} levels up! Max Health is now: {self.max_health} Attack is now: {self.attack}.")
        