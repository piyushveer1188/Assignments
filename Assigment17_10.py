def sumdigits(no):
    sum = 0
    while no > 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10
    return sum
def main ():
    num = int(input("Enter the numbern:"))
    Ret =sumdigits(num)
    print("Sumdigits is :",Ret)

if __name__ == "__main__":
    main()