#ARRAYS
# Arrays are used to store multiple values in a single variable

cars = ['Ford', 'Volvo', 'BMW']

# An array can hold many values under a single name, and you can access the values by referring to an index number.

#Get the value of the first array item:

print(cars[0])

# Modify the first value of the cars

cars[0] = 'Chevorlet'

print(cars[0])

x = len(cars)
print(x)

'''Looping Array Elements
You can use the for in loop to loop through all the elements of an array.'''

for car in cars:
    print(car)

for i in range(0, len(cars)):
    print(cars[i])

'''Adding Array Elements
You can use the append() method to add an element to an array.'''

cars.append('Honda')
cars.append('Lambo')

for car in cars:
    print(car)

'''Removing Array Elements
You can use the pop() method to remove an element from the array.'''

cars.pop()
print(cars)

cars.pop(2)
print(cars)

cars.remove('Volvo')
print(cars)

