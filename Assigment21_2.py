import threading
def Max(no):
    max = no[0]
    for i in range(1, len(no)):
        if no[i]>max:
            max = no[i]
    print("Maximum Element is :",max)
def Min(no):
    min = no[0]
    for i in range(1,len(no)):
        if no[i]<min:
            min = no[i]
    print("Minimum Element is :",min)

def main ():
    print("Main Thread started.....")

    Data =[10,90,20,89,34,56,76,34,12,50]

    t1 = threading.Thread(target=Max,args=(Data,))
    t2 = threading.Thread(target=Min,args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main Thread Ending.....")

if __name__ == "__main__":
    main()