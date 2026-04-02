import random
n = random.randint(1,100)
# print(n)
a = -1
guess = 1
while(a != n):
    a = int(input("Enter the number : "))
    if(a < n):
        print("Enter the higher number")
        guess += 1

    else:
        print("Enter the lower number")
        guess += 1

print(f"you guessed the {n} right number at an {guess} chance")