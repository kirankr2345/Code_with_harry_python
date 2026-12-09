def outer_function():
    number = []

    def inner_function(x):
        number.append(x)
        print(number)

    return inner_function
t1 = outer_function()
t1(4)
t1(4)
t1(4)