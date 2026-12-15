# Lists and nested lists
from os import name

num_list = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(num_list)):
    print(num_list[i])

print('First element')
print(num_list[0])

print('Mid element')
x = len(num_list)//2
print(num_list[x])

print('Last element')
print(num_list[-1])

# Reverse list using negative indexing

'''for i in range(len(num_list)-1, -1, -1):
    print(num_list[i])'''

for i in range(-1, -len(num_list)-1, -1):
    print(num_list[i])

i = 9
while i >=0:
    print(num_list[i])
    i -= 1

# Nested lists

doctors_list = [
                ['Wilson', 98],
                ['Chase', 77],
                ['Cameron', 94],
                ['Foreman', 91],
                ['Cuddy', 90],
                ['Greg House', 96]]

print(doctors_list[0])
print(doctors_list[3][1])
print(doctors_list[5][0])
print(doctors_list[1][0])
print(doctors_list[4][1])

# Traversal

for doctor in doctors_list:
    print(doctor)

for doctor in doctors_list:
    print(doctor[0] , doctor[1])

# Multiple nested list

class_wise_list = [
                    [
                        ['Mohy', 50],
                        ['Jake', 70],
                        ['Walter', 90]
                    ],
                    [
                        ['White', 60],
                        ['Jessie', 80],
                        ['Pinkman', 90]
                    ]
                  ]

for classes in class_wise_list:
    for student in classes:
        print(student)

for classes in class_wise_list:
    for student in classes:
        print(student[0], student[1])

# All elements one by one

for i in range(0, len(class_wise_list)):
    for j in range(0, len(class_wise_list[i])):
        for k in range(0, len(class_wise_list[i][j])):
            print(class_wise_list[i][j][k])

# Name only list by list comprehension

name_list = [students[0]
             for classes in class_wise_list
             for students in classes
             ]

grade_list = [
              grade[1]
              for classes in class_wise_list
              for grade in classes
             ]

print(name_list)
print(grade_list)

# 1. Given a nested list of students and grades, print each student's name and grade.

student_list = [
                ['Mohy', 80],
                ['Jake', 90],
                ['Van', 88],
                ['Dhar', 94],
                ['John', 97],
                ['James', 97]
                ]

for student in student_list:
    print(student)

for student in student_list:
    print(student[0], student[1])

# 2. Find the highest grade from a nested student list and print the corresponding student's name.

grade_list = [student[1]
              for student in student_list]

print(grade_list)

max_grade = float('-inf')
for grade in grade_list:
    if grade > max_grade:
        max_grade = grade

print(max_grade)

student_max_grade = [student[0]
                     for student in student_list
                     if student[1] == max_grade]

print(student_max_grade)

for student in student_max_grade:
    print(student)


# Appending elements

numbers = [1,2,3,4,5]
numbers.append(6)
numbers.append(7)

print(numbers)

student_list.append(['Griffin', 90])
student_list.append(['Peter', 50])
student_list.append(['Brian', 89])

print(student_list)

# Updating elements

numbers[5] = 89
numbers[6] = 78
print(numbers)

student_list[4][1] = 87
student_list[5][0] = 'Jimmy'
print(student_list)


# 1. Create an empty list, accept five integers, and append them. Then print the list.
'''
integer_list = []
for i in range(5):
    print('Enter input ', i)
    integer_input = input()
    integer_list.append(integer_input)

print(integer_list)
'''

# 2. Given a nested student list, increase every student's grade by 5 and print the updated list.

print(student_list)

for student in student_list:
    student[1] += 5

print(student_list)


#LOOPS MASTERY
# Loops and variable tracking

'''1. Initialization outside loops
Initialization means assigning an initial value to a variable before using it.'''

total = 0
for i in range(5):
    total += 1
print(total)

'''2. Accumulators
An accumulator stores a continuously updated result.'''

nums = [10,20,30,54]
total = 0

for num in nums:
    total += num

print(total)

'''3. Nested loops
A loop inside another loop.'''

for i in range(5):
    for j in range(3):
        print(i, j)

'''4. Maximum and minimum problems
Use tracking variables to find the largest and smallest values.'''

max_num = float('-inf')
min_num = float('inf')

for num in nums:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num

print(max_num)
print(min_num)

# 1. Given a list of numbers, calculate the sum, count, and average using a loop.

nums = [42,45,6,2,3,44,62,621,6,88,3,35,7]

sum = 0
count = 0
for num in nums:
    sum += num
    count += 1

print('Sum', sum)
print('Count', count)
avg = sum / count
print('Average', avg)

# Find the second-largest distinct number in a list containing positive numbers, negative numbers, and duplicates.

nums = [12,12,45,44,44,43,7,-6,1,-8,5,-8,1,23,44,-7,37,-9]

duplicate_list = []

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] == nums[j]:
            duplicate_list.append(nums[i])

print(duplicate_list)

