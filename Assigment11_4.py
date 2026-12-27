Data = int(input("Enter the number :"))
reverse = 0
for i in range(len(str(Data))):
    digit = Data % 10
    reverse = reverse * 10 + digit
    Data = Data // 10

    print("Reverse number :",reverse)