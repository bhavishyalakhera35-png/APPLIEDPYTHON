import numpy as np
# 1
a = np.array([11.2,22.1,33.1,44.2],dtype=np.float16)
int_arr = a.astype(np.int32)
# 2
print("Original Array:",a)
print("Converted Array:",int_arr)
# 3
print("Original Array DataType:",a.dtype)
print("Converted Array DataType:",int_arr.dtype)
# 4
a = np.array([11111,22222,33333,44444,55555],dtype=np.int32)
float_arr = a.astype(np.float64)
# 5
float_arr1 = float_arr.astype(np.float32)
print("float64 Array:",float_arr)
print("float32 Array:",float_arr1)
# 6
a = np.array([11,21,13,14,15],dtype=np.float32)
print("Float Array:",a)
# 7
a = np.array([14211,63638,337576,753668],dtype=np.int64)
int_arr = a.astype(np.int8)
print("Integer Array:",int_arr)
# 8
a = np.array([10.5,20.7,30.9,40.2],dtype=np.float64)
int_arr = a.astype(np.int32)
print("Original Array:",a)
print("Original Array DataType:",a.dtype)
print("Converted Array:",int_arr)
print("Converted Array DataType:",int_arr.dtype)
# 9
a = np.array([10,20,30],dtype=np.int32)
b = np.array([100,200,300],dtype=np.int64)
new_arr = b.astype(np.int32)
print("Original Array:",b)
print("Original Array DataType:",b.dtype)
print("Converted Array:",new_arr)
print("Converted Array DataType:",new_arr.dtype)
# 10
a = np.array([10.5,20.5,30.5,40.5])
int_arr = a.astype(np.int32)
print("Original Array:",a)
print("Integer Array:",int_arr)
b = np.array([100,200,300,400],dtype=np.int64)
small_arr = b.astype(np.int8)
print("Original Array:",b)
print("Converted Array:",small_arr)



