import numpy as np
# 1
a = np.array([10,20,30])
b = np.array([40,50,60])
result = np.concatenate((a,b))
print("Concatenated Array:",result)
# 2
a = np.array([1,2,3])
b = np.array([4,5,6])
result = np.concatenate((a,b))
print(result)
# 3
a = np.array([10,20])
b = np.array([30,40])
c = np.array([50,60])
result = np.concatenate((a,b,c))
print(result)
# 4
a = np.array([[1,2,3],[4,5,6]])
b = np.array([[7,8,9],[10,11,12]])
result = np.concatenate((a,b),axis=0)
print(result)
# 5
a = np.array([[1,2,3],[4,5,6]])
b = np.array([[7,8,9],[10,11,12]])
result = np.concatenate((a,b),axis=1)
print(result)
# 6
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
result = np.concatenate((a,b),axis=0)
print(result)
print("Shape:",result.shape)
# 7
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
result = np.concatenate((a,b),axis=1)
print(result)
print("Shape:",result.shape)
# 8
a = np.array([[1,2,3],[4,5,6]])
b = np.array([[7,8],[9,10]])
try:
    result = np.concatenate((a,b),axis=0)
    print(result)
    
except ValueError as e:
    print("Error:",e)
# 9
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
result = np.concatenate((a,b),axis=None)
print(result)
# 10
student1 = np.array([80,85,90])
student2 = np.array([75,88,92])
student3 = np.array([70,82,95])
result = np.concatenate((student1,student2,student3))
print("Students Marks:",result)