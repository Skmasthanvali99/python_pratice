num = int(input("Enter a number: "))

total = 0

for i in range(1, int(num ** 0.5) + 1):
    if num % i == 0:
        total += i

        pair = num // i
        if pair != i and pair != num:
            total += pair

if total == num:
    print("Perfect Number")
else:
    print("Not Perfect Number")