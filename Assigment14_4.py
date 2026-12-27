minimum = lambda a , b : a if a < b else b

def main():
    num1 = int(input("Enter the first number :"))
    num2 = int(input("Enter the second number :"))


    print(minimum(num1,num2))

if __name__ == "__main__":
    main()
