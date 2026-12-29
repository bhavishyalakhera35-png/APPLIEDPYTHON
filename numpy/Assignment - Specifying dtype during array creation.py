import numpy as np
# 1
arr = np.array([10,20,30,40,50],dtype=np.float32)
print("Array:",arr)
print("DataType",arr.dtype)
# 2
arr = np.array([5,10,15,20],dtype=np.int32)
print("Array:",arr)
print("DataType:",arr.dtype)
# 3
arr = np.array([1,2,3],dtype=np.float64)
print("Array:",arr)
print("DataType:",arr.dtype)
# 4
arr = np.zeros((2,3),dtype=np.int32)
print("Array:",arr)
print("DataType:",arr.dtype)
# 5
arr = np.ones((5),dtype=np.float32)
print("Array:",arr)
print("DataType:",arr.dtype)
# 6
arr = np.array([True,False,True,False],dtype=np.bool_)
print("Array:",arr)
print("DataType:",arr.dtype)
# 7
arr = np.array([100,200,300],dtype=np.int64)
print("Array:",arr)
print("DataType:",arr.dtype)
# 8
arr = np.ones((2,2),dtype=np.int32)
print("Array:",arr)
print("DataType:",arr.dtype)
# 9
arr = np.array([2.5,5.5,7.5,10.5],dtype=np.float64)
print("Array:",arr)
print("DataType:",arr.dtype)
# 10
a = np.array([10,20,30],dtype=np.int32)
print("Array:",a)
print("DataType:",a.dtype)
b = np.array([10,20,30],dtype=np.float32)
print("Array:",b)
print("DataType:",b.dtype)
c = np.array([10,20,30],dtype=np.float64)
print("Array:",c)
print("DataType:",c.dtype)