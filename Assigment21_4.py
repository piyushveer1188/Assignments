import threading

def Sum(no,result):
    sum = 0
    for i in no:
        sum += i
    result.append(sum)
def product(no,result):
    product = 1
    for i in no:
        product *= i
    result.append(product)

def main():
    print("Main Thread started.....")

    Data = [10,20,30,40,50]
    result = []

    t1 = threading.Thread(target=Sum,args=(Data,result))
    t2 =threading.Thread(target=product,args=(Data,result))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Sum of Elements is :",result[0])
    print("Product of Elements is :",result[1])

    print("Main Thread Ended.....")

if __name__ == "__main__":
    main()
