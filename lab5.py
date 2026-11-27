import math

num = float(input("Enter a numerical value: "))
exponent = float(input("Enter exponent: "))

power = math.pow(num, exponent)

square_root = math.sqrt(num)

decimal = float(input("Enter decimal measurement: "))

upper_value = math.ceil(decimal)
lower_value = math.floor(decimal)

print("\n------ RESULTS ------")
print("Power:", power)
print("Square Root:", square_root)
print("Ceiling Value:", upper_value)
print("Floor Value:", lower_value)
print("---------------------")