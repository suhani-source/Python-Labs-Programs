student = {}

student["Name"] = input("Enter student name: ")
student["Roll No"] = int(input("Enter roll number: "))
student["Age"] = int(input("Enter age: "))
student["Course"] = input("Enter course: ")
student["Marks"] = float(input("Enter marks: "))

print("\nStudent Information")

for key, value in student.items():
    print(key, ":", value)

update_marks = float(input("\nEnter updated marks: "))
student["Marks"] = update_marks

print("\nUpdated Student Information")

for key, value in student.items():
    print(key, ":", value)