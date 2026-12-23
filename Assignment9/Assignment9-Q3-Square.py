def FunctSquare(value1):
    return value1 * value1

while True:
    try:
        no1 = int(input("Please enter number : "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")

Square = FunctSquare(no1)

print("Square of the number : ", Square)