'''List items are ordered, changeable, and allow duplicate values.

List items are indexed, the first item has index [0], the second item has index [1] etc.'''

numlist = [1,2,3,4,5]
fruitlist = ['apple', 'mango', 'orange']

#List length

print('num list length', len(numlist))
print('fruit list lenght', len(fruitlist))

#List data types
#List can be of any data type and a list can contain multiple data types

mixlist = [1, 'boo', True]
print(mixlist)


'''type()
From Python's perspective, lists are defined as objects with the data type 'list':

<class 'list'>'''

print(type(mixlist))

'''List Constructor'''

listCon = list((1, 'man', 'woman', 50))
print(listCon)

# Accessing the list

numlist = [1,2,3,4,5,6,7,8,9,10]

print(numlist[3])
print(numlist[-1])


# Change items in the list

names = ['Van', 'Mohy', 'Dharr', 'Vidh']
names[1] = 'Mohan'

print(names)

names[1:3] = ['Mohannn', 'Thaaarrr']
print(names)

#If you insert more items than you replace, the new items will be inserted where you specified, and the remaining items will move accordingly:

names[1:2] = ['Man', 'Woman']
print(names)

# If you insert less items than you replace, the new items will be inserted where you specified, and the remaining items will move accordingly:
# Note: The length of the list will change when the number of items inserted does not match the number of items replaced.

names[1:6] = 'mathi'
print(names)

names.insert(1,'hehe')
print(names)

# To append elements from another list to the current list, use the extend() method.

offices = ['Google', 'microsoft', 'amazon', 'Grid Dynamics']
names.extend(offices)

print(names)

# Add Any Iterable
# The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).

snacksTuple = ('cookies', 'hanobar', 'muruku', 'laddu')
offices.extend(snacksTuple)
print(offices)

names.append('random')

#The remove() method removes the specified item.

names.remove('a')
names.remove('t')
print(names)

#The pop() method removes the specified index.

names.pop(4)
print(names)

# If you do not specify the index, the pop() method removes the last item.
names.pop()
print(names)


#looping through the list

newList = [1,2,3,4,5,6,7,8,9,10]

for x in newList:
    print(x)

for i in range(len(newList)):
    print(newList[i], end="")

i = 0
print()
while i < len(newList):
    print(newList[i], end="")
    i += 1


#List Comprehension offers the shortest syntax for looping through lists:

[print(x) for x in newList]


#sort list


randomNumList = [5,3,67,2,12,3,6,5,8,9,3545,134,7,23,6,57,5,425,6,23,4,3154,12,3]
randomNameList = ['Greg', 'Chase', 'Omar', 'House', 'Wilson', 'Cameron', 'Cuddy', 'Walter', 'Jesse']
AlphanumericMix = [34, 62,123, 'Nigg', 'Sadda', 'Ginger', '911', 'Miguel', 'O', 'Hara', 323, 56, 89, 69, 67]

# print(randomNumList.sort())
# print(randomNameList.sort())
# print(AlphanumericMix.sort())

randomNameList.sort()
randomNumList.sort()
#AlphanumericMix.sort()   # Can't sort the Alphanumeric mix. Only either str or int

print(randomNameList)
print(randomNumList)
#print(AlphanumericMix)

#reverse sort

randomNumList.sort(reverse=True)
print(randomNumList)

#You can also customize your own function by using the keyword argument key = function.

#The function will return a number that will be used to sort the list (the lowest number first):

def myfunc(n):
    return abs(n-50)

thisList = [50, 65, 24, 89, 100, 20, 100, 45]
thisList.sort(key=myfunc)


# Here in this function we find the difference of numbers with 50, so the sort function sorts number according to how close they are to 50
print(thisList)

#Case Insensitive Sort
#By default the sort() method is case sensitive, resulting in all capital letters being sorted before lower case letters:

CaseList = ['Zoohan', 'vanma', 'Yharrrrrrrrr', 'vid', 'san', 'Gok']
CaseList.sort()

print(CaseList)

#Luckily we can use built-in functions as key functions when sorting a list.
#So if you want a case-insensitive sort function, use str.lower as a key function:

CaseList.sort(key = str.lower)
print(CaseList)

#To reverse without sorting,

Dummy = [1,24,5,74,5,134,3]
Dummy.reverse()

print(Dummy)


# Copy a List
# You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, and changes made in list1 will automatically also be made in list2.

Dummy2 = Dummy.copy()
print(Dummy2)

#You can also make a copy of a list by using the : (slice) operator.

Dummy3 = Dummy2[:]
print(Dummy3)

#Another way to make a copy is to use the built-in method list().

Dummy4 = list(Dummy3)
print(Dummy4)


'''Join Two Lists
There are several ways to join, or concatenate, two or more lists in Python.

One of the easiest ways are by using the + operator.'''

list1 = ['a', 'b', 'c']
list2 = [1,2,3]
list3 = list1 + list2

print(list3)

list4 = list2.copy()

for x in list1:
    list4.append(x)

print(list4)

list5 = list2.copy()

list5.extend(list1)
print(list5)


'''List comprehension:

A list comprehension in Python is a concise, single-line syntax for creating a 
new list by transforming and optionally filtering items from an existing iterable 
(such as a list, tuple, string, or range()).'''

#      new_list = [expression for item in iterable if condition]

'''    new_list = [expression
                   for item in iterable
                   if condition]          '''

'''
Common Examples

1. Transforming Elements

Replace a standard for loop when modifying every item in a sequence'''

n = [1,2,3,4,5]
pow_list = [x**2 for x in n]

print(pow_list)

'''
2. Filtering Elements (if)

Add an if clause at the end to keep only items matching a rule:'''

even_list = [num for num in n if num%2 == 0]
print(even_list)


'''
3. Conditional Transformation (if-else)

Place an if-else expression before the for keyword to assign different values based on a condition:'''

even_pow_list = [num**2 for num in n if num%2 == 0]
print(even_pow_list)

'''
4. Nested Loops (Flattening a Matrix)

Combine multiple for clauses to flatten nested lists'''

matrix = [[1,2],
          [3,4],
          [5,6]]

flat_list = [num
             for row in matrix
             for num in row]

print(flat_list)


#### A problem solving question for list comprehension

'''. Understand the problem
We are given four integers:
- x – maximum value for the first coordinate.
- y – maximum value for the second coordinate.
- z – maximum value for the third coordinate.
- n – the sum that we must exclude.
Suppose the input is:
1112



We need to generate all possible combinations of three coordinates:
- i ranges from 0 to 1.
- j ranges from 0 to 1.
- k ranges from 0 to 1.
So the possible coordinates are:
[0, 0, 0][0, 0, 1][0, 1, 0][0, 1, 1][1, 0, 0][1, 0, 1][1, 1, 0][1, 1, 1]



There are (2 times 2 times 2 = 8) possible coordinates.

But we must exclude coordinates whose sum equals n, which is 2.

For example:
- [0, 1, 1] → sum = 2 → Exclude.
- [1, 0, 1] → sum = 2 → Exclude.
- [1, 1, 0] → sum = 2 → Exclude.
The remaining coordinates are our answer.'''

# FOr the example.

x = 1
y = 1
z = 1
n = 2

out_list = []

for i in range(x+1):
    for j in range(y+1):
        for k in range(z+1):
            if i+j+k != n:
                out_list.append([i,j,k])

print(out_list)

'''LIST COMPREHENSION METHOD'''

out_list = [[i,j,k]
            for i in range(x+1)
            for j in range(y+1)
            for k in range(z+1)
            if i+j+k != n]

print(out_list)

