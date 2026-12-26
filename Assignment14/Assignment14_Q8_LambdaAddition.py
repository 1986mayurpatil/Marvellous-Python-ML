def main():
    while True:
        try:
            No1 = int(input("Please enter One number : "))
            No2 = int(input("Please enter Second number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaAddition = lambda No1, No2 : No1 + No2
    Addition = LambdaAddition(No1, No2)

    print(Addition)

if __name__ == "__main__":
    main()