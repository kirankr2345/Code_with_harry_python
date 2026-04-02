# n = int(input("Entet your number: "))

# for i in range(1,11):
#     print(f"{n} X {i} = {n * i}")


## find the character which is start with S

# list = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in list:
#     if(i.startswith("S")):
#         print(f"hlww {i}")



## prime number

# num = int(input("Enter the number: "))

# for i in range(2, num):
#     if(num % i) == 0:
#         print("It is not an prime number",i)
#         break       
# else:
#   print("It is an prime number")
        


## sum of the natural number

# num = int(input("Enter the number: "))

# sum = 0
# for i in range(1,num+1):    
#     sum += i
# print(f"The sum of the natural number is {sum}")

##OR using while loop
# num = int(input("Enter the number: "))
# i = 1
# sum = 0
# while(i<num):
#     sum += i
#     i += 1

# print(sum)

##OR
# n = int(input("Enter the number: "))

# total = sum(range(1,n+1))
# print(total)



## reverese  multiplication
n = int(input("enter the number"))
for i in range(1,11):
     print(f'{n} X {11-i} = {n*(11-i)}')
 