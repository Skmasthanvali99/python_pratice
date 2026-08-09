def Prime_Factorial(n):
    arr = []
    i = 2

    while i * i <= n:
        while n % i == 0:
            arr.append(i)
            n //= i
        i += 1

    if n > 1:
        arr.append(n)

    return arr


n = int(input("Enter a number: "))
print(Prime_Factorial(n))