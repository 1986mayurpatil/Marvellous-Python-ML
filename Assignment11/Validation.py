def AcceptNumber(prompt="Enter a number: ", positive=False):
    while True:
        try:
            no = int(input(prompt))

        except ValueError:
            print("Please enter an integer.")
            continue

        if positive and no <= 0:
            print("Please enter a positive integer.")
            continue

        return no