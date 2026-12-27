def square(No):
    square = None
    square = No * No
    return square
def main():
    Value = int(input("Enter the number :"))

    Ans = square(Value) 

    print("Square is :", Ans)
    

if __name__ == "__main__":
    main()