def sum(no):
    if (no % 5 == 0):
        return True
    else:
        return False

def main():
    num =int(input("Enter the number :"))

    ans =sum(num)
    print(ans)


if __name__ == "__main__":
    main()