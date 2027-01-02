import numpy as np
# 1
a = np.array([10,20,30,40,50,60,70,80])
print(a[1:8])
# 2
marks = np.array([75,67,78,65,78,93,89,32])
print(marks[:4])
# 3
temp = np.array([25,28,34,32,31,28,29])
print(temp[-3:])
# 4
arr = np.array([5,10,15,20,25,30,35,40])
print(arr[2:6])
# 5
a = np.array([1,2,3,4,5,6,7,8,9,10])
print(arr[:5])
# 6
a = np.array([1,2,3,4,5,6,7,8,9,10])
print(arr[-5:])
# 7
arr = np.array([100,200,300,400,500,600,700])
print(arr[1:-2])
# 8
prices = np.array([100,200,300,400,500,600,700,800])
print(prices[2:6])
# 9 
scores = np.array([45,50,55,60,65,70,75,80,85,90])
print("First three scores:",scores[:3])
print("Last three scores:",scores[-3:])
print("Scores from index 3 to index 6:",scores[3:7])
# 10
arr = np.array([11,22,33,44,55,66,77,88])
print("Complete array:",arr[:])
print("First four elements:",arr[:4])
print("Remaining elements:",arr[4:])