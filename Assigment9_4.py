def cube(No):
    Result = 0
    Result = No * No * No
    return Result

def main():
    Value = int(input("Enter the number :"))

    ans = cube(Value)
    print("Cude is :",ans)
if __name__ == "__main__":
    main()