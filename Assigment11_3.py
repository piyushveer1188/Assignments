B = int(input("Enter a number :"))

total = 0

while B > 0:
    digit= B % 10
    total = total + digit
    B = B // 10

print("Sum of digits :",total)