import numpy as np

arr = np.array([10,20,30,40,50]) # 1d array
print(arr)
arr2 = np.array([[10,20,30,40,50],[60,70,80,90,100]]) # 2d array
print(arr2)
arr3 = np.array([[[10,20,30],[40,50,60]],[[70,80,90],[100,110,120]]]) # 3d array
print(arr3)

# zeros array
arr4 = np.zeros((2,3))
print(arr4)

#ones array
arr5 = np.ones((2,2))
print(arr5)

#range array
arr6 = np.arange(0,5)
print(arr6)

# evenly spaced
arr7 = np.linspace(0, 1, 5)
print(arr7)

arr9 = np.zeros((3,3)) #3d array
print(arr9)

arr10 = np.arange(0,5,0.5)
print(arr10)

arr17 = np.linspace(0, 1, 17)
print(arr17)

arr12 = np.array([10,20,30,40,50]) # Indexing 1d array
print(arr12[-1])

arr22 = np.array([[10,20,30,40,50],[60,70,80,90,100]]) # Indexing 2d array
print(arr22[1][-1])

arr23 = np.array([[[10,20,30],[40,50,60]],[[70,80,90],[100,110,120]]]) # Indexing 3d array
print(arr23[1][1][0])


arr222 = np.array([[10,20,30,40,50],[60,70,80,90,100]]) # Indexing 2d array
print(arr222[1:2])

print(arr2.ndim)
print(arr2.shape)
print(arr2.size)
print(arr2.dtype)

# Reshaping arrays
import numpy as np
# 1-D to 2-D
arr = np.arange(1, 7)
reshaped = arr.reshape(2, 3)
print(reshaped)

#2-D to 1-D
arr = np.array([[1,2,3],
                [4,5,6]])
reshaped = arr.reshape(6,)
print(reshaped)

#1-D to 3-D
arr = np.arange(1,9)
reshaped = arr.reshape(2,2,2)
print(reshaped)

# Using -1 in reshape
arr = np.arange(1,13)
reshaped = arr.reshape(3,-1)
print(reshaped)

#example
arr = np.arange(1,13)
reshaped = arr.reshape(4,-1)
print(reshaped)


arr = np.arange(1,16)
reshaped = arr.reshape(5,-1)
print(reshaped)

arr = np.arange(1,26)
reshaped = arr.reshape(5,-1)
print(reshaped)

arr = np.arange(1,21)
reshaped = arr.reshape(5,-1)
print(reshaped)

#vstack()
arr1 = np.array([10,20,30,40,50])
arr2 = np.array([60,70,80,90,100])
print(np.vstack((arr1,arr2)))

#hstack()
a = np.array([1,2,3,4,5])
b = np.array([6,7,8,9,10])
print(np.hstack((a,b)))

# split()
a = np.array([1,2,3,4,5,6])
parts = np.split(a,3)
print(parts)

# array_split
a = np.array([1,2,3,4,5])
parts = np.array_split(a,3)
print(parts)

arr99 = np.array(1)
print("Number of dimension:",arr99.ndim)

# Resize
a = np.array([1,2,3,4])
print(np.resize(a,(2,3)))

c = np.array([10,20,30,40])
c.resize(2,3,refcheck=False)
print(c)

r = np.array([10,20,30,40,50],dtype=int)
print(r.dtype)
# Boolean dtype
import numpy as np
arr = np.array([True,False,True,True])
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([10,20,60,80])
result = arr > 50
print(result)

# String dtype
import numpy as np
arr = np.array(["pyhton","numpy", "data"])
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([b"A",b"B",b"C"])
print(arr)
print(arr.dtype)

# Complex dtype
import numpy as np 
arr = np.array([2+3j,4+5j])
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([1+2j,3+4j],dtype=np.complex64)
print(arr.dtype)

# Object dtype
import numpy as np
arr = np.array([10,"python",3.14],dtype=object)
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([[1,2],"python",True],dtype=object)
print(arr)
print(arr.dtype)

# Numpy Datatypes
import numpy as np
arr = np.array([-84,-34,121,127],dtype=np.int8)
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([20291,-4413,34],dtype=np.int16)
print(arr)
print(arr.dtype)

# Type inference
import numpy as np
arr = np.array([10,20,30])
print(arr.dtype)

# Type promotion
# Checking memory usage
import numpy as np
arr1 = np.array([10,20,30], dtype=np.int8)
arr2 = np.array([10,20,30], dtype=np.float64)
print("arr -",arr1.dtype,arr1.nbytes,"bytes")
print("arr -",arr2.dtype,arr2.nbytes,"bytes")

import numpy as np
arr1 = np.array([10,20,30], dtype=np.int8)
arr2 = np.array([10,20,30], dtype=np.int64)
print(arr1.dtype, arr1.itemsize)
print(arr2.dtype, arr2.itemsize)

# Convert to another memory size
arr = np.array([10,20,30], dtype=np.int32)
arr_new = arr.astype(np.int16)
print(arr_new, arr_new.dtype)