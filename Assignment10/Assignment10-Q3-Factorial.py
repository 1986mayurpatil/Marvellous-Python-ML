def FactorialNumber(No):
    Factorial = 1

    for Index in range(1, No + 1):
        Factorial = Factorial * Index

    return Factorial


while True:
    try:
        No = int(input("Enter Number : "))
        break
    except ValueError:
        print("Enter Integer Number")

Factorial = FactorialNumber(No)
print(f"Factorial Nnumber of {No} is : ", Factorial)