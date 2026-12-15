'''Recursion
Recursion is when a function calls itself.

Recursion is a common mathematical and programming concept. It means that a function calls itself. 
This has the benefit of meaning that you can loop through data to reach a result.

The developer should be very careful with recursion as it can be quite easy to slip into writing a function which never terminates,
 or one that uses excess amounts of memory or processor power.
 However, when written correctly recursion can be a very efficient and mathematically-elegant approach to programming.'''


def countdown(num):
    if num == 0:
        print('Done')
    else:
        print(num)
        countdown(num-1)

countdown(5)

##################################################################################################################################

def countup(num):
    if num == 0:
        return
    else:
        countup(num-1)
        print(num)

countup(5)


'''Base Case and Recursive Case
Every recursive function must have two parts:

A base case - A condition that stops the recursion
A recursive case - The function calling itself with a modified argument
Without a base case, the function would call itself forever, causing a stack overflow error.'''

def fact(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * fact(num - 1)

print(fact(5))

'''Fibonacci Sequence
The Fibonacci sequence is a classic example where each number is the sum of the two preceding ones. The sequence starts with 0 and 1:

0, 1, 1, 2, 3, 5, 8, 13, ...

The sequence continues indefinitely, with each number being the sum of the two preceding ones.

We can use recursion to find a specific number in the sequence:'''



## Fibanocci without recursion

def fibanocci_one(index):
    if index == 0:
        print(0)

    num1 = 0
    num2 = 1
    sum = 0
    while index > 0:
        sum = num1 + num2
        num1 = num2
        num2 = sum
        index -= 1

    print(sum)


fibanocci_one(4)

#########################################_______________________________________________________________

# Fibanocci with the recursion

def fibanocci(num):

    if num <= 1:
        return num
    else:
        return fibanocci(num - 1) + fibanocci(num - 2)

print(fibanocci(6))


################################################################################################################################

 