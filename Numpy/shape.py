import numpy as np

# arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8],[21,43,5465,65]])

# print(arr.shape)


##reshape

# arr = np.array([1,23,4,55,6,6,54,65,76,67,87,877])
# print(arr.reshape(4,3))


# iteration

arr = np.array([1,3,44,5])
for i in np.nditer(arr, flags=['buffered'], op_dtypes=['S']):
    print(i)
