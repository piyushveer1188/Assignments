def Minlist(no):
    min =no[0] 
    for i in no:
        if i < min:
            min = i
    return min

def main():
    size=int(input("Enter the number of elements :"))

    Data = []   
    print("Enter the number:")
    for i in range(size):
        value =int(input())
        Data.append(value)
    Ret =Minlist(Data)
    print("Minlist number :",Ret)
if __name__ == "__main__":
    main()