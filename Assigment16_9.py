def Even(no):
    if (no % 2 == 0):
        for i in range(2,21,2):
            print(i)

def main():
    num =int(input("Enter the number:"))

    Ans =Even(num)
    print(Ans)
if __name__ == "__main__":
    main()