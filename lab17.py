students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("\nEnter student name: ")

    marks = []

    for j in range(3):
        mark = float(input("Enter marks: "))
        marks.append(mark)

    students[name] = marks

print("\n------ STUDENT RECORDS ------")

for name, marks in students.items():

    total = sum(marks)
    average = total / len(marks)

    print("\nStudent Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", average)

print("-----------------------------")