import numpy as np

fiter_arr = []

arr = np.array([43,23,32,65,76])

for element in arr:
    if element > 40:
        fiter_arr.append(True)
    else:
        fiter_arr.append(False)

new_arr = arr[fiter_arr]

print(fiter_arr)
print(new_arr)




import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6])
filter_arr = arr >                                                  
print(filter_arr)


import numpy as np
arr = np.array([7, 8, 9, 10])
filter_arr = arr > 9
newarr = arr[filter_arr]
print(newarr)
        