num = int(input("Enter number: "))
even, odd = 0, 0

while (num):
    if num%2==0:
        even += 1
    else:
        odd += 1

    num = int(input("Enter number: "))
print("Even count:", even)
print("Odd count:", odd)
