def display(no):
    for i in range(no):
        for j in range(no):
            print("*",end="")
        print()

def main():

    num =int(input("Enter the number:"))

    display(num)

if __name__ == "__main__":
    main()