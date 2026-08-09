low = int(input("Enter a  first number: "))
high = int(input("Enter a  last number: "))

for num in range(low, high + 1):
    d = 2

    while d <= num // 2:
        if num % d == 0:
            break
        d = d + 1
    else:
        print(num, end=" ")