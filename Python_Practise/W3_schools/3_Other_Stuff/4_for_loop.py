fruits = ['apples', 'mango', 'pineapple', 'cherry']

for fruit in fruits:
    print(fruit)

for letters in 'banana':
    print(letters)

for fruit in fruits:
    print(fruit)
    if fruit == 'pineapple':
        break

for fruit in fruits:
    if fruit == 'mango':
        continue
    print(fruit)

for i in range(6):
    print(i)

for i in range(4,8):
    print(i)

#The range() function defaults to increment the sequence by 1, however it is possible to specify the increment 
# value by adding a third parameter: range(2, 30, 3):

for i in range(1, 30, 3):
    print(i)



for i in range(6):
    print(i)
else:
    print('finally finished')

#If the loop breaks, the else block is not executed.

for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")

adj = ["red", "big", "tasty"]
fruits2 = ["apple", "banana", "cherry"]

for x in fruits2:
    for y in adj:
        print(x, y)

#for loops cannot be empty, but if you for some reason have a for loop with no content, put in the pass statement to avoid getting an error.

for x in [0,1,2]:
    pass

