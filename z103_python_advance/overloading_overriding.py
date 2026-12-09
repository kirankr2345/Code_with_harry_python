# OVERLOADING

## we can't use the same method in one class

class main:


    def sum(self,a,b):
        return a + b

    def sum(self,a,b,c):
        return a+b+c

value = main()

print(value.sum(2,3))



# to overcome from this overeloading

# class main:

#     def sum(self, a=None, b=None, c=None):
#         s = 0
#         if a!= None and b != None and c != None:
#             s = a+b+c
#         elif a!= None and b != None:
#             s =  a+b
#         else:
#             s =  a    
#         print(s)
# val = main()
# val.sum(2,3,23)


# OVERRIDE

# class A:

#     def show(self):
#         print('A in show')

# class B(A):
#     pass

#     # def show(self):
#     #     print('B is show')

# a1 = B()
# a1.show()