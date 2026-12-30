import numpy as np
a = np.array([1,2,3,4])
b = np.array([5,6,7,8])
print("Addition:",(a+b))
print("substraction:",(a-b))
print("Multiplication:",(a*b))
print("Division:",(a/b))
print("Floor Divison:",(a//b))
print("Modulus:",(a%b))
print("Exponentiation:",(a**b))

# Scalar
a = np.array([1,2,3,4])
b = a + 5
print(b)

a = np.array([[1,2,3,4],
              [5,6,7,8]])
b = np.array([11,22,33,44])
print("Addition:",(a + b))
print("multiply:",(a*b))

try:
    a = np.array([[11,22,33,44],
                  [10,20,30,40]])
    b = np.array([[[1,2,3,4],
                   [5,6,7,8],
                   [9,10,11,12]]])
except ValueError:
    print(a+b)
    
a = np.sqrt([49,121,144])
print(a)

a = np.abs([-4,-5,6])
print(a)

a = np.power([4,5],3)
print(a)

a = np.exp([1,2])
print(a)

a = np.log([2])
print(a)

a = np.round([1.9,2.345,3.1478],2)
print(a)