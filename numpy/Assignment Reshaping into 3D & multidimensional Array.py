import numpy as np
# 1
arr = np.arange(1,13)
result = arr.reshape(2,2,3)
print(result)
# 2
arr = np.arange(1,25)
result = arr.reshape(2,3,4)
print(result)
# 3
arr = np.arange(1,25)
result = arr.reshape(4,3,2)
print(result)
# 4
arr = np.arange(1,31)
result = arr.reshape(2,3,5)
print(result)
# 5
arr = np.arange(1,19)
result = arr.reshape(2,3,3)
print(result)
# 6
arr = np.arange(1,13).reshape(3,4)
result = arr.reshape(2,2,3)
print(result)
# 7 
arr = np.arange(1,25)
result = arr.reshape(2,3,4)
print(result)
# 8
arr = np.arange(1,13)
result = arr.reshape(2,2,3)
print("Array:",arr)
print("Shape:",arr.shape)
print("Dimensions:",arr.ndim)
# 9
arr = np.arange(1,25)
arr1 = arr.reshape(2,3,4)
arr2 = arr.reshape(4,2,3)
print("First Shape:",arr1)
print("Second Shape:",arr2)
# 10
arr = np.arange(1,25)
result = arr.reshape(2,3,4)
print("Shape:",arr.shape)
print("Dimensions:",arr.ndim)