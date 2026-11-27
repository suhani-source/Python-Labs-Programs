def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


def fibonacci(n):
    if n <= 0:
        return
    elif n == 1:
        print(0)
    else:
        a, b = 0, 1
        print(a, b, end=" ")

        for i in range(2, n):
            c = a + b
            print(c, end=" ")
            a = b
            b = c


num = int(input("Enter a number: "))

print("Factorial:", factorial(num))

limit = int(input("Enter Fibonacci limit: "))

print("Fibonacci Series:")
fibonacci(limit)