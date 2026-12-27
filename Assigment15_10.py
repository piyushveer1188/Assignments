even = lambda x : x % 2 == 0

def filterX(Task , Element):
    result = []
    for no in Element:
        Ret = Task(no)

        if(Ret == True):
        
            result.append(no)

    return result
    

def main():

    Data = [1,2,3,4,5,6,7,8]

    FData =len(list(filterX(even,Data)))

    print("Data after filter:",FData)

if __name__ == "__main__":
    main()