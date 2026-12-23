def ChkGreater(value1, value2):
    if value1 > value2:
        print(value1, "is greater")
    elif value2 > value1:
        print(value2, "is greater")
    else:
        print("Both numbers are equal")

print("Please enter 2 numbers")

while True:
    try:
        no1 = int(input("Please enter number : "))
        no2 = int(input("Please enter number : "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer for both numbers.")

ChkGreater(no1, no2)