from Validation import AcceptNumber

def Arithmetic(no1, no2):
    print("Addition:", no1 + no2)
    print("Subtraction:", no1 - no2)
    print("Multiplication:", no1 * no2)

    if no2 != 0:
        print("Division:", no1 / no2)
    else:
        print("Cannot divide by zero.")


no1 = AcceptNumber("Enter first number: ")
no2 = AcceptNumber("Enter second number: ")

Arithmetic(no1, no2)