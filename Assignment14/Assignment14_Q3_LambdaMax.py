def main():
    while True:
        try:
            No1 = int(input("Please enter One number : "))
            No2 = int(input("Please enter Second number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaMax = lambda No1, No2: No1 if No1 > No2 else No2
    Max = LambdaMax(No1, No2)

    print(f"Max number from {No1} and {No2} is : ", Max)

if __name__ == "__main__":
    main()