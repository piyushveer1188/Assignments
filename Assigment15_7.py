str = lambda x : len(x) > 5

def filterX(Task , Element):
    result = []

    for no in Element:
        Ret = Task(no)

        if(Ret == True):
            result.append(no)
    return result

def main():
    Data = ["Python","Java","Programming","C","Machine"]

    FData = list(filterX(str,Data))

    print("Data after filterX:",FData)

if __name__ == "__main__":
    main()