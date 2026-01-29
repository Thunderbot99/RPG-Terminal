from player import *
from enemies import *

import os

player = Player()
enemies = []
for i in range(5):
    enemies.append(Goblin())
for i in range(4):
    enemies.append(Hobgoblin())
enemies.append(Goblinchief())


def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
    

for enemy in enemies:
    player.say_dialogue()
    enemy.say_dialogue()
    while enemy.health > 0 and player.health > 0:
        print(f"{player.name} | Health: {player.health} ")
        print(f"{enemy.name} | Health: {enemy.health} ")
        action = input("Attack(\"A\") or Heal(\"H\"): ")
        if action.upper() == "A":
            enemy.damage(player.attack)
            print(f"{player.name} attacks {enemy.name} and takes {player.attack} damage.")
        else:
            player.heal()
        if enemy.health > 0:
            player.damage(enemy.attack)
            print(f"{enemy.name} attacks {player.name} and takes {enemy.attack} damage.")
    clear_screen()
    if player.health <= 0:
        print("The hero has died!")
        break
    player.levelup()
