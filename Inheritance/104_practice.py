# class twe_d_vector:
#     def __init__(self, i, j):
#         self.i = i
#         self.j = j
    
#     def show(self):
#         print(f"the two dimensional vector is {self.i}i + {self.j}j")

# class three_d_vecotr(twe_d_vector):
#     def __init__(self, i,j,k):
#         super().__init__(i,j)
#         self.k = k

#     def show(self):
#         print(f"the two dimensional vector is {self.i}i + {self.j}j + {self.k}")
        

# a = twe_d_vector(1,3)
# a.show()
# b = three_d_vecotr(1,23,4)
# b.show()





# class animals:
#     pass


# class pets(animals):
#     pass

# class dog(pets):
#     @staticmethod
#     def bark():
#         print("bow boww!!")

# a = dog()
# a.bark()



# class complex:
#     def __init__(self, i, j):
#         self.i = i 
#         self.j = j 
        

#     def __add__(self, c2):
#         return complex(self.i + c2.i ,self.j + c2.j)
    
#     def __str__(self):
#         return f"{self.i} + {self.j}"
    
# a = complex(2,3)
# b =  complex(3,4)
# print(a + b)


class vector:
    def __init__(self,l):
        self.l = l

    def __len__(self):
        return len(self.l)
    
v1 = vector([32,43,4,3])
print(len(v1))