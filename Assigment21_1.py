import threading
def Prime(n):
   print("Prime Numbers:")
   for num in n:
        if num > 1:
            for i in range(2, num):
                if num % i == 0:
                    break
            else:
                print(num,end="")
   print()
          
def non_prime(no):
    print("Non Prime Numbers:")
    for num in no:
        if num <= 1:
            print(num,end="")
        else:
            for i in range(2, num):
                if num % i == 0:
                    print(num,end="")
                    break
    print()
def main():
    print("Main Thread started.....")

    Data =[2,3,4,5,6,7,8,9,10]

    t1 = threading.Thread(target=Prime,args=(Data,))
    t2 = threading.Thread(target=non_prime,args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main Thread Ended.....")

if __name__ == "__main__":
    main()