# l = [2,4,5,67,8,78,98]

# square = lambda i: i* i
# result = map(square,l)
# print(list(result))


l = [2,3,45,6,6,8,8]
result = list(map(lambda a: a*a, l))
print(result)