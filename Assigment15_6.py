from functools import reduce

min = lambda x , y : x if x < y else y

def main ():

    Data = [11,12,13,14,15,16,17,18,19,20]

    RData = reduce(min,Data)

    print("Data after ruduce:",RData)

if __name__ == "__main__":
    main()