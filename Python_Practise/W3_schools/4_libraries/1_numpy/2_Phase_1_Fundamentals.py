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

########################################################################################################################

'''1.3 Why is NumPy used in AI/ML?
This is particularly important because you aren't learning NumPy just to learn another Python library.

You're learning it because numerical computation is at the heart of Machine Learning.

Let's look at some practical applications.

1. Working with datasets

ML models work with numerical data represented as arrays and matrices.
X = np.array([
    [1000, 2],
    [1500, 3],
    [2000, 4]
])


Here, X contains the features used by a model.

2. Mathematical calculations

Machine Learning algorithms perform mathematical operations such as:
- Mean and standard deviation.
- Matrix multiplication.
- Addition and subtraction.
- Statistical calculations.
NumPy provides functions for these operations.

3. Data preprocessing

Before feeding data into an ML model, we often need to:
- Normalize values.
- Standardize features.
- Handle missing values.
- Transform data into appropriate shapes.
NumPy helps perform these operations.

4. Neural networks and deep learning

Neural networks involve mathematical operations on large arrays of numbers.

For example:
[
Output = XW + b
]

Where:
- (X) = Input data.
- (W) = Weights.
- (b) = Bias.
- (Output) = Result.
NumPy provides the array and matrix operations needed to understand and implement these calculations.

5. Foundation for other libraries

Many popular AI/ML and Data Science libraries use NumPy arrays or work closely with NumPy.
Library	Purpose
Pandas	Data manipulation and analysis
Scikit-learn	Machine Learning
Matplotlib	Data visualization
SciPy	Scientific computing
TensorFlow	Deep Learning
PyTorch	Deep Learning
You don't need to master NumPy before touching these libraries, but a good understanding makes working with them considerably easier.
1.4 Installing and importing NumPy
If you haven't installed NumPy yet, open your terminal or command prompt.

Run:
pip install numpy


If you're using Jupyter Notebook:
!pip install numpy


To check whether it's installed:
import numpy as np

print(np.__version__)


Example output:
2.x.x


Your exact version may differ.
Why do we write import numpy as np?
Let's break it down:
import numpy as np


- import tells Python to load a library.
- numpy is the library name.
- as np gives it a shorter alias.
Instead of writing:
numpy.array([10, 20, 30])


We can write:
np.array([10, 20, 30])


This is the widely accepted convention in the Python Data Science ecosystem.'''


#######################################################################################################################


'''
2. Creating NumPy Arrays
2.1 np.array()

Example 1: Creating a 1D array
'''

arr = np.array([1,2,3,4,5])
print(arr)

'''Example 2: Creating a 2D array'''

arr = np.array([
    [1,2,3,4,5],
    [6,7,8,9,10]
])

print(arr)

'''Example 3: Creating a 3D array'''

arr = np.array([
    [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ],
    [
        [11,22,33],
        [44,55,66],
        [77,88,99]
    ]
])

print(arr)

'''2.2 np.zeros()
Creates an array filled entirely with zeros.'''

zer_arr = np.zeros(5, dtype=int)

print(zer_arr)

'''Creating a 2D array:'''

zer_arr = np.zeros((4,5), dtype=int)
print(zer_arr)

# 4 - number of rows
# 5 - number of cols

'''AI/ML application:

Imagine you need to initialize a matrix of weights or create a placeholder array before filling it with values.
Note: Actual neural network weights are commonly initialized with random values rather than all zeros.'''

'''2.3 np.ones()
Creates an array filled entirely with ones.'''

one_arr = np.ones(3, dtype=int)
print(one_arr)

'''rest is same as zeros()
AI/ML application:

Useful when creating arrays of ones for mathematical operations, masks or initializing certain values.'''





