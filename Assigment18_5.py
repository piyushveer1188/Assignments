from MarvellousNum import * 

def main():
    size = int(input("Enter the number of element :"))
    Data =[]

    print("Enter elements:")
    for i in range(size):
        no = int(input())
        Data.append(no)
    Ret = ListPrime(Data)

    print("Addition of prime number :",Ret)

if __name__ == "__main__":
    main()