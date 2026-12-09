import numpy as np
# arr = np.array([1,2,4,5,5,6,6,7,7,4])
# arr = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])
# newarr = np.array_split(arr,3)
# print(newarr)



arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])
newar = np.array_split(arr,3,axis=1)
print(newar)
# for index, i in enumerate(arr):
#     print(i,index +1)