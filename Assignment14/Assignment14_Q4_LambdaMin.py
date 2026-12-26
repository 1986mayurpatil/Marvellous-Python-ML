def main():
    while True:
        try:
            No1 = int(input("Please enter One number : "))
            No2 = int(input("Please enter Second number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaMin = lambda No1, No2: No1 if No1 < No2 else No2
    Min = LambdaMin(No1, No2)

    print(f"Min number from {No1} and {No2} is : ", Min)

if __name__ == "__main__":
    main()