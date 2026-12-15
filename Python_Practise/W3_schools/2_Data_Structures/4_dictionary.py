thisDict = {
    'Brand': 'Ford',
    'Model': 'Mustang',
    'year': 1964 
}

print(thisDict)

'''Dictionary Items
Dictionary items are ordered, changeable, and do not allow duplicates.

Dictionary items are presented in key:value pairs, and can be referred to by using the key name.'''

print(thisDict['Brand'])
print(thisDict['Model'])
print(thisDict['year'])

#Duplicate values will overwrite existing values:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)

print(len(thisdict))

thisdict = {
    'brand': 'Ford',
    'model': 'Mustang',
    'year': 2020,
    'colors': ['red', 'yellow', 'blue']
}

print(thisdict)

nameDict = dict(name = 'Mohy', model = 'cheverlot', year = '2003')
print(nameDict)

#There is also a method called get() that will give you the value.

print(nameDict.get('name'))

#The keys() method will return a list of all the keys in the dictionary.

x = nameDict.keys()
print(x)

#Add a new item to the original dictionary, and see that the keys list gets updated as well:

nameDict['age'] = 23

print(nameDict)

# The values() method will return a list of all the values in the dictionary.

print(nameDict.values())

#Make a change in the original dictionary, and see that the values list gets updated as well:

nameDict['age'] = 45

print(nameDict)

#The items() method will return each item in a dictionary, as tuples in a list.

print(nameDict.items)

if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")

#The update() method will update the dictionary with the items from the given argument.

nameDict.update({'age':400})

print(nameDict)



# Adding an item to the dictionary is done by using a new index key and assigning a value to it:
#The update() method will update the dictionary with the items from a given argument. If the item does not exist, the item will be added.

nameDict['occupation'] = 'unemployed'

print(nameDict)

#The pop() method removes the item with the specified key name:

nameDict.pop('model')

print(nameDict)

#The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead):

nameDict.popitem()

print(nameDict)

#The del keyword removes the item with the specified key name:
#The del keyword can also delete the dictionary completely:

del nameDict['age']

print(nameDict)

#The clear() method empties the dictionary:

nameDict.clear()
print(nameDict)

nameDict['name'] = 'Mohy'
nameDict['gender'] = 'male'
nameDict.update({'age':23})
nameDict.update({'occupation':'unemployed'})


#When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.

for x in nameDict:
  print(x)

for x in nameDict:
  print(nameDict[x])

for x in nameDict:
  print(x,' : ',nameDict[x])

for x in nameDict.values():
  print(x)

for x in nameDict.keys():
  print(x)

for x in nameDict.items():
  print(x)


for x, y in nameDict.items():
  print(x, y)

#Make a copy of a dictionary with the copy() method:

newName = nameDict.copy()
print(newName)

# Make a copy of a dictionary with the dict() function:

anotherNew = dict(newName)
print(anotherNew)


'''Nested Dictionaries
A dictionary can contain dictionaries, this is called nested dictionaries.'''


RapidTeam = {
  'Vanmathi':{
    'age': 24,
    'DoB': 'Feb 21 2004',
    'occupation': 'Software Engineer',
    'marital status': 'unmarried',
    'likes': 'eating snacks and parotta'
  },
  'Mohy':{
    'age': 23,
    'DoB': 'Jan 21 2003',
    'occupation': 'Ex-JSE, currently unemployed',
    'marital status': 'Only dreams',
    'likes': 'Painting'
  },
  'Dharani':{
    'age': 24,
    'DoB': 'Jan 20 2004',
    'occupation': 'Software Engineer',
    'marital status': 'Married to work',
    'likes': 'Only work'
  },
  'Vidhya': {
    'age': 24,
    'DoB': 'Jan 03 2004',
    'occupation': 'Junior Software Engineer',
    'marital status': 'Does not marry',
    'likes': 'roaming around, eating food'
  }
}

print(RapidTeam)


# Create three dictionaries, then create one dictionary that will contain the other three dictionaries:

child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}

print(myfamily)

print(RapidTeam['Vanmathi']['age'])
print(RapidTeam['Dharani']['occupation'])
print(RapidTeam['Mohy']['likes'])

