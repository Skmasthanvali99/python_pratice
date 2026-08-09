def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

num = input("Enter a number: ")

digits = list(num)   

total = 0

for digit in digits:
    total += factorial(int(digit))

if total == int(num):
    print(num, "is a Strong Number")
else:
    print(num, "is not a Strong Number")