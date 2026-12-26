def main():
    while True:
        try:
            No = int(input("Please enter number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaEven = lambda No : (No % 2 == 0)
    Even = LambdaEven(No)

    print(Even)

if __name__ == "__main__":
    main()