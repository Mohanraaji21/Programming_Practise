num1 = 21
num2 = 22

#Arithmetic operators + - * / // % **
sum1 = num1 + num2
sum2 = sum1 + 22
sum3 = sum1 + sum2

print(sum1, sum2, sum3)
print(sum1 - sum2)
print(sum1 * sum2)
print(sum2 / sum1)
print(sum2 // sum1)
print(sum2 ** sum1)
print(sum2 % sum1)


# Terenary operator

num = 6

x = "six" if num > 9 else "nine"
print(x)

#logical operators

num = 6

if num > 0 and num < 10:
    print('hehehehe')

if num == 0 or num == 6:
    print('hahahae')

if not(num == 16):
    print('sorry kiddo')

#identity operators

num1 = 50
num2 = 50

if num1 is num2:
    print('both same')

num2 = 51

if num1 is not num2:
    print('not same')


#membership operators

arr1 = ['apple', 'banana', 'orange']
arr2 = ['ak47', 'm16', 'awm']

if 'gun' not in arr2:
    print('no gun available')

if 'apple' in arr1:
    print('apple in fruits')

