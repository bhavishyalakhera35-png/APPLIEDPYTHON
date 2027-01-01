import numpy as np
# 1
a = np.array([1.1,2.1,3.1,4.1,5.1],dtype=np.float32)
# 2
b = np.array([11.1,11.1,11.1,11.1,11.1],dtype=np.float64)
# 3
print("DataType:",a.dtype)
print("DataType:",b.dtype)
# 4
print("Itemsize:",a.itemsize)
print("Itemsize:",b.itemsize)
# 5
a = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,1.10],dtype=np.float32)
print("Bytes:",a.nbytes)
# 6 
a = np.array([2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,2.10],dtype=np.float64)
print("Bytes:",a.nbytes)
# 7
a = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,1.10,
              2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,2.20,
              3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,3.10,
              4.1,4.2,4.3,4.4,4.5,4.6,4.7,4.8,4.9,4.10,
              5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,5.10,
              6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,6.10,
              7.1,7.2,7.3,7.4,7.5,7.6,7.7,7.8,7.9,7.10,
              8.1,8.2,8.3,8.4,8.5,8.6,8.7,8.8,8.9,8.10,
              9.1,9.2,9.3,9.4,9.5,9.6,9.7,9.8,9.9,9.10,
              10.1,10.2,10.3,10.4,10.5,10.6,10.7,10.8,10.9,10,10],dtype=np.float32)
b = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,1.10,
              2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,2.20,
              3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,3.10,
              4.1,4.2,4.3,4.4,4.5,4.6,4.7,4.8,4.9,4.10,
              5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,5.10,
              6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,6.10,
              7.1,7.2,7.3,7.4,7.5,7.6,7.7,7.8,7.9,7.10,
              8.1,8.2,8.3,8.4,8.5,8.6,8.7,8.8,8.9,8.10,
              9.1,9.2,9.3,9.4,9.5,9.6,9.7,9.8,9.9,9.10,
              10.1,10.2,10.3,10.4,10.5,10.6,10.7,10.8,10.9,10,10],dtype=np.float64)
print("Float32 Array:",a)
print("DataType:",a.dtype)
print("Itemsize:",a.itemsize)
print("Bytes:",a.nbytes)
print("Float64 Array:",b)
print("DataType:",b.dtype)
print("Itemsize:",b.itemsize)
print("Bytes:",b.nbytes)
# 8 
a = np.array([10.1,10.2,10.3,10.4],dtype=np.float32)
float_arr = a.astype(np.float64)
print("Before conversion dtype:",a.dtype)
print("After conversion dtype:",float_arr.dtype)
# 9 
a = np.array([10.1,10.2,10.3,10.4],dtype=np.float64)
float_arr = a.astype(np.float32)
print("Before conversion dtype:",a.dtype)
print("After conversion dtype:",float_arr.dtype)
# 10
arr1 = np.array([1.1,2.9,3.1],dtype=np.float32)
arr2 = np.array([1.1,2.9,3.7],dtype=np.float64)
print("Float32 Array:", arr1)
print("Itemsize:", arr1.itemsize)
print("Nbytes:", arr1.nbytes)
print("Precision: About 7 decimal digits")

print("Float64 Array:",arr2)
print("Itemsize:", arr2.itemsize)
print("Nbytes:", arr2.nbytes)
print("Precision: About 15-16 decimal digits")

