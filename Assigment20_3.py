import threading

def EvenList(lst):
    Even =[]
    for i in lst:
        if i % 2 == 0:
            Even.append(i)
    print("Even elements:",Even)


def OddList(lst):
    Odd =[]
    for i in lst:
        if i in lst:
            if i % 2 != 0:
                Odd.append(i)
    print("Odd elements:",Odd)

def main():
    print("Main thread started....")

    lst=[10,15,20,25,30,35,40,45,3,2]

    t1 =threading.Thread(target=EvenList,args=(lst,),name="EvenList")
    t2 =threading.Thread(target=OddList,args=(lst,),name="OddList")

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main thread Exit.....")

if __name__ == "__main__":
    main()
