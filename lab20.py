file = open("daily_log.txt", "a")

n = int(input("Enter number of entries: "))

for i in range(n):
    entry = input("Enter daily log entry: ")
    file.write(entry + "\n")

file.close()

file = open("daily_log.txt", "r")

print("\nUpdated Daily Log:")
print(file.read())

file.close()