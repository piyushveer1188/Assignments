odd = lambda n : n % 2 != 0

def main():
    num = int(input("Enter the number :"))

    if odd(num):
        print("True")
    else:
        print("False")

if __name__ == "__main__":
    main()