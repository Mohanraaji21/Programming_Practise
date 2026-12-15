'''NumPy is a Python library.

NumPy is used for working with arrays.

NumPy is short for "Numerical Python".
It also has functions for working in domain of linear algebra, fourier transform, and matrices.'''


import numpy as np

arr = np.array([1,2,3,4,5])

print(arr)
print(type(arr))

'''Why is NumPy Faster Than Lists?
NumPy arrays are stored at one continuous place in memory unlike lists, so processes can access and manipulate them very efficiently.

This behavior is called locality of reference in computer science.

This is the main reason why NumPy is faster than lists. Also it is optimized to work with latest CPU architectures.'''

print(np.__version__)

'''Create a NumPy ndarray Object
NumPy is used to work with arrays. The array object in NumPy is called ndarray.
We can create a NumPy ndarray object by using the array() function.'''

# To create an ndarray, we can pass a list, tuple or any array-like object into the array() method, and it will be converted into an ndarray:

arr = np.array((1,2,3,4,5))
print(arr)

# 0-D arrays, or Scalars, are the elements in an array. Each value in an array is a 0-D array.
zeroDarr = np.array(47)
print(zeroDarr)

# 1-D array - An array that has 0-D arrays as its elements is called uni-dimensional or 1-D array.

oneDarr = np.array((5,4,3,2,1))
print(oneDarr)

'''An array that has 1-D arrays as its elements is called a 2-D array.

These are often used to represent matrix or 2nd order tensors.'''

twoDarr = np.array(([1,2,3], [4,5,6]))
print(twoDarr)

# An array that has 2-D arrays (matrices) as its elements is called 3-D array.

threeDarr = np.array([[[1,2,3], [4,5,6]],[[7,8,9],[10,11,12]]])
print(threeDarr)


print(zeroDarr.ndim)
print(oneDarr.ndim)
print(twoDarr.ndim)
print(threeDarr.ndim)

# When the array is created, you can define the number of dimensions by using the ndmin argument.

arr = np.array([1,2,3,4,5], ndmin=5)
print(arr)
print(type(arr))
print(arr.ndim)

# The indexes in NumPy arrays start with 0, meaning that the first element has index 0, and the second has index 1 etc.

arr = np.array(['mohy', 'jake', 'van', 'dhar', 'bomb'])

print(arr[0])
print(arr[1])