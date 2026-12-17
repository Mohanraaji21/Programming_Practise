'''In the kingdom of Terebinthia, Leslie Burke is so much interested in gardening and hence she plants more trees in her garden. She plants trees in a rectangular fashion with the order of rows and columns and numbers the trees in a row-wise order. She planted the mango trees only in the 1st row, 1st column, and last column. So, given the tree number, your task is to find out whether the given tree is a mango tree or not. Now, write a program to check whether the given number denotes a mango tree or not.

Input Format

Input consists of 3 integers. The first input denotes the number of rows. The second input denotes the number of columns. The third input denotes the tree number.

Constraints

NA

Output Format

If the given number is a mango tree, print "Yes". Otherwise, print "No"

Sample Input 0

5
5
11
Sample Output 0

Yes
Sample Input 1

2
5
8
Sample Output 1

No'''



rows = int(input())
cols = int(input())
tree = int(input())

k = 1
tree_list = []
for i in range(rows):
    tree_list.append([])
    for j in range(cols):
        tree_list[i].append(k)
        k += 1

flag = 0

for i in range(rows):
    for j in range(cols):
        if tree_list[i][j] == tree:
            if i == 0 or j == 0 or j == cols-1:
                flag = 1
                break

if flag == 1:
    print('Yes')
else:
    print('No')
