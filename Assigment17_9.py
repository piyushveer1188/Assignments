def Check(no):
    count = 0
    if no == 0:
        return 1

    while no > 0:
        count = count + 1
        no = no // 10
    return count
def main():
    num=int(input("Enter the number :"))
    Ret =Check(num)

    print("Number of digits:",Ret)

if __name__ == "__main__":
    main()