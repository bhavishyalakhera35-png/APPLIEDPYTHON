import numpy as np
# 1
arr = np.arange(1,13)
new_arr = arr.reshape(3,4)
print(new_arr)
# 2
arr = np.arange(1,21)
new_arr = arr.reshape(4,5)
print(new_arr)
# 3
arr = np.arange(1,13)
new_arr = arr.reshape(2,6)
print(new_arr)
# 4
arr = np.arange(1,13)
new_arr = arr.reshape(4,3)
print(new_arr)
# 5
arr = np.arange(1,21)
new_arr = arr.reshape(5,4)
print(new_arr)
# 6 
arr = np.arange(1,13)
new_arr = arr.reshape(5,3)
print(new_arr)
# 7 
arr = np.array([[1,2,3],[4,5,6]])
print("Array:",arr)
print("Size:",arr.size)
print("Shape:",arr.shape)
print("Ndim:",arr.ndim)
# 8
arr = np.arange(1,16)
new_arr = arr.reshape(3,5)
print(new_arr)
# 9 
arr = np.arange(1,25)
new_arr = arr.reshape(4,6)
print(new_arr)
# 10
arr = np.arange(1,31)
arr1 = arr.reshape(5,6)
arr2 = arr.reshape(3,10)
print(arr1)
print(arr2)