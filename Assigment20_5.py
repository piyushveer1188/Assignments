import threading

def Thread1():
    for i in range(1, 51):
        print("Thread 1:",i)

def Thread2():
    for i in range(50, 0, -1):
        print("Thread 2:",i)

def main():
    print("Main Thread started.....")

    t1 = threading.Thread(target=Thread1)
    t2 = threading.Thread(target=Thread2)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main Thread Ended.....")

if __name__ == "__main__":
    main()