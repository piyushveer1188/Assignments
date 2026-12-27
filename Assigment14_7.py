divisible = lambda n : n % 5 == 0

def main ():
    num = int(input("Enter the number :"))

    ans = divisible(num)
    print(ans)

if __name__ == "__main__" :
    main()