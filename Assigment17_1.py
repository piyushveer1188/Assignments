from Client_1 import *

def main():
    num1 =int(input("Enter the first number :"))
    num2 =int(input("Enter the second number:"))

    Ans =Add(num1,num2)
    print("Addition is :",Ans)

    Ans =Sub(num1,num2)
    print("Subtraction is :",Ans)

    Ans = Multi(num1,num2)
    print("Multiplication is :",Ans)

    Ans = Div(num1,num2)
    print("Division is :", Ans)

if __name__ == "__main__":
    main()