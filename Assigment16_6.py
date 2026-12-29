def Check(no):
    if (no > 0):
        print("Positive Number")
    elif (no < 0):
        print("Negative Number")

    else:
        print("Zero ")


def main():
    num =int(input("Enter the number :"))

    Ans = Check(num)
    print(Ans)

if __name__ == "__main__":
    main()