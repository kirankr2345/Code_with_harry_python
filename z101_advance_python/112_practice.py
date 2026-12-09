# with open("text01.txt", "r") as f:
#     print(f.read())
# with open("text02.txt", "r") as f:
#     print(f.read())
# with open("text03.txt", "r") as f:
#     print(f.read())




# list = [1,2,3,4,5,6,7,8,9]

# for i, item in enumerate(list):
#     if(item == 1 or item == 3 or item == 5 or item == 7):
#         print(f" The numbers are{item} which  are in the idex of{i}")





# n = int(input("Enter the number : "))

# table = [n * i for i in range(1,11)]
# with open("table.txt", "+a") as f:
#     f.write(f"table of {n} : {(table)} \n")



try:
    a = int(input("Enter the number : "))
    b = int(input("Enter the number : "))
    print(a / b)

except ZeroDivisionError as z:
    print("not possible in python")



