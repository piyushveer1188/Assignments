import threading

def Even():
    print("Even number:")
    for no in range(1,11):
        if no % 2 == 0:
           print(no)

def Odd():
    print("Odd number:")
    for no in range(1,11):
      if no % 2 != 0:
         print(no)

def main():
     print("Main thread started.....")

     t1 = threading.Thread(target=Even,name=(Even))
     t2 = threading.Thread(target=Odd,name=(Odd))

     t1.start()
     t2.start()

     t1.join()
     t2.join()

     print("Main thread exit......")

if __name__ == "__main__":
    main()