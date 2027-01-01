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


'''Create Arrays Without Typing the Values
In the chapter about creating arrays, you typed every value in a list.

Often you need an array of a certain size before you have the values, for example to fill it in later.

NumPy has functions that create such arrays for you.

'''

zero_arr = np.zeros(5)

print(zero_arr)

# To create a 2-D array, give the shape as a tuple: first the number of rows, then the number of columns:

two_zero_arrs = np.zeros((2,3))
print(two_zero_arrs)

'''Choose the Data Type
Use the dtype argument to get integers instead of floats:'''

int_arrs_zeros = np.zeros(5, dtype=int)

print(int_arrs_zeros)

'''Array of Ones
The ones() function works the same way, but every value is 1:'''

ones_arr = np.ones(5)
print(ones_arr)

ones_int_arr = np.ones(5, dtype=int)
print(ones_int_arr)

'''Array With Any Value
The full() function fills the array with a value that you choose.

The first argument is the shape, and the second argument is the value'''

full_arr = np.full(4, 6)
print(full_arr)

full_arr_mult = np.full((2,3), 5)
print(full_arr_mult)

'''The arange() Function
The arange() function works like the Python range() function, but it returns a NumPy array:'''

arange_arr = np.arange(5)

print(arange_arr)

'''Start and End
Give two arguments to choose where the range starts and ends:'''

range_arr = np.arange(3,9)
print(range_arr)

'''Step
A third argument sets the step, the distance between the numbers:

Example
Count from 0 to 20 (not included) in steps of 5:'''

step_arr = np.arange(0,20,5)
print(step_arr)


