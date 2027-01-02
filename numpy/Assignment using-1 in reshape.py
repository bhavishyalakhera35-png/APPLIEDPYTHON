import numpy as np
# 1
arr = np.arange(1,13)
result = arr.reshape(3,-1)
print(result)
# 2
arr = np.arange(1,13)
result = arr.reshape(-1,4)
print(result)
# 3
arr = np.arange(1,21)
result = arr.reshape(4,-1)
print(result)
# 4
arr = np.arange(1,21)
result = arr.reshape(-1,5)
print(result)
# 5
arr = np.arange(1,25)
result = arr.reshape(2,3,-1)
print(result)
# 6
arr = np.arange(1,25)
result = arr.reshape(-1,4)
print(result)
# 7 
arr = np.arange(1,31)
result = arr.reshape(-1,5)
print(result)
# 8
arr = np.arange(1,13)
a = arr.reshape(3,4)
b = arr.reshape(3,-1)
print("Reshape (3,4):",a)
print("reshape (3,-1):",b)
# 9
arr = np.arange(1,41)
result = arr.reshape(-1,4)
print(result)
# 10
