def Maxlist(no):
    max = 0
    for i in no:
        if i > max:
            max = i
    return max

def main():
    size=int(input("Enter the number of elements :"))
    Data = []
    print("Enter the number:")
    for i in range(size):
        value =int(input())
        Data.append(value)
    Ret =Maxlist(Data)
    print("Maximum number :",Ret)
if __name__ == "__main__":
    main()