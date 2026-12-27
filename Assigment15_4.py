from functools import reduce

Addition = lambda a , b : a + b

def reduceX(Task,Element):
    Ret = 0
    for no in Element:
        Ret = Task(Ret,no)
    return Ret

def main():

    Data = [1,2,3,4,5,6,7,8,9,10]

    RData = reduceX(Addition,Data)

    print("Data after ruduce:",RData)
   

if __name__ == "__main__":
    main()
