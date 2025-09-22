import random

def qwerty():
    num = random.randint(1, 10)
    print(num)

qwerty()

gold = 0
hp_goblin = 3
print(f"you attacked with goblin!, HP_goblin: {hp_goblin}")
while hp_goblin != 0:
    print("what you do? 'A'ttack or 'R'un")
    answer = input('Your move:')
    if answer == "a" or answer == "A":
        hp_goblin -= 1
        print(f"You kicked the goblin!, HP_goblin: {hp_goblin}")
    elif answer == "r" or answer == "R":
        print("You ran!")
    elif hp_goblin == 0:
        gold += 15
        print("You kill a goblin! u take {gold}")
        print("Do you want to go further?? 'Y'es or 'N'o")
    answer = input('You want?: ')
    elif answer == "Y" or "y"
        print("u walk in forest")
        print 