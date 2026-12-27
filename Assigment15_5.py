from functools import reduce

maximum = lambda x , y: x if x>y else y 

def reduceX(Task,Element):
    Ret = 0
    for no in Element:
        Ret =Task(Ret,no)
    return Ret

def main():

    RData =[10,20,30,40,50,60,70,80,90]

    RData =reduceX(maximum,RData)

    print("Data after ruduce:",RData)

if __name__ == "__main__":
    main()