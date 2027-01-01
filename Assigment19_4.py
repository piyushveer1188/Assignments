from functools import reduce
def add (No):
    return No % 2 == 0
    

def Increment(No):
    return No * No
        

def Add(No1,No2):
    sum = No1 + No2
    return sum


def main():

    Data =[5,2,3,4,3,4,1,2,8,10]

    print("Input Data:",Data)

    FData =list(filter(add,Data))
    print("Data after filter :",FData)

    MData =list(map(Increment,FData))
    print("Data after map :",MData)

    RData =reduce(Add,MData)
    print("Data after reduce :",RData)

if __name__ == "__main__":
    main()