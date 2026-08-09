num = int(input("Enter the number: "))
number = num
sum = 0
length = len(str(num))

def checkArmstrong(num, length, sum):
    if num == 0:
        return sum

    sum += pow(int(num % 10), length)
    return checkArmstrong(num // 10, length, sum)

print("Armstrong" if checkArmstrong(num, length, sum) == number else "Not Armstrong")