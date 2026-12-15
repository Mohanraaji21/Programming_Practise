'''Decorators let you add extra behavior to a function, without changing the function's code.

A decorator is a function that takes another function as input and returns a new function.'''

# Define the decorator first, then apply it with @decorator_name above the function.

def changecase(func):
    def inner_func():
        return func().upper()
    return inner_func

@changecase
def func():
    return "Hey there Mohy hehehe"

print(func())

'''By placing @changecase directly above the function definition, the function myfunction is being "decorated" with the changecase function.

The function changecase is the decorator.

The function myfunction is the function that gets decorated.'''


def changecase(func):
    def innerfunc():
        return func().upper()
    return innerfunc

@changecase
def one_func():
    return 'Hello Mohy'

@changecase
def another_func():
    return 'Hey there Jake'

print(one_func())
print(another_func())


################################################################_________________________________________________________________

def changecase(func):
    return func().upper()    # Testing whether this works without an inner function too

@changecase
def functionone():
    return 'Random idiotic test'

print(functionone)

################################################################___________________________________________________________________

'''Functions that require arguments can also be decorated, just make sure you pass the arguments to the wrapper function:
'''
def greetings(func):
    def innerfunc(name):
        return 'Hello there '+func(name)
    return innerfunc

@greetings
def func(name):
    return name.upper()

print(func('Mohy'))
print(func('Jake'))


#----------------------------------------------------------------------------------------------------------

'''*args and **kwargs
Sometimes the decorator function has no control over the arguments passed from decorated function, 
to solve this problem, add (*args, **kwargs) to the wrapper function, 
this way the wrapper function can accept any number, and any type of arguments, and pass them to the decorated function.'''

def changecase(func):
    def innerfunc(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return innerfunc

@changecase
def func(name):
    return 'Hello '+name

print(func('Mohttt'))

####################################-----------------------------------------------\


###### WILL SEE MORE DECORATORS SOON










