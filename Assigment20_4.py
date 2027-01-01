import threading


def small(str):
    count = 0
    for ch in str:
        if ch.islower():
            count= count + 1
    print("Thread ID :",threading.get_ident())
    print("Thread Name :",threading.current_thread().name)
    print("Lowercase Count :",count)

def Capital(str):
    count = 0
    for ch in str:
        if ch.isupper():
            count =count + 1
    print("Thread ID :",threading.get_ident())
    print("Thread Name :",threading.current_thread().name)
    print("Uppercase Count :",count)

def Digits(str):
    count = 0
    for ch in str:
        if ch.isdigit():
            count = count +1
    print("Thread ID :",threading.get_ident())
    print("Thread Name :",threading.current_thread().name)
    print("Digits Count :",count)

def main():
    print("Main Thread started.....")

    t1=threading.Thread(target=small,args=("Hello World",))
    t2=threading.Thread(target=Capital,args=("Hello World",))
    t3 =threading.Thread(target=Digits,args=("Hello World 123",))

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("Main Thread Ended.....")
if __name__=="__main__":
    main()