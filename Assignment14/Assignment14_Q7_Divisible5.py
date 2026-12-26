def main():
    while True:
        try:
            No = int(input("Please enter number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaDivisible5 = lambda No : (No % 5 == 0)
    Divisible5 = LambdaDivisible5(No)

    if Divisible5 == True:
        print(Divisible5)

if __name__ == "__main__":
    main()