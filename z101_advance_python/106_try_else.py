try:
    n = int(input("Enter the number: "))
    print(n)

except ValueError as v:
    print(v)

else:                               ## only run when the try block wil be excuted
    print("run succesfully")