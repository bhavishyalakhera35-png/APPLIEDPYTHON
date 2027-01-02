import numpy as np
# 1
arr = np.array([10,20,30,40,50,60,70,80,])
print(arr[::2])
# 2
arr = np.array([10,20,30,40,50,60,70,80,90])
print(arr[::3])
# 3
arr = np.array([5,10,15,20,25,30,35])
print(arr[1:5:2])
# 4
arr = np.array([10,20,30,40,50,60])
print(arr[::-1])
# 5
arr = np.array([10,20,30,40,50,60,70])
print(arr[::-2])
# 6
arr = np.array([10,20,30,40,50,60,70])
print(arr[5:1:-1])
# 7
arr = np.array([10,20,30,40,50,60,70])
print(arr[6:1:-2])
# 8
arr = np.array([10,20,30,40,50,60])
print("Array:",arr)
print("sliced Array:",arr[-2::2])
# 9
marks = np.array([75,80,65,70,90,85,95])
print("Original Marks:",marks)
print("Alternate Marks:",marks[::2])
print("Reverse Marks:",marks[::-1])
# 10
sales = np.array([100,200,300,400,500,600,700])
print("Original Sales:",sales)
print("Every Second Sales:",sales[::2])
print("Reverse Sales:",sales[::-1])
print("Every Second in Reverse:",sales[::-2])
