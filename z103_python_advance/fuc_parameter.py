# def add(a,b):
#     return a+b
# def apply_fuc(fun, x,y):
#     return fun(x,y)

# print(apply_fuc(add(3,5)))

# a = [2,43,454,6,54]
# res = [val ** 2 for val in a]
# print(res)


import copy

original = [[1, 2], [3, 4]]
shallow_copied = copy.copy(original)

# Modifying the top-level structure does NOT affect the original
shallow_copied.append([5, 6]) 

# Modifying a nested item DOES affect the original
shallow_copied[0][0] = "CHANGED"

print(original)        # Output: [['CHANGED', 2], [3, 4]]
print(shallow_copied)  



# import copy

# number = [[43,4,5], [454,43,34]]
# deeep = copy.deepcopy(number)

# deeep.append([34,43,54])

# deeep[0][0] = 'changed'


# print(number)

# print(deeep)


