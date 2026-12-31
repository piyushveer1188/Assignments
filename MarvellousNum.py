def ChkPrime(no):
    if no <= 1:
        return False
    for i in range(2,no):
        if no % i == 0:
            return False
    return True

def ListPrime(Data):
    sum = 0
    for no in Data:
        if ChkPrime(no):
            sum = sum + no
    return sum


        