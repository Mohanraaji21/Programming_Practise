'''Python Conditions and If statements
Python supports the usual logical conditions from mathematics:

Equals: a == b
Not Equals: a != b
Less than: a < b
Less than or equal to: a <= b
Greater than: a > b
Greater than or equal to: a >= b
These conditions can be used in several ways, most commonly in "if statements" and loops.

An "if statement" is written by using the if keyword.'''


a = 33
b = 200
if b > a:
  print("b is greater than a")


''' How If Statements Work
The if statement evaluates a condition (an expression that results in True or False). If the condition is true, the code block inside the if statement is executed. If the condition is false, the code block is skipped.

Example
Checking if a number is positive:'''


number = 15
if number > 0:
  print("The number is positive")


'''The elif keyword allows you to check multiple expressions for True and execute a block of code as soon as one of the conditions evaluates to True.

'''

a = 33
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")


score = 75

if score > 90:
  print('Grade A')
elif score > 80:
  print('Grade B')
elif score > 70:
  print('Grade C')
else:
  print('FAIL')


# You can have if statements inside if statements. This is called nested if statements.

x = 41

if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")



'''The pass Statement
if statements cannot be empty, but if you for some reason have an if statement with no content, put in the pass statement to avoid getting an error.
The pass statement is a null operation - nothing happens when it executes. It serves as a placeholder.

'''


a = 33
b = 200

if b > a:
  pass


'''Why Use pass?
The pass statement is useful in several situations:

When you're creating code structure but haven't implemented the logic yet
When a statement is required syntactically but no action is needed
As a placeholder for future code during development
In empty functions or classes that you plan to implement later
pass in Development
During development, you might want to sketch out your program structure before implementing the details. The pass statement allows you to do this without syntax errors.'''

age = 20

if age < 18:
  pass # TODO: Add underage logic later
else:
  print("Access granted")




