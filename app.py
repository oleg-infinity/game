import random
from variativs import *
goblin_damge_chance = random.randint(1,2)

print(f"you attacked with goblin!, HP_goblin: {hp_goblin}")
#цикл вбивства гобліна
while hp_goblin != 0:
    print("what you do? 'A'ttack or 'R'un")
    answer = input('Your move:')
    if answer == "a" or answer == "A":
        hp_goblin -= 1
        print(f"You kicked the goblin!, HP_goblin: {hp_goblin}")
    if goblin_damge_chance == 1:
        hp_hero -= 1
        print(f"goblin kicked you. You hp: {hp_hero}")
    if goblin_damge_chance == 2:
        print("Luck! the goblin missed!")
    elif answer == "r" or answer == "R":
        print("You ran!")
        break
        #це що б зупинити цикл
gold += 15
print(f"You kill a goblin! u take {gold} gold")
if hp_hero < 5:
    print(f"You have low hp:{hp_hero}")
    print("if you want healing pay 8 gold: 'P'ay or 'N'o")
    answer4 = input("What you do?")
    if answer4 == "p" or answer4 == "P":
        hp_hero = 5
        gold -= 8
        print(f"Nice! you heal hp, You hp:{hp_hero} and You gold:{gold}")
    elif answer4 == "N" or answer4 == "n":
        print("Okay, you hp stayed the same")
print("Do you want to go further?? 'Y'es or 'N'o")
answer2 = input('You want?: ')
if answer2 == "Y" or answer2 == "y":
    print("u walk in forest")
    print("night coming... But you see house, we got to him?")
elif answer2 == "N" or answer2 == "n":
        print("tebe traxnylu")
answer3 = input('GO?:')
if answer3 == "Y" or answer3 == "y":
    print("you sleep in house")
elif answer3 == "N" or answer3 == "n":
    print("tebe toze traxnylu")

