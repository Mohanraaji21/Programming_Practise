fruits = ('apple', 'banana', 'mango')
print(fruits)

numbers = 1,2,3
print(numbers)

#Tuple items are ordered, unchangeable, and allow duplicate values.

print(fruits[0])
print(fruits[1])
print(fruits[2])

print(len(fruits))

#To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.

oneValueTuple = ('apple',)
print(type(oneValueTuple))

notaTuple = ('apple')
print(type(notaTuple))

emptyTuple = ()
print(emptyTuple)

#A tuple can contain different data types:

tup = (1,'app', 56, 'wwt', True)
print(tup)

thistuple = tuple(('meow', 'bark', 'hoof'))
print(thistuple)

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[3:6])


if 'apple' in thistuple:
    print('We have apples in here')


'''Change Tuple Values
Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.

But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.'''

listFruits = list(fruits)
listFruits[0] = 'materwelon'
fruits = tuple(listFruits)

print(fruits)

'''Add Items
Since tuples are immutable, they do not have a built-in append() method, but there are other ways to add items to a tuple.

1. Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, add your item(s), and convert it back into a tuple.'''

listFruits.append('mosambi')
fruits = tuple(listFruits)
print(fruits)

'''2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple:'''

newFruit = ('cherry',)
fruits = fruits + newFruit
print(fruits)

listFruits = list(fruits)
listFruits.remove('cherry')
fruits = tuple(listFruits)
print(fruits)

sacrificeTuple = ('gew',1,54,'tewdf')
del sacrificeTuple


'''Unpacking a Tuple
When we create a tuple, we normally assign values to it. This is called "packing" a tuple:
But, in Python, we are also allowed to extract the values back into variables. This is called "unpacking":
'''

newfruits = ('apple', 'banana', 'orange')
(red, yellow, orange) = newfruits

print(red)
print(yellow)
print(orange)

#If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:

(greenRed, *mixColors) = fruits
print(greenRed)
print(mixColors)

#Looping in tuples

for x in fruits:
    print(x)

#loop through indexes

for x in range(len(fruits)):
    print(fruits[x])

#while loop
i=0

while i < len(fruits):
    print(fruits[i])
    i += 1

#MULTIPLY TUPLES    

newFruitsMul = fruits * 2
print(newFruitsMul)


'''Python has two built-in methods that you can use on tuples.

Method	Description
count()	Returns the number of times a specified value occurs in a tuple
index()	Searches the tuple for a specified value and returns the position of where it was found'''

numTuple = (1,3,1,6,4,2,7,2,2,6,18,4,6664,3,42,23)

print(numTuple.count(6))
print(numTuple.index(23))
