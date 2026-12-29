def Add(a,b):
    result = 0
    result = a + b
    return result


def main():

    num1 =int(input("Enter the first number :"))
    num2 =int(input("Enter the seconde number :"))

    Ans= Add(num1,num2)
    print("Addition is :",Ans)

if __name__ == "__main__":
    main()