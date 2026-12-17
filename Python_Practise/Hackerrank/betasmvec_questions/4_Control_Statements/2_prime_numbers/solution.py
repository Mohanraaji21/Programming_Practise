'''A prime number is divisible only by 1 and itself. You are given a positive integer. Write an algorithm to find all the prime numbers from 2 to the given positive number

Input Format

The input consists of an integer.

Constraints

1 < n< 109

Output Format

Print space-separated integers representing the prime numbers till the given positive number.

Sample Input 0

11
Sample Output 0

2 3 5 7 11
Explanation 0

For the given number the list of special numbers is [2, 3, 5, 7, 11]

Sample Input 1

30
Sample Output 1

2 3 5 7 11 13 17 19 23 29
Explanation 1

For the given number the list of special numbers is [2,3, 5, 7, 11, 13, 17, 19, 23, 29]'''

num = int(input())

prime = 0

for i in range(2, num + 1):
    prime = 1

    for j in range(2, (i // 2) + 1):
        if i % j == 0:
            prime = 0
            break

    if prime == 1:
        print(i, end=' ')


