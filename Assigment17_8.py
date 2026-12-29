def sum(no):
    for i in range(1,no + 1):
        for j in range(1,i+1):
            print(j,end="")
        print()
def main():
    num=int(input("Enter the number :"))

    sum(num)

if __name__ == "__main__":
    main()