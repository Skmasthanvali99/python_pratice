def printDivisors(n):
    large = []

    i = 1
    while i * i <= n:
        if n % i == 0:
            print(i, end=" ")

            if i != n // i:
                large.append(n // i)

        i += 1

    while large:
        print(large.pop(), end=" ")


n = int(input("Enter a number: "))
print("Divisors are:", end=" ")
printDivisors(n)