import math

def AcceptNumber(prompt="Enter a number: ",
                 positive=False, decimal=False, marks=False):

    while True:
        try:
            value = input(prompt)

            if decimal:
                no = float(value)
            else:
                no = int(value)

        except ValueError:
            if decimal:
                print("Enter a valid number.")
            else:
                print("Enter an integer.")
            continue

        if decimal and not math.isfinite(no):
            print("Enter a finite number.")

        elif positive and no <= 0:
            print("Enter a number greater than zero.")

        elif marks and not 0 <= no <= 100:
            print("Enter marks from 0 to 100.")

        else:
            return no