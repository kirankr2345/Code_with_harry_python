
# choose = input("Enter your chioce: ")
# sample = {
#     "name":"kiean",
#     "age":43,
#     "city":"Davanagere"
# }

# print(sample[choose])







# import random
# '''
# 1 = snake
# -1 = water 
# 0 = gun
# '''


# computer = random.choice([-1, 0, 1])

# youstr = input("Enter your choice (s/w/g): ").strip().lower()
# youDict = {"s":1, "w":-1, "g":0}
# reverseDict = {1:"snake", -1:"water", 0:"gun"}

# try:
#     you = youDict[youstr]
# except KeyError:
#     print("Invalid choice! Enter s, w, or g.")
#     exit(1)

# print(f"Computer chooses {reverseDict[computer]}\nYou choose {reverseDict[you]}")

# if computer == you:
#     print("It's a draw!")
# elif (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
#     print("You win!")
# else:
#     print("You lose!")
