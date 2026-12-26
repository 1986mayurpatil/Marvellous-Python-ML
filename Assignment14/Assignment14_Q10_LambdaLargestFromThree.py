def main():
    while True:
        try:
            No1 = int(input("Please enter One number : "))
            No2 = int(input("Please enter Second number : "))
            No3 = int(input("Please enter Third number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaLargestThree = lambda No1, No2, No3: No1 if (No1 >= No2 and No1 >= No3) else (No2 if No2 >= No3 else No3)
    LargestThree = LambdaLargestThree(No1, No2, No3)

    print(LargestThree)

if __name__ == "__main__":
    main()