# def even(n):
#     if(n%2 == 0):
#         return True
#     return False
# n = [232,4354,7677,87879,99,7,87,54]
# result = filter(even, n)
# print(list(result))


n = [232,4354,7677,87879,99,7,87,54]

result = list(filter(lambda x : x%2 == 0, n))
print(result)