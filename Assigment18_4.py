def frequency(no,search):
    count = 0
    for i in no:
        if i == search:
            count = count + 1
    return count

def main():
    size=int(input("Enter the number of elements :"))

    Data = []

    print("Enter the number:")

    for i in range(size):
        value =int(input())    
        Data.append(value)


    search =int(input("Element to search:"))
    Ret =frequency(Data,search)
    print("frequency number :",Ret)


if __name__ == "__main__":
    main()