Div = lambda x : x % 3 == 0 and x % 5 == 0

def filterx(Task , Element):
    result =[]

    for no in Element:
        Ret = Task(no)
        if(Ret == True):
            result.append(no)

    return result

def main():

    Data = [ 10,15,20,30,45,50,60]

    FData =list(filterx(Div,Data))

    print("Data after filter:",FData)

if __name__ == "__main__":
    main()