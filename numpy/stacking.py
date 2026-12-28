import numpy as np
arr1 = np.array([11,22,33,44,55])
print(arr1)
arr2 = np.array([10,20,30,40,50])
print(arr2)
print(np.vstack((arr1,arr2))) # vstack

print(np.hstack((arr1,arr2))) # hstack

# splitting
# Equal split
try:
    a = np.array([1,2,3,4,5,6,7,8,9])
    parts = np.split(a,5)
except ValueError:
    print("Handling value error")

# Unequal split
b = np.array([1,2,3,4,5,6,7,8,9])
parts = np.array_split(b,5)
print(parts)

# Equal split
d = np.array([1,2,3,4,5,6,7,8,])
parts = np.array_split(d,4)
print(parts)

# using dstack()
a = np.array([[1,2], 
              [3,4]])
b = np.array([[5,6],
              [7,8]])
c = np.dstack((a,b))
print(c)
print(c.shape)

# Axis-based stacking
a = ([[1,2],
      [3,4]])
b = ([[5,6],
      [7,8]])
z = np.dstack((a,b))
print(z.shape)
print(z.ndim)
print(np.stack((a,b),axis=0))
print(np.stack((a,b),axis=1))
print(np.stack((a,b),axis=2))

