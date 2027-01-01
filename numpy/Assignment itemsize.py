import numpy as np
# 1
a = np.array([101,105,110,115,125],dtype=np.int8)
print("Array Itemsize:",a.itemsize)
# 2
b = np.array([3775,7878,6367,6698],dtype=np.int16)
print("Array Itemsize:",b.itemsize)
# 3
c = np.array([878468,7889663,89487799,87537682],dtype=np.int32)
print("Array Itemsize:",c.itemsize)
# 4
d = np.array([673887157,7765387798,389787089,84567899876],dtype=np.int64)
print("Array Itemsize:",d.itemsize)
# 5
e = np.array([68872.37,65398.89,738687.32,739739.99],dtype=np.float32)
print("Array Itemsize:",e.itemsize)
# 6
f = np.array([778398.9876,45678.9876,5678.98765,5678.9876],dtype=np.float64)
print("Array Itemsize:",f.itemsize)
# 7
a = np.array([101,105,110,115,125],dtype=np.int8)
print("Array Itemsize:",a.itemsize)
b = np.array([3775,7878,6367,6698],dtype=np.int16)
print("Array Itemsize:",b.itemsize)
c = np.array([878468,7889663,89487799,87537682],dtype=np.int32)
print("Array Itemsize:",c.itemsize)
d = np.array([6849387987,567890098765,98765487,34567890],dtype=np.int64)
print("Array Itemsize:",d.itemsize)
# 8
a = np.array([10,20,30],dtype=np.int32)
b = np.array([10,20,30],dtype=np.float64)
print("Integer Array:",a)
print("Integer Array Itemsize:",a.itemsize)
print("Float Array:",b)
print("Float Array Itemsize:",b.itemsize)
# 9
a = np.array([10,20,30,40,50],dtype=np.int32)
print("Array:",a)
print("Data Type:",a.dtype)
print("Itemsize:",a.itemsize)
print("Array Size:",a.size)
# 10
a = np.array([10,20,30,40,50],dtype=np.int32)
print("Array:",a)
print("Itemsize:",a.itemsize)
print("Total ELements:",a.size)
print("Total Memory:",a.nbytes)