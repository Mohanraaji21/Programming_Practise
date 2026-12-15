
complist = [['Harry', 37.21], ['Berry', 37.21], ['Tina', 37.2], ['Akriti', 41.0], ['Harsh', 39.0]]

gradelist = [grade[1]
             for grade in complist]

low_grade = float('inf')
second_low_grade = float('inf')

for grade in gradelist:
    if grade < low_grade:
        second_low_grade = low_grade
        low_grade = grade
    elif grade > low_grade and grade < second_low_grade:
        second_low_grade = grade

student_list = [student[0]
                for student in complist
                if student[1] == second_low_grade]

student_list.sort()

for student in student_list:
    print(student)

