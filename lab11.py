password = input("Enter your password: ")

has_digit = False
has_upper = False

for ch in password:
    if ch.isdigit():
        has_digit = True

    if ch.isupper():
        has_upper = True

if len(password) >= 8 and has_digit and has_upper:
    print("Password is Valid")
else:
    print("Password is Invalid")

    if len(password) < 8:
        print("Password must contain at least 8 characters")

    if not has_digit:
        print("Password must contain at least one digit")

    if not has_upper:
        print("Password must contain at least one uppercase letter")