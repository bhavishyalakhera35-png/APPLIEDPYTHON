# write a program  to create 1-D Numpy array containing the values 10,20,30,40,and 50.Display the array.
import numpy as np

arr = np.array([10,20,30,40,50]) 
print(arr)

# write a program to create a 2-D Numpy array with 2 rows and 4 columns using the value 1 to 8.Display the array.
import numpy as np

arr = np.array([[1,2,3,4],
                [5,6,7,8]])
print(arr)

# Create a 3-D Numpy array with two layers.Each layer must contain 2 rows and 2 columns.Use different values in the two layers and display the result.
import numpy as np

arr = np.array([
    [[1,2],
     [3,4]],
    
    [[5,6],
     [7,8]]
])
print(arr)

# Create a 2-D Numpy array representing student marks and display it.
import numpy as np

marks = np.array([
    [72,84,90],
    [65,78,88],
    [88,91,79]
])
print("Student Marks:")
print(marks)

# Create a 1-D array of five values and print the array's number of dimensions using Numpy property.
import numpy as np

arr = np.array([10,20,30,40,50])

print("Array:", arr)
print("Number of dimensions:",arr.ndim)

# Create a 2-D Numpy array containing 3 rows and 4 columns.Display the array and its number of dimensions.
import numpy as np

arr = np.array([[1,2,3,4],[5,6,7,8,],[9,10,11,12]])
print("2-D Array:",arr)
print("Number of dimensions:",arr.ndim)



