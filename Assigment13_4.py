def main():
    num = int(input("Enter the number :"))

    binary = bin(num)

    print("Binary equivalent :",binary[2:])

if __name__ == "__main__":
    main()