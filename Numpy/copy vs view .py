# import numpy as np


# arr = np.array([1,2,3,4,5,6,7])
# # x = arr.copy() 
# x = arr.view()
# arr[0] = 322

# print(arr)
# print(x)

import numpy as np

arr = np.array([1,2,3,4,5,56,67])

x = arr.copy()
y = arr.view()

print(x.base)
print(y.base)