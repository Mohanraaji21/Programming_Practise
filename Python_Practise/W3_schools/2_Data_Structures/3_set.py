#SET

#A set is a collection which is unordered, unchangeable*, and unindexed.
#* Note: Set items are unchangeable, but you can remove items and add new items.

newSet = {'apple', 'banana', 'cherry'}
print(newSet)

# The values True and 1 are considered the same value in sets, and are treated as duplicates
#  The values False and 0 are considered the same value in sets, and are treated as duplicates

anotherSet = {True, False, 0, 1}
anotherSet2 = {0, 1, True, False}

print(anotherSet)
print(anotherSet2)

# To determine how many items a set has, use the len() function.

print(len(newSet))

# A set can contain different data types:

set1 = {"abc", 34, True, 40, "male"}
print(set1)

print(type(set1))

# It is also possible to use the set() constructor to make a set.

setContrset = set(('baba','black', 'sheep', 'having', 'any', 'wool'))   # Just a funny output - {'any', 'sheep', 'having', 'baba', 'wool', 'black'} , nothing to do with anything, just found it funny
print(setContrset)

'''Access Items
You cannot access items in a set by referring to an index or a key.

But you can loop through the set items using a for loop, or ask if a specified value is present in a set, by using the in keyword.'''

for x in setContrset:
    print(x)

print('sheep' in setContrset)

print('black' not in setContrset)


'''Add Items
Once a set is created, you cannot change its items, but you can add new items.

To add one item to a set use the add() method.'''

newSet.add('orange')
newSet.add('Pumpkin')
print(newSet)

#To add items from another set into the current set, use the update() method.

newSet1 = {'cucumber'}
newSet.update(newSet1)

print(newSet)

#The object in the update() method does not have to be a set, it can be any iterable object (tuples, lists, dictionaries etc.).

newList = ['pomo', 'litchi']
newSet.update(newList)

print(newSet)

#To remove an item in a set, use the remove(), or the discard() method.

newSet.remove('cherry')
print(newSet)

# Note: If the item to remove does not exist, remove() will raise an error.
# Remove by using the discard() method:
# Note: If the item to remove does not exist, discard() will NOT raise an error.

newSet.discard('banana')
newSet.discard('banana')
print(newSet)

# You can also use the pop() method to remove an item, but this method will remove a random item, so you cannot be sure what item that gets removed.
# The return value of the pop() method is the removed item.

x = newSet.pop()
print(x)

# The clear() method empties the set:

thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)

# The del keyword will delete the set completely:

thisset = {"apple", "banana", "cherry"}
del thisset


'''Join Sets
There are several ways to join two or more sets in Python.

The union() and update() methods joins all items from both sets.

The intersection() method keeps ONLY the duplicates.

The difference() method keeps the items from the first set that are not in the other set(s).

The symmetric_difference() method keeps all items EXCEPT the duplicates.'''


#The union() method returns a new set with all items from both sets.

set1 = {'a', 'b', 'c'}
set2 = {1,2,3}
set3 = set1.union(set2)

print(set3)

# You can use the | operator instead of the union() method, and you will get the same result.

set3 = set1 | set2
print(set3)

# When using a method, just add more sets in the parentheses, separated by commas:

set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

set5 = set1.union(set2, set3, set4)
print(set5)

# When using the | operator, separate the sets with more | operators:

set5 = set1 | set2 | set3 | set4
print(set5)

# The union() method allows you to join a set with other data types, like lists or tuples.

x = [4,5,6]
y = ('one', 'two', 'three')
yset = {'hehe', 'haha'}

z = yset.union(x, y)
print(z)

# The intersection() method will return a new set, that only contains the items that are present in both sets.

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.intersection(set2)
print(set3)

#You can use the & operator instead of the intersection() method, and you will get the same result.

set3 = set1 & set2
print(set3)

#Note: The & operator only allows you to join sets with sets, and not with other data types like you can with the intersection() method.

#The difference() method will return a new set that will contain only the items from the first set that are not present in the other set.

set3 = set1.difference(set2)
print(set3)

#The symmetric_difference() method will keep only the elements that are NOT present in both sets.

set3 = set1.symmetric_difference(set2)
print(set3)


'''Python frozenset
frozenset is an immutable version of a set.

Like sets, it contains unique, unordered, unchangeable elements.

Unlike sets, elements cannot be added or removed from a frozenset.'''

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))

