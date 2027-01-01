import numpy as np
# 1
a = np.array([101,103,105,127],dtype=np.int8)
print("Array:",a)
print("DataType:",a.dtype)
# 2
a = np.array([-101,-103,-105,-127],dtype=np.int8)
print("Array:",a)
print("DataType:",a.dtype)
# 3
a = np.array([200,500,1000,30000],dtype=np.int16)
print("Array:",a)
print("DataType:",a.dtype)
# 4
a = np.array([101,103,105,127],dtype=np.int8)
print("Array:",a)
print("DataType:",a.dtype)
print("Itemsize:",a.itemsize)
# 5
a = np.array([101,103,105,111],dtype=np.int8)
b = a+10
print(" Before Addition Array:",a)
print("DataType:",a.dtype)
print("After Addition Array:",b)
print("Datatype:",b.dtype)
# 6
a = np.array([200,500,1000,30000],dtype=np.int16)
b = a+10
print("Before Addition Array:",a)
print("After Addition Array:",b)
# 7
print("int 8 range:",((np.int8).min),"to",((np.int8).max))
print("int 8 range:",((np.int16).min),"to",((np.int16).max))
# 8
a = np.array([101,103,105,107],dtype=np.int8)
b = a+20
print(" Before Addition int8 Array:",a)
print("After Addition int8 Array:",b)
a = np.array([200,500,1000,30000],dtype=np.int16)
b = a+20
print("Before Addition int16 Array:",a)
print("After Addition int16 Array:",b)
# 9
a = np.array([10000,20000,30000,40000,50000],dtype=np.int32)
b = a + 500
print("Array Before Addition:",a)
print("Array After Addition:",b)
print("DataType:",b.dtype)
# 10
a = np.array([11,22,33,44,55],dtype=np.int8)
print("int8 itemsize:",a.itemsize)
print("int8 bits size:",a.nbytes)
b = np.array([123,134,145,156,167],dtype=np.int16)
print("int16 itemsize:",b.itemsize)
print("int16 bits size:",b.nbytes)
c = np.array([10000,20000,30000,40000,50000],dtype=np.int32)
print("int32 itemsize:",c.itemsize)
print("int32 bits size:",c.nbytes)



