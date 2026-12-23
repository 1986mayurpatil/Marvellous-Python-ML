def EvenNumber(No):
    Even = list()

    for Index in range(1, No + 1):
        if(Index % 2 == 0):
            Even.append(Index)

    return Even

while True:
    try:
        No = int(input("Enter Number : "))
        break
    except ValueError:
        print("Enter Integer Number")

Even = EvenNumber(No)
print(f"Even Nnumber of {No} is : ", Even)