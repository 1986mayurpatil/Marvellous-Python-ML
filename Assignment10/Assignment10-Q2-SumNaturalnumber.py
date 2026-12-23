def SumOfNaturalNumbers(No):
    Total = 0
    for Index in range(1, No+1):
        Total = Total + Index

    return Total

while True:
    try:
        No = int(input("Enter number : "))
        break       
    except ValueError:
        print("Enter integer number")

Sum = SumOfNaturalNumbers(No)
print(f"Sum of Natural Numbers of {No} is : ", Sum)