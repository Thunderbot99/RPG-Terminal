from entity import *

class Goblin(Entity):
    def __init__(self, max_health=10, name="Goblin", attack=3, dialogue="Give me your gold!"):
        super().__init__(max_health, name, dialogue)
        self.attack = attack

class Hobgoblin(Entity):
    def __init__(self, max_health=20, name="Hobgoblin", attack=5, dialogue="You shall not pass!"):
        super().__init__(max_health, name, dialogue)
        self.attack = attack
        
class Goblinchief(Entity):
    def __init__(self, max_health=40, name="Goblin Chief", attack=10, dialogue="You ended my brothers.. Now I will end you!"):
        super().__init__(max_health, name, dialogue)
        self.attack = attack
        