import threading

counter = 0
lock = threading.Lock()

def Increment():
    global counter
    for i in range(50000000):
        with lock:
            counter += 1

def main():
    print("Main Thread started.....")

    t1= threading.Thread(target=Increment)
    t2= threading.Thread(target=Increment)
    t3 = threading.Thread(target=Increment)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("Final Counter Value:", counter)
    print("Main thread Ended.....")

if __name__ == "__main__":
    main()