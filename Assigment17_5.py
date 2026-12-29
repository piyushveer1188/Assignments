def prime(no):
    if no <= 1:
        return False
    for i in range(2,no):
        if no % i == 0:
            return False
    return True

def main():

        num=int(input("Enter the number :"))
        if prime(num):
          print("It is prime number ")
        else:
          print("It is Not prime number")
if __name__ == "__main__":
    main()