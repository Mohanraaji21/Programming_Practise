'''Richard Castle wants to buy a shirt. As he is very lazy, he decided to buy the shirt online. He chooses a shirt on Flipkart and is surprised to see the same shirt on Snapdeal, and Amazon as well. So he decided to buy the shirt from the website which offers the least price. The price of the shirt, the discount percentage, and the shipping charges of all three websites have been given as input. Help him in calculating the price of the shirt on each website and decide which website has the lowest price.If the price in all the three websites are same then first priority goes to Flipkart, then Snapdeal and finally Amazon.

Input Format

Input consists of 9 integers. The first three input corresponds to Flipkart details such as the price of the shirt, discount offered, and shipping charges. The next three input corresponds to Snapdeal details such as the price of the shirt, discount offered, and shipping charge. The last three input corresponds to Amazon details such as the price of the shirt, discount offered, and shipping charge.

Constraints

NA

Output Format

The Output consists of three integers that denote the prices on Flipkart, Snapdeal, and Amazon and should suggest the website that has the lowest price.

Sample Input 0

1000
50
50
900
50
70
800
10
200
Sample Output 0

In Flipkart: Rs.550
In Snapdeal: Rs.520
In Amazon: Rs.920
Choose Snapdeal
Sample Input 1

1000
60
80
900
50
30
1000
10
200
Sample Output 1

In Flipkart: Rs.480
In Snapdeal: Rs.480
In Amazon: Rs.1100
Choose Flipkart'''


f_price = int(input())
f_discount = int(input())
f_ship = int(input())

s_price = int(input())
s_discount = int(input())
s_ship = int(input())

a_price = int(input())
a_discount = int(input())
a_ship = int(input())

f_total = 0
s_total = 0
a_total = 0

f_dis_price = (f_price*f_discount)//100
f_total = f_price - f_dis_price + f_ship

s_dis_price = (s_price*s_discount)//100
s_total = s_price - s_dis_price + s_ship

a_dis_price = (a_price*a_discount)//100
a_total = a_price - a_dis_price + a_ship

f_total = str(f_total)
s_total = str(s_total)
a_total = str(a_total)

print('In Flipkart: Rs.'+f_total)
print('In Snapdeal: Rs.'+s_total)
print('In Amazon: Rs.'+a_total)

f_total = int(f_total)
s_total = int(s_total)
a_total = int(a_total)


if f_total <= a_total and f_total <= s_total:
    print('Choose Flipkart')
elif a_total <= f_total and a_total <= s_total:
    print('Choose Amazon')
else:
    print('Choose Snapdeal')