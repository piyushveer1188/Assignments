def Addition(no):
    sum = 0
    for i in no:
        sum = sum + i
    return sum

def main():
    size=int(input("Enter the size of number :"))
    Data =[]
    print("Enter the number :")
    for i in range(size):
        Value =int(input())
        Data.append(Value)
    Ret =Addition(Data)
    print("Addition of all elements:",Ret)

if __name__ == "__main__":
    main()