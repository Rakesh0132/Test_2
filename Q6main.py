import student_utils
S1_name = input("student name:")
S1_marks = []
for i in range(3):
    mark = int(input("marks: "))
    S1_marks.append(mark)
S2_name = input("student name:")
S2_marks = []
for i in range(3):
    mark = int(input("marks: "))
    S2_marks.append(mark)
S3_name = input("student name:")
S3_marks = []
for i in range(3):
    mark = int(input("marks: "))
    S3_marks.append(mark)

S1_avg = student_utils.calculate_average(*S1_marks)
S1_grade = student_utils.get_grade(S1_avg)

S2_avg = student_utils.calculate_average(*S2_marks)
S2_grade = student_utils.get_grade(S2_avg)

S3_avg = student_utils.calculate_average(*S3_marks)
S3_grade = student_utils.get_grade(S3_avg)


print("Stu_1:", S1_name)
print("Avg:", S1_avg)
print("grade:", S1_grade)

print("Stu_2:", S2_name)
print("Avg:", S2_avg)
print("grade:", S2_grade)

print("Stu_3:", S3_name)
print("Avg:", S3_avg)
print("grade:", S3_grade)

