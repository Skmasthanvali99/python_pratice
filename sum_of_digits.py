num=input("Enter your number:")
number=num
sum=0
for i in range(len(str(num))):
    sum += ord(str(num)[i]) - 48
print(sum)    
