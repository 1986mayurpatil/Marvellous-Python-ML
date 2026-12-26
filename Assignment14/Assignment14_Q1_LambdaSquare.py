def main():
    while True:
        try:
            No = int(input("Please enter number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaSquare = lambda No: No * No
    Square = LambdaSquare(No)

    print(f"Square of number is {No} : ", Square)

if __name__ == "__main__":
    main()