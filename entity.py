class Entity:
    def __init__(self, max_health=10, name="MissingNo", dialogue="I'm a missing object!"):
        self.health = max_health
        self.max_health = max_health
        self.name = name
        self.dialogue = dialogue
        
    def say_dialogue(self, dialogue=None):
        if dialogue != None:
            print(f"{self.name}: \"{dialogue}\"")
        else:
            print(f"{self.name}: \"{self.dialogue}\"")
        
    def damage(self, damage=1):
        self.health -= damage
        if self.health <= 0:
            self.death()
            
    def death(self):
        print(f"{self.name} is dead.")