import random
'''
1 = snake
-1 = water 
0 = gun
'''


computer = random.choice([-1, 0, 1])

youstr = input("Enter your chioce (s/w/r): ").strip().lower()
youDict = {"s":1, "w":-1, "g":0}
reverseDict = {1:"snake", -1:"water", 0:"gun"}

you = youDict[youstr]
print(you)

print(f"computer choose {reverseDict[computer]}  and you choose {reverseDict[you]}")
if(computer == you):
    print("Its draw")
else:
    if(computer == -1 and you == 1):
        print("You win ")
    elif(computer == -1 and you == 0):
        print("You loose!!")
    elif(computer == 1 and you == 0):
        print("You win ")
    elif(computer == 1 and you == -1):
        print("You loose!")
    elif(computer == 0 and you == 1):
        print("you win ")
    elif(computer == 0 and you == -1):
        print("you loose")
    else:
        print("Something went wrong")