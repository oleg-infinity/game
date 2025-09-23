import random
num = random.randint(1,6)
#print("num")






hero = 5
atgoca = 3
if num == 3:
    hero -= 1
    print(f"Goblin kick you!! You hp:{hero}") #Зробити таку ж хуйню з рандомом для речей 
elif num <= 3 or num >= 3:                        #які будуть падати з гоблінів
    print("Luck! the goblin missed!")