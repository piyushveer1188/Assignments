even = lambda n: n % 2 == 0

def main():
    num = int(input("Emter the number :"))
    if even(num) :
        print("True")
    else:
        print("False ")

if __name__ == "__main__":
    main()