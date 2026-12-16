'''Joey Tribbiani wanted to buy a meatball Sandwich and went to the nearby sandwich shop. There was a poster that said if anyone comes up with a program for Trendy Number they can get free Sandwiches for a lifetime as a gift. Can you help Joey to write a program to check whether the given number is a trendy number or not?

A number is said to be a trendy number if it has 3 digits and the middle digit is divisible by 3.

Input Format

The input is an integer 'n' which denotes the given number.

Constraints

NA

Output Format

If the given number is a trendy number, then print "Trendy Number". Otherwise, print "Not a Trendy Number". If the given number is not a 3 digit number, then print "Invalid Number"

Sample Input 0

791
Sample Output 0

Trendy Number
Explanation 0

Here, 791 is a three-digit number, as well as the middle digit(9), which is divisible by 3. Hence the output is a "Trendy Number".

Sample Input 1

275
Sample Output 1

Not a Trendy Number
Explanation 1

Here, 275 is a three-digit number, but the middle digit(7), is not divisible by 3. Hence the output is "Not a Trendy Number".'''

num = input()

flag1 = False
flag2 = False

if len(num) == 3:
    flag1 = True

    num = int(num)

    num = num // 10

    middle_dig = num % 10

    if middle_dig % 3 == 0:
        flag2 = True

    if flag1 == True and flag2 == True:
        print('Trendy Number')
    else:
        print('Not a Trendy Number')
else:
    print("Invalid Number")



