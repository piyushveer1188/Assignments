square = lambda x : x*x

def mapX(Task , Element):
    result =[]

    for no in Element:
        Ret = Task(no)
        result.append(Ret)
    return result

def main():

    Data =[1,2,3,4,5,6,7]

    MData = list(map(square,Data))

    print("Data after map:",MData)

if __name__ == "__main__":
    main()