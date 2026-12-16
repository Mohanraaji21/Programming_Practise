'''Write a program to reverse a 3-digit number.

Input Format

Input consists of an integer.

Constraints

NA

Output Format

The output will be the reverse of the input integers.

Sample Input 0

456
Sample Output 0

654
Sample Input 1

123
Sample Output 1

321'''


num = int(input())

ones = num%10

num = num//10

tens = num%10

num = num//10

hunds = num

new_hunds = ones * 100
new_tens = tens * 10
new_ones = hunds

reversed_num = new_hunds+new_tens+new_ones

print(reversed_num)
