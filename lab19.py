file = open("student_notes.txt", "w")

name = input("Enter student name: ")
roll = input("Enter roll number: ")
notes = input("Enter student notes: ")

file.write("Student Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.write("Notes: " + notes + "\n")

file.close()

file = open("student_notes.txt", "r")

print("\nStudent Notes:")
print(file.read())

file.close()