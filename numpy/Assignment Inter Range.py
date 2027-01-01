import numpy as np
# 1
a = np.array([10,20,30,40,50],dtype=np.int8)
# 2
b = np.array([111,222,333,444,555],dtype=np.int16)
# 3
c = np.array([1011,2022,3033,4044,5055],dtype=np.int32)
# 4
d = np.array([10011,20022,30033,40044,50055],dtype=np.int64)
# 5
print("DataType int8 Array:",a.dtype)
print("Itemsize int8 Array:",a.itemsize)
print("DataType int16 Array:",b.dtype)
print("Itemsize int16 Array:",b.itemsize)
print("DataType int16 Array:",c.dtype)
print("Itemsize int16 Array:",c.itemsize)
print("DataType int16 Array:",d.dtype)
print("Itemsize int16 Array:",d.itemsize)
# 6
arr = np.array([-127,-125,-100,100,125,127],dtype=np.int8)
print("Array:",arr)
print("DataType:",arr.dtype)
print("Minimum value:",np.min(arr))
print("Maximum Value:",np.max(arr))
# 8
arr = np.array([10,20,30,40,50],dtype=np.uint8)
print("Array:",arr)
print("Datatype:",arr.dtype)
print("Itemsize:",arr.itemsize)
# 9
a = np.array([12,13,14,15,111],dtype=np.int8)
b = np.array([123,134,156,167,189],dtype=np.int16)
print("Array a:",a)
print("Array a Datatype:",a.dtype)
print("Array a itemsize:",a.itemsize)
print("Array b:",b)
print("Array b Datatype:",b.dtype)
print("Array b itemsize:",b.itemsize)
# 10
a = np.array([10,20,30,40,50],dtype=np.int8)

b = np.array([111,222,333,444,555],dtype=np.int16)

c = np.array([1011,2022,3033,4044,5055],dtype=np.int32)

d = np.array([10011,20022,30033,40044,50055],dtype=np.int64)

print("DataType int8 Array:",a.dtype)
print("Itemsize int8 Array:",a.itemsize)
print("Max Value int8 Array:",np.max(a))
print("Min Value int8 Array:",np.min(a))
print("DataType int16 Array:",b.dtype)
print("Itemsize int16 Array:",b.itemsize)
print("Max Value int16 Array:",np.max(b))
print("Min Value int16 Array:",np.min(b))
print("DataType int32 Array:",c.dtype)
print("Itemsize int32 Array:",c.itemsize)
print("Max Value int32 Array:",np.max(c))
print("Min Value int32 Array:",np.min(c))
print("DataType int64 Array:",d.dtype)
print("Itemsize int64 Array:",d.itemsize)
print("Max Value int64 Array:",np.max(d))
print("Min Value int64 Array:",np.min(d))
