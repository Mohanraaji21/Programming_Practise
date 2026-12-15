# Strings practice
# Quotes

print('hello')
print("hello")  #Both are same

print("Hello I'm Mohan")
print('Hey there, it is me "The Mohy" hehe')

#multiline
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
#print(a)


'''
Strings are Arrays
Like many other popular programming languages, strings in Python are arrays of unicode characters.

However, Python does not have a character data type, a single character is simply a string with a length of 1.

Square brackets can be used to access elements of the string.
'''

b = "Hello"
print(b[2])
print(b[4])

'''Looping Through a String
Since strings are arrays, we can loop through the characters in a string, with a for loop.'''

for x in 'banana':
    print(x)

'''To get the length of a string, use the len() function.'''

print(len(b))

'''To check if a certain phrase or character is present in a string, we can use the keyword in.'''

text = 'the best things in life is for free'
print('free' in text)

if 'free' in text:
    print('free is in the text')

if 'mohy' not in text:
    print('no sign of mohy')

#Slice
x = "Hello, World!"
print(x[2:5])

#Slice from the start
print(x[:5])

#Slice to the end
print(x[2:])

# Negative Indexing
print(x[-5:-2])

#uppercase
print(x.upper())

#lowercase
print(x.lower())

#strip
y = "hehehehespace       "
print("'"+y.strip()+"'")

# Replace letter
print(x.replace('H', 'M'))

#split
print(x.split(','))
print(x.split('o'))
print(x.split('l'))

# Format strings - F-Strings

age = 23
text = f"Hell0, I'm {age}"
print(text)

