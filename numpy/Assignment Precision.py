import numpy as np
# 1
arr = np.array([10.5,20.6,30.7,40.8,50.9])
print("Decimal Value:",arr)
# 2
arr = np.array([11.2,22.3,33.4,44.5,55.6])
print("Decimal Value:",arr)
# 3
arr = np.array([10.5,20.5,30.5,40.5,50.5])
print("Decimal Value:",arr)
# 4
a = np.array([111.1,222.2,333.3,444.4],dtype=np.float32)
b = np.array([111.1,222.2,333.3,444.4],dtype=np.float64)
print("Float32 Array:",a)
print("Float32 DataType:",a.dtype)
print("Float64 Array:",b)
print("Float64 DataType:",b.dtype)
# 5
arr = np.array([1.1,2.2,3.3,4.4,5.5])
print("Floating Array:",arr)
print("Floating Array DataType:",arr.dtype)
# 6
a = np.array([2027.1,2027.2,2027.3,2027.4],dtype=np.float32)
b = np.array([2027.1,2027.2,2027.3,2027.4],dtype=np.float64)
print("Float32 Array:",a)
print("Float32 Array DataType:",a.dtype)
print("Float64:",b)
print("Float64:",b.dtype)
# 7
arr = np.array([1.1,2.2,3.3,4.4],dtype=np.float32)
print("DataType:",arr.dtype)
print("Itemsize:",arr.itemsize)
# 8 
arr = np.array([11.1,22.2,33.3,44.4],dtype=np.float64)
print("Datatype:",arr.dtype)
print("Itemsize:",arr.itemsize)
# 9 
a = np.array([99.1,99.2,99.3,99.4],dtype=np.float32)
b = np.array([99.1,99.2,99.3,99.4],dtype=np.float64)
print("Itemsize Array A:",a.itemsize)
print("Itemsize Array B:",b.itemsize)
# 10
a = np.array([1.1,2.1,3.1,4.1],dtype=np.float32)
b = np.array([1.1,2.1,3.1,4.1],dtype=np.float64)
print("Array:",a)
print("Datatype:",a.dtype)
print("Itemsize:",a.itemsize)
print("Array:",b)
print("Datatype:",b.dtype)
print("Itemsize:",b.itemsize)
