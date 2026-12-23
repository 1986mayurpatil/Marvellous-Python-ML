def FunctCube(no):
    return no * no * no

while True:
    try:
        inputNo = int(input("Enter a number: "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")

Cube = FunctCube(inputNo)
print("Cube of the number : ", Cube)