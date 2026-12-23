def OddNumber(No):
    Odd = list()

    for Index in range(1, No + 1):
        if(Index % 2 != 0):
            Odd.append(Index)

    return Odd

while True:
    try:
        No = int(input("Enter Number : "))
        break
    except ValueError:
        print("Enter Integer Number")

Odd = OddNumber(No)
print(f"Odd Nnumber of {No} is : ", Odd)