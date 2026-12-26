def main():
    while True:
        try:
            No = int(input("Please enter number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaOdd = lambda No : (No % 2 != 0)
    Odd = LambdaOdd(No)

    print(Odd)

if __name__ == "__main__":
    main()