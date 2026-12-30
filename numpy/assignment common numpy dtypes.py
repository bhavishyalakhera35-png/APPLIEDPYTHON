# 1
import numpy as np
arr = np.array([10,20,30,40,50],dtype=np.int8)
print("Array:",arr)
print("DataType:",arr.dtype)
# 2
import numpy as np
arr = np.array([100,200,300,400],dtype=np.int32)
print("Array:",arr)
print("DataType:",arr.dtype)
# 3
import numpy as np
arr = np.array([11111,22222,33333,44444,55555],dtype=np.int64)
print("Array:",arr)
print("DataType:",arr.dtype)
# 4
import numpy as np
arr = np.array([0,50,100,150,200,255],dtype=np.uint8)
print("Array:",arr)
print("Data Type:",arr.dtype)
# 5
import numpy as np
arr1 = np.array([10.5,20.5,30.5,40.5],dtype=np.float32)
arr2 = np.array([10.5,20.5,30.5,40.5],dtype=np.float64)
print("Array 1:",arr1)
print("DataType:",arr1.dtype)
print("Array2:",arr2)
print("DataType:",arr2.dtype)
# 6
import numpy as np
arr = np.array([True,False,True,False],dtype=np.bool_)
print("Array:",arr)
print("Data Type:",arr.dtype)
# 7
import numpy as np
arr = np.array([2+3j,4+5j,5+6j],dtype=np.complex64)
print("Array:",arr)
print("Data Type:",arr.dtype)
# 8
import numpy as np
arr = np.array(["Python","Numpy","Pandas"],dtype=np.str_)
print("Array:",arr)
print("Data Type:",arr.dtype)
# 9
import numpy as np
arr = np.array([10,"Python",3.14,True])
print("Array:",arr)
print("Data Type:",arr.dtype)
# 10
import numpy as np
arr1 = np.array([10,20,30],dtype=np.int32)
print("Array:",arr1)
print("Data Type:",arr.dtype)
arr2 = np.array([100,200,300],dtype=np.int64)
print("Array:",arr2)
print("Data Type:",arr.dtype)
arr3 = np.array([0,50,100],dtype=np.uint8)
print("Array:",arr3)
print("Data Type:",arr.dtype)
arr4 = np.array([10.5,20.5,30.5],dtype=np.float32)
print("Array:",arr4)
print("Data Type:",arr.dtype)
arr5 = np.array([1.25,2.50,3.75],dtype=np.float64)
print("Array:",arr5)
print("Data Type:",arr.dtype)
arr6 = np.array([True,False,True],dtype=np.bool_)
print("Array:",arr6)
print("Data Type:",arr.dtype)
arr7 = np.array([2+3j,3+4j,4+5j],dtype=np.complex64)
print("Array:",arr7)
print("Data TYpe:",arr.dtype)
arr8 = np.array(["Python","Numpy","Pandas"],dtype=np.str_)
print("Array:",arr8)
print("Data Type:",arr.dtype)
arr9 = np.array([10,"Python",20.5],dtype=np.object_)
print("Array:",arr9)
print("Data Type:",arr.dtype)