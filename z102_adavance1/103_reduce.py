from functools import reduce
l = [2,43,54,65,67,76]

result = reduce(lambda a,b: a + b, l)
print(result)