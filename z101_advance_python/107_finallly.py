def a():
    try:
        n = int(input("Enter the number: "))
        print(n)

    except ValueError as v:
        print(v)

    finally:                            ## its maily  used in the funcions
        print("its run succesfullly")       

a()