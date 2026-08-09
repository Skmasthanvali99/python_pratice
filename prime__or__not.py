n=int(input("Enter your number:"))
def checkPrime(n, i=2):
    if n < 2:
        return False

    return (
        True if i * i > n
        else False if n % i == 0
        else checkPrime(n, i + 1)
    )

print("Prime" if checkPrime(n) else "Not Prime")