largest = float('-inf')
second_largest = float('-inf')

for num in nums:
    if num > largest:
        largest = num
    elif num < largest and num > second_largest and num not in duplicate_list:
        second_largest = num

print(second_largest)


# 2. Given a list of integers, print only the numbers that are positive, even, and greater than 10.

output_list = []
for num in nums:
    if num%2 == 0 and num > 10:
        output_list.append(num)

print(output_list)

'''List comprehensions
List comprehensions allow you to create lists in a concise way.'''

# 1. Basic list comprehension

# Normal approach

num_list = []
for i in range(5):
    num_list.append(i)

print(num_list)

# List Comprehension approach

num_list = [num for num in range(5)]
print(num_list)

# General structure [expression for item in iterable]

# 2. Conditional filtering
# You can add an if condition to filter elements.

num_list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

even_list = [num
             for num in num_list
             if num%2 == 0]

print(even_list)

# [expression for item in iterable if condition]

# 3. Nested comprehensions
# You can write multiple loops inside one comprehension.

twoDlist = []

for i in range(5):
    for j in range(4):
        twoDlist.append([i,j])

print(twoDlist)

twoDlist = [[i,j]
            for i in range(5)
            for j in range(4)]

print(twoDlist)


# JUST FOR KNOWLEDGE
another_list = []
for i in range(3):
    another_list.append([])
    for j in range(3):
        another_list[i].append(j)

print(another_list)

###### NEED TO KNOW
another_list = [[j for j in range(3)]
                for i in range(3)]

print(another_list)


# 4. Nested list filtering

students = [['Harry', 90],
            ['Osborn', 85],
            ['Peter', 77]]

passed = [[student[0]]
          for student in students
          if student[1] > 80]

print(passed)


'''1. Generate all combinations of three coordinates (i, j, k) where i, j, and k range from
 0 to their respective maximum values. Exclude combinations whose sum equals n.'''

i = 3
j = 3
k = 3

n = 3

num = 0

result = [[x, y, z]
          for x in range(i)
          for y in range(j)
          for z in range(k)
          if x+y+z != n]

print(result)


'''
COORDINATE STRUCTURE FOR UNDERSTANDING

[[   ijk
    [000 001 002]
    [010 011 012]
    [020 021 022]
 ]
 [
    [100 101 102]
    [110 111 112]
    [120 121 122] 
 ]
 [
    [200 201 202]
    [210 211 212]
    [220 221 222]
 ]] '''


'''2. Given a nested list of students and grades, create a list containing only the names of students whose grades are above 80.'''


student_list.append(['Jack', 60])
student_list.append(['Wade', 55])
print(student_list)

pass_list = [student[0]
             for student in student_list
             if student[1] > 80]

print(pass_list)


# Day 8: Python built-in functions

'''sorted() vs sort()
Both arrange elements in ascending order by default.

sorted(): Returns a new sorted list without modifying the original.
sort(): Modifies the original list.'''

numbers = [4,56,6,4,12,23,4,24,54,246,35,56,7,71,4,6,673,2,3,56,2,56,4,2]

sortedNums = sorted(numbers)
print(sortedNums)

numbers.sort()
print(numbers)

# reverse order
reversedSort = sorted(numbers, reverse=True)

numbers.sort(reverse=True)

print(reversedSort)
print(numbers)

'''2. set()
Stores unique elements and removes duplicates.'''

distinctNums = set(numbers)
print(distinctNums)

'''3. min() and max()
Find the smallest and largest elements.'''

smallest = min(numbers)
largest = max(numbers)

print(smallest)
print(largest)

'''4. enumerate()
Provides both the index and value while iterating.'''

print(name_list)

for index, name in enumerate(name_list):
    print(index, name)

'''5. zip()
Combines elements from multiple iterables based on their positions.'''

print(name_list)
print(grade_list)

for name, grade in zip(name_list, grade_list):
    print(name, grade)


'''1. Given a list of numbers, remove duplicates and print the second-largest distinct number using set() and sorted().'''

numbers = [465,2,3,5,234,5,25,24,562,245,242,4,2,2344,5,4,224,42,54,2,21,2,3,3,4,5,56,7,54,34,2,34,543,74,67,6,7]

disticntNumbers = set(numbers)
sortedNumbers = sorted(numbers)

maxVal = sortedNumbers[len(sortedNumbers)-2]

print('Second largest value')
print(maxVal)

'''2. Given two lists containing student names and grades, combine them using zip() and print the student with the highest grade.'''

print('Max grade')

for student, grade in zip(name_list, grade_list):
    maxGrade = max(grade_list)
    if(grade == maxGrade):
        print(name, grade)

#########################################################

'''3. Finding duplicates
Concept: Sets and loops.'''

seen = set()
duplicate = []

print(numbers)

for num in numbers:
    if num in seen:
        duplicate.append(num)
    else:
        seen.add(num)

print(seen)
print(duplicate)










