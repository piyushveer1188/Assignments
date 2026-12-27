largest = lambda a , b , c : max(a ,b , c)


def main():
    value1 = int(input("Enter the first number :"))
    value2 = int(input("Enter the second number :"))
    value3 = int(input("Enter the thired number :"))

    ans = largest(value1,value2,value3)
    print(ans)

if __name__ == "__main__":
    main()