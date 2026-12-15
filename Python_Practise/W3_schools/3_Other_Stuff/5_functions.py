'''A function is a block of code which only runs when it is called.

A function can return data as a result.

A function helps avoiding code repetition.'''

#In Python, a function is defined using the def keyword, followed by a function name and parentheses:

def myFunc():
    print('Hello this is myFunction')

myFunc()
myFunc()


def far_to_cel(farenheit):
    return (farenheit - 32) * 5 / 9

print(far_to_cel(30))
print(far_to_cel(100))
print(far_to_cel(200))

def greet():
    return 'Hello there'

greetings = greet()

print(greetings)

'''Information can be passed into functions as arguments.

Arguments are specified after the function name, inside the parentheses. You can add as many arguments as you want, just separate them with a comma.'''

def greet_with_name(name):
    print('Hello there, '+name)

greet_with_name('Mohy')
greet_with_name('Ven')
greet_with_name('Van')

def greet_else_default_name(name = 'Goku'):
    print('Hey there, '+name)

greet_else_default_name()
greet_else_default_name('Vegeta')


'''You can send any data type as an argument to a function (string, number, list, dictionary, etc.).

The data type will be preserved inside the function:'''


my_fruits = ['apple', 'orange', 'blueberry']

def fruit_function(fruits):
    for fruit in fruits:
        print(fruit)

fruit_function(my_fruits)

def fruits_get():
    return ['apple', 'banana', 'cherry']

fruits_from_return = fruits_get()
print(fruits_from_return[0])
print(fruits_from_return[1])
print(fruits_from_return[2])

#-----------------------------------------------------------------------------------------------------------------------------------

'''*args and **kwargs
By default, a function must be called with the correct number of arguments.

However, sometimes you may not know how many arguments that will be passed into your function.

*args and **kwargs allow functions to accept a unknown number of arguments.'''

'''Arbitrary Arguments - *args
If you do not know how many arguments will be passed into your function, add a * before the parameter name.

This way, the function will receive a tuple of arguments and can access the items accordingly:'''

def children(*kids):
    print('The youngest child is '+ kids[1])

children('Dhar', 'Moh', 'Van')


'''What is *args?
The *args parameter allows a function to accept any number of positional arguments.

Inside the function, args becomes a tuple containing all the passed arguments:'''

def arguments(*args):
    print('Type args', type(args))
    print('First argument', args[0])
    print('Second argument', args[1])
    print('All args', args)

arguments('first', 'second', 'third')


'''Using *args with Regular Arguments
You can combine regular parameters with *args.

Regular parameters must come before *args:'''

def greet_args(greetings, *names):
    for name in names:
        print(greetings, name)

greet_args('Hello', 'Van', 'Mohy', 'Dhar')


'''Practical Example with *args
*args is useful when you want to create flexible functions:

Example
A function that calculates the sum of any number of values:'''


def sum_with_args(*nums):
    total = 0
    for num in nums:
        total += num

    print(total)

sum_with_args(3,54,26,56,13)
sum_with_args(353,122,4,4,31,2,421)


def max_number(*nums):
    if len(nums) == 0:
        return None

    max = nums[0]
    for num in nums:
       if num > max:
          max = num

    print(max)

max_number(3,566,13,3,1,3,6,8,5,4)
max_number(900,31,44,1,34,55,666,351,135)



'''Arbitrary Keyword Arguments - **kwargs
If you do not know how many keyword arguments will be passed into your function, add two asterisks ** before the parameter name.

This way, the function will receive a dictionary of arguments and can access the items accordingly:

'''

def my_func(**names):
    print('The boys last name is '+names['lname'])

my_func(fname = 'Mohy', lname ='Jake')


'''What is **kwargs?
The **kwargs parameter allows a function to accept any number of keyword arguments.

Inside the function, kwargs becomes a dictionary containing all the keyword arguments:'''

def my_function(**myvar):
  print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function(name = "Tobias", age = 30, city = "Bergen")


'''Unpacking Lists with *
If you have values stored in a list, you can use * to unpack them into individual arguments:'''

def unpacking_func(a,b,c):
    print(a+b+c)

nums = [1,2,3]
unpacking_func(*nums)

'''Unpacking Dictionaries with **
If you have keyword arguments stored in a dictionary, you can use ** to unpack them:
'''

def dict_func(fname, lname):
    print('Hello', fname, lname)

nameDict = {'fname':'Mohy',
            'lname': 'Jake'}

dict_func(**nameDict)

####################################------------------------------------------------------------------------------------------------------

'''Local Scope
A variable created inside a function belongs to the local scope of that function, and can only be used inside that function.'''

def random_func():
    x = 200
    print(x)

# print(x)    --------- Throws error

random_func()

'''Function Inside Function
As explained in the example above, the variable x is not available outside the function, but it is available for any function inside the function:'''

def outer_func():
    x = 500
    def inner_func():
        print(x)
    inner_func()

outer_func()


'''Global Scope
A variable created in the main body of the Python code is a global variable and belongs to the global scope.

Global variables are available from within any scope, global and local.'''

y = 100

def func():
    print(y)

print(y)

func()

'''If you operate with the same variable name inside and outside of a function, 
Python will treat them as two separate variables, one available in the global scope (outside the function) 
and one available in the local scope (inside the function):'''

z = 300

def another_func():
    z = 500
    print(z)

another_func()
print(z)


'''Global Keyword
If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.

The global keyword makes the variable global.'''

def func():
    global x
    x = 400
    print(x)

func()
print(x)


# To change the value of a global variable inside a function, refer to the variable by using the global keyword:

x = 500

def func():
    global x
    x = 300
    print(x)

func()
print(x)

'''The nonlocal keyword is used to work with variables inside nested functions.

The nonlocal keyword makes the variable belong to the outer function.'''

def outer_func():
    x = 'Mohy'
    def inner_func():
        nonlocal x
        x = 'Jake'
    inner_func()
    print(x)

outer_func()

###################################################################################_________________________________________________________






















