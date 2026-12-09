def outer():
    x = 'original'

    def inner():
        nonlocal x
        x = 'modified'
        return x

    inner()
    return x
    

print(outer())


# def myfunc1():
#   x = "John"
#   def myfunc2():
#     nonlocal x
#     x = "hello"
#   myfunc2() 
#   return x

# print(myfunc1())





# def make_counter():
#     count = 0 
#     print(count)

#     def counter():
#         # nonlocal count
#         count += 1

#         return count
#     return counter
# q = make_counter()
# print(q())
# print(q())
# print(q())
# print(q())
# print(q())