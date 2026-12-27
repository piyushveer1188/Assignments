def ChkGreater(NO1,No2):

    if NO1 > No2 :
        print(NO1 , "is greater")
    else:
        print(No2 , "is greater")

def main():
    
    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the second number :"))

    ans = ChkGreater(Value1,Value2)
    print(ans)

if __name__ == "__main__":
    main()