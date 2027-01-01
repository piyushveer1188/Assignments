from functools import reduce

def add(No):
    return No >= 70 and No <= 90
        

def Increment(No):
    return No + 10
        

def Add(a,b):
    sum = a * b
    return sum

def main():
    Data=[4,34,36,76,68,24,89,23,86,90,45,70]

    print("Input Data:",Data)

    FData=list(filter(add,Data))
    print("Data after filter :",FData)

    MData=list(map(Increment,FData))
    print("Data after map :",MData)

    RData=reduce(Add,MData)
    print("Data after reduce:",RData)

if __name__ == "__main__":
    main()