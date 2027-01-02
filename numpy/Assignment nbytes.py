import numpy as np
# 1
arr = np.array([1,2,3,4,5,6,7,8,9,10],dtype=np.int8)
print("Array:",arr)
print("nbytes:",arr.nbytes)
# 2
arr = np.array([1,2,3,4,5,6,7,8,9,10],dtype=np.int32)
print("Array:",arr)
print("nbytes:",arr.nbytes)
# 3
arr = np.array([1,2,3,4,5,6,7,8,9,10],dtype=np.int64)
print("Array:",arr)
print("nbytes:",arr.nbytes)
# 4
arr = np.array([1.1,2.2,3.3,4.4,5.5,6.6,7.7,8.8,9.9,10.10,11.1,22.2,33.3,44.4,55.5,66.6,77.7,88.8,99.9,100.1],dtype=np.float32)
print("Array:",arr)
print("nbytes:",arr.nbytes)
# 5
arr = np.array([1.1,2.2,3.3,4.4,5.5,6.6,7.7,8.8,9.9,10.10,11.1,22.2,33.3,44.4,55.5,66.6,77.7,88.8,99.9,100.1],dtype=np.float64)
print("Array:",arr)
print("nbytes:",arr.nbytes)
# 6
arr = np.array([10,20,30,40,50])
print("Array:",arr)
print("Size:",arr.size)
print("Itemsize:",arr.itemsize)
print("Nbytes:",arr.nbytes)
# 7
a = np.array([10,20,30,40,50],dtype=np.int32)
b = np.array([10,20,30,40,50],dtype=np.int64)
print("Array a:",a)
print("Array a nbytes:",a.nbytes)
print("Array b:",b)
print("Array b nbytes:",b.nbytes)
# 8
a = np.arange(1,51,dtype=np.int32)
print("Array:",a)
print("Size:",a.size)
print("Nbytes:",a.nbytes)
# 9 
a = np.arange(1,101,dtype=np.float64)
print("Array:",a)
print("Size:",a.size)
print("Nbytes:",a.nbytes)
# 10
a = np.array([1,2,3,4,5],dtype=np.int8)
b = np.array([1,2,3,4,5],dtype=np.int32)
c = np.array([1,2,3,4,5],dtype=np.int64)
d = np.array([1,2,3,4,5],dtype=np.float32)
e = np.array([1,2,3,4,5],dtype=np.float64)

arrays = [a,b,c,d,e,]
for arr in arrays:
    print("Data Type:",arr.dtype)
    print("Size:",arr.size)
    print("Itemsize:",arr.itemsize)
    print("Nbytes:",arr.nbytes)

