def OrderedLinearSearch(numbersList, value):
    for i in range(len(numbersList)):
        if numbersList[i] == value:
            return i
        elif numbersList[i] > value:
            return -1

    return -1


A = (34, 46, 93, 127, 277, 321, 454, 565, 1220)
print(OrderedLinearSearch(A, 565))