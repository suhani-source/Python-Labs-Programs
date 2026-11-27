name = input("Enter student name: ")
marks = float(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid Marks")

elif marks >= 90:
    grade = "A+"
    remark = "Outstanding"

elif marks >= 80:
    grade = "A"
    remark = "Excellent"

elif marks >= 70:
    grade = "B"
    remark = "Very Good"

elif marks >= 60:
    grade = "C"
    remark = "Good"

elif marks >= 50:
    grade = "D"
    remark = "Satisfactory"

elif marks >= 40:
    grade = "E"
    remark = "Pass"

else:
    grade = "F"
    remark = "Fail"

if 0 <= marks <= 100:
    print("\nStudent Name:", name)
    print("Marks:", marks)
    print("Grade:", grade)
    print("Remark:", remark)