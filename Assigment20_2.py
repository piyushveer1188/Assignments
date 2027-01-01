import threading
def EvenFactor(no):
    sum = 0
    print("EvenFactor")
    for i in range(1,no +1):
     if no % i == 0 and i % 2 ==0 :
            sum = sum + i
    print("Sum of Even Factors :",sum)


def OddFactor(no):
    sum = 0
    print("OddFactor")
    for i in range(1,no + 1):
      if no % i == 0 and i % 2 !=0 :
            sum = sum + i
    print("Sum of Odd Factors :",sum)

def main():
    print("Main thread started.....")

    num=int(input("Enter the number :"))

    t1 =threading.Thread(target=EvenFactor,args=(num,),name="EvanFactor")
    t2 =threading.Thread(target=OddFactor,args=(num,),name="OddFactor")

    t1.start()
    t2.start()

    t1.join()
    t2.join

    print("Main thread Exit......")

if __name__ == "__main__":
    main()