'''John Watson just started to work as a programming trainer for Bart's Placement Cell. He is paid Rs.100 an hour, with a few exceptions. He earns an extra Rs.15 an hour for any part of a day where he works for more than 8 hours. Also, he earns a 25% bonus for working on Saturdays and a 50% bonus for working on Sundays. The bonuses for Saturday and Sunday are computed based on the hours worked on those days. You'll be given the number of hours John Watson worked on each day in a week (Sunday, Monday, ..., Saturday), and you need to compute his salary for the week.

Input Format

Input consists of 7 integers

Constraints

NA

Output Format

Print John's salary for a week.

Sample Input 0

0
8
8
8
10
6
0
Sample Output 0

4030
Sample Input 1

4
5
0
8
0
6
0
Sample Output 1

2500'''

days_list = []

for i in range(0, 7):
    days_list.append(int(input()))

day_sal = 0
weekly_sal = 0

for i in range(7):

    day_sal = days_list[i] * 100

    if days_list[i] > 8:
        extra = days_list[i] - 8
        day_sal = day_sal + (extra * 15)

    if i == 0:
        bonus = (day_sal * 50) // 100
        day_sal = day_sal + bonus

    if i == len(days_list) - 1:
        bonus = (day_sal * 25) // 100
        day_sal = day_sal + bonus

    weekly_sal = weekly_sal + day_sal

print(weekly_sal)




