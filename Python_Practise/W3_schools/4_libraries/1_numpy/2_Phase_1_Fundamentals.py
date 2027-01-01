'''1.1 What is NumPy?
NumPy (Numerical Python) is a Python library used for performing numerical and mathematical operations efficiently.

It provides a special data structure called a NumPy Array, which allows us to store and manipulate large amounts of numerical data.

Let's understand with an example.

Imagine you're building a Machine Learning model that predicts house prices.

You have the following dataset:
House	Area (sq. ft.)	Bedrooms	Age
A	1000	2	5
B	1500	3	8
C	2000	4	2
D	1200	2	10
Your model needs numerical data to learn patterns and make predictions.

You can represent this dataset using NumPy:'''


import numpy as np

house_arr = np.array([
    ['House', 'Area', 'Bedroom', 'Age'],
    ['A', 1000, 2, 5],
    ['B', 1500, 3, 8],
    ['C', 2000, 4, 2],
    ['D', 1200, 2, 10]
])

print(house_arr)


'''Before understanding NumPy arrays, you need to understand how they differ from normal Python lists.

Difference 1: Mathematical operations
Suppose you want to multiply every number by 2.

Using Python lists:'''
print('Difference 1 - Mathematical Operations')

nums = [1,2,3,4,5]
result = []

for num in nums:
    result.append(num * 2)

print(result)

'''
You need a loop to perform the operation on every element.

Using numpy Arrays'''

nums = np.array([1,2,3,4,5])
nums = nums*2
print(nums)

'''One line. No explicit loop required!
This is called vectorization. We'll explore it in detail in a later phase.

Difference 2: Adding elements
Python lists:'''
print('Difference 2 Adding elements')

a = [10, 20, 30]
b = [1,2,3]

c = a + b
print(c)

'''Numpy'''

a = np.array([10,20,30])
b = np.array([1,2,3])

c = a + b

print(c)

'''Difference 3: Data storage
Python lists can store different types of objects:'''

my_list = [10, 'String', True, 10.09]

'''NumPy arrays generally use a single data type for all their elements.
This consistent data storage helps NumPy perform numerical operations efficiently.'''

arr = np.array([1,2,3,4,5])
print(arr.dtype)





