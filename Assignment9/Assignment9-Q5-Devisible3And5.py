def Divisible(no):
    if no % 3 == 0 and no % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

while True:
    try:
        inputNo = int(input("Please enter number : "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")

DivisibleThreeandFive = Divisible(inputNo)




