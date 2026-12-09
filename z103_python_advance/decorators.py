# def decorator(func):
#     def wrapper(a,b):
#         print('hii ')
#         func(a,b)
#         print("how are you")
#     return wrapper

# @decorator
# def user(a,b):
#     print(a+b)

# user(32,4)

# @decorator
# def sub(a,b):
#     print(a-b)

# sub(34,43)





# def decorator(fun):
#     def swap(a, b):
#         if a < b:
#             a, b = b, a
#         fun(a, b)

#     return swap


# @decorator
# def sub(a, b):
#     print(a - b)


# sub(43, 54)


# def decorator(fun):
#     def wrapper(*args, **kwargs):
#         print('before')
#         result  = fun(*args, **kwargs)
#         print('aftere')

#         return result
#     return wrapper


# @decorator
# def add(a,b):
#     return a + b

# print(add(34,54))



#  #Method Decorators:

# def method_decorator(func):
#     def wrapper(self, *args, **kwargs):
#         print("Before method execution")
#         res = func(self, *args, **kwargs)
#         print("After method execution")
#         return res
#     return wrapper

# class MyClass:
#     @method_decorator
#     def say_hello(self):
#         print("Hello!")
# obj = MyClass()
# obj.say_hello()


def method_decorator(func):
    def wrapper(self, *args, **kwargs):
        print("Before method execution")
        res = func(self, *args, **kwargs)
        print("After method execution")
        return res
    return wrapper

@method_decorator
def add( a, b):
    print(a + b)
add(3, 4)  


@method_decorator
def sub(a,b):
    print(a-b)

sub(4,3